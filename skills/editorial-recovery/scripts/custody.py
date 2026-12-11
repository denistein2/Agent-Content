"""Custódia local recuperável. Persistência externa exige leitura no provedor."""

import fcntl
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import tempfile
import unicodedata
from contextlib import contextmanager
from pathlib import Path

FILES = ('delivery.json', 'assessment.json', 'delivery.md', 'delivery.pdf')
MANIFEST = 'SHA256SUMS.txt'


class CustodyError(RuntimeError):
    pass


@contextmanager
def protected_destination(path):
    root = path.resolve(strict=True)
    info = root.stat()
    if not root.is_dir() or info.st_uid != os.getuid() or stat.S_IMODE(info.st_mode) & 0o077:
        raise CustodyError('o diretório de custódia deve pertencer ao operador e ter acesso privado (0700)')
    git_dirs = [ancestor / '.git' for ancestor in (root, *root.parents)]
    if any(path.is_file() or (path / 'HEAD').is_file() for path in git_dirs):
        raise CustodyError('custódia deve estar fora da árvore Git')
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield root
        os.fsync(fd)
    finally:
        os.close(fd)


def hash_file(path):
    with path.open('rb') as file:
        return hashlib.file_digest(file, 'sha256').hexdigest()


def json_text(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + '\n'


def markdown_text(text):
    return re.sub(r'([\\`*{}\[\]()<>#+.!_|$~&%\-])', r'\\\1', ' '.join(str(text).split()))


def summary_md(data, result):
    lines = [f"# Entrega editorial {markdown_text(data['id'])}", '',
             f"Revisão {data['revision']} · {markdown_text(data['created_at'])} · America/Sao_Paulo", '',
             f"{result['global']} · {markdown_text(result['editorial_status'])} · {data['mode']}", '']

    def entries(label, value):
        if isinstance(value, dict) and value:
            for field, detail in sorted(value.items()):
                entries(f'{label} / {field}', detail)
        elif isinstance(value, list) and value:
            for index, detail in enumerate(value, start=1):
                entries(f'{label} {index}', detail)
        else:
            scalar = 'N/A' if value is None or value == [] or value == {} else value
            lines.append(f'- **{markdown_text(label)}** · {markdown_text(scalar)}')

    sections = {
        'Gates e custódia': result,
        'Roteiro e segmentação': data['draft'],
        'Radar e evidências': {'janela_horas': data['radar']['window_hours'], 'buscas': data['radar']['searches'],
                               'pautas': data['radar']['items']},
        'Medição editorial': {key: data[key] for key in ('lab', 'experiment_protocols', 'posts', 'observations')},
        'Revisão, decisões e controles': {key: data[key] for key in
                                         ('human_review', 'policy_decisions', 'official_algorithm', 'microbenchmark', 'external_calculator',
                                          'publication_executed', 'scheduling_executed')},
        'Hipóteses e próximos passos': {key: data[key] for key in
                                      ('hypotheses', 'pending', 'next_steps', 'run_refs', 'classification', 'destination')},
    }
    for heading, content in sections.items():
        lines.extend((f'## {heading}', ''))
        for label, value in sorted(content.items()):
            entries(label, value)
        lines.append('')
    return '\n'.join(lines)


def run_tool(args, cwd, timeout=90):
    try:
        return subprocess.run(args, cwd=cwd, check=True, capture_output=True, timeout=timeout).stdout
    except (OSError, subprocess.SubprocessError) as exc:
        raise CustodyError(f'falha em {args[0]} ao gerar ou ler os artefatos') from exc


def normalized_page_text(payload):
    value = unicodedata.normalize('NFKC', payload.decode('utf-8'))
    value = re.sub(r'^[ \t]*(?:[-•][ \t]+|\d{1,3}[ \t]*$)', '', value, flags=re.MULTILINE)
    return ''.join(value.split())


def verify(directory, expected_manifest_sha256):
    if not re.fullmatch('[0-9a-f]{64}', expected_manifest_sha256 or ''):
        raise CustodyError('informe o SHA-256 do manifesto obtido da origem antes da recuperação')
    expected_names = {*FILES, MANIFEST}
    if {entry.name for entry in directory.iterdir()} != expected_names:
        raise CustodyError('persistência parcial ou arquivos inesperados na revisão')
    if not all(stat.S_ISREG((directory / name).lstat().st_mode) for name in expected_names):
        raise CustodyError('a revisão contém um arquivo não regular')
    manifest = directory / MANIFEST
    if hash_file(manifest) != expected_manifest_sha256:
        raise CustodyError('hash do manifesto divergente')
    expected = ''.join(f'{hash_file(directory / name)}  {name}\n' for name in FILES)
    if manifest.read_text(encoding='utf-8') != expected:
        raise CustodyError('hash do artefato divergente')
    data = json.loads((directory / 'delivery.json').read_text(encoding='utf-8'))
    result = json.loads((directory / 'assessment.json').read_text(encoding='utf-8'))
    if summary_md(data, result) != (directory / 'delivery.md').read_text(encoding='utf-8'):
        raise CustodyError('Markdown divergente do contrato')
    pdf = run_tool(['pdftotext', '-nopgbrk', 'delivery.pdf', '-'], directory)
    markdown = run_tool(['pandoc', '--from=markdown-raw_tex-raw_html', '-t', 'plain', '--wrap=none',
                         'delivery.md'], directory)
    if not pdf.strip() or normalized_page_text(pdf) != normalized_page_text(markdown):
        raise CustodyError('PDF ilegível ou com texto divergente do Markdown')
    return {'manifest_sha256': expected_manifest_sha256, 'files': list(FILES), 'readback': 'PASS'}


def sync_revision(directory):
    for path in directory.iterdir():
        path.chmod(0o600)
        with path.open('rb') as file:
            os.fsync(file.fileno())
    fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def stage(protected_root, data, result):
    if data['destination'] != 'PRIVATE' or result['global'] == 'FAIL':
        raise CustodyError('entrega bloqueada pela política de destino ou pelo quality gate')
    key = f"{data['id']}-{data['created_at'][:10]}-v{data['revision']}"
    payload = json_text(data)
    with protected_destination(protected_root) as root:
        target = root / key
        if target.exists() or target.is_symlink():
            if target.is_symlink() or not target.is_dir():
                raise CustodyError('colisão no caminho da revisão')
            manifest = target / MANIFEST
            if not manifest.is_file() or manifest.is_symlink():
                raise CustodyError('revisão existente incompleta')
            proof = verify(target, hash_file(manifest))
            if (target / 'delivery.json').read_text(encoding='utf-8') != payload:
                raise CustodyError('colisão de revisão: use uma nova versão')
            existing = json.loads((target / 'assessment.json').read_text(encoding='utf-8'))
            return {**existing, **proof, 'revision_path': str(target), 'idempotent': True}
        with tempfile.TemporaryDirectory(dir=root, prefix='.staging-') as tmp:
            directory = Path(tmp) / 'revision'
            directory.mkdir(mode=0o700)
            result['gates']['export'] = 'PASS'
            (directory / 'delivery.json').write_text(payload, encoding='utf-8')
            (directory / 'assessment.json').write_text(json_text(result), encoding='utf-8')
            (directory / 'delivery.md').write_text(summary_md(data, result), encoding='utf-8')
            run_tool(['pandoc', '--from=markdown-raw_tex-raw_html', '--pdf-engine=xelatex',
                      '--pdf-engine-opt=-no-shell-escape', '-V', 'geometry:margin=22mm',
                      '-V', 'documentclass=article', '-V', 'papersize=a4', '-o', 'delivery.pdf', 'delivery.md'], directory)
            manifest = directory / MANIFEST
            manifest.write_text(''.join(f'{hash_file(directory / name)}  {name}\n' for name in FILES), encoding='utf-8')
            proof = verify(directory, hash_file(manifest))
            sync_revision(directory)
            directory.rename(target)
        return {**result, **proof, 'revision_path': str(target), 'idempotent': False}


def recover(revision, protected_root, expected_manifest_sha256):
    if revision.is_symlink():
        raise CustodyError('a origem da revisão deve ser um diretório regular')
    origin = revision.resolve(strict=True)
    with protected_destination(protected_root) as root:
        target = root / origin.name
        if target.exists() or target.is_symlink():
            raise CustodyError('recuperação exige caminho ainda não utilizado')
        verify(origin, expected_manifest_sha256)
        with tempfile.TemporaryDirectory(dir=root, prefix='.recovery-') as tmp:
            directory = Path(tmp) / origin.name
            directory.mkdir(mode=0o700)
            for name in (*FILES, MANIFEST):
                shutil.copyfile(origin / name, directory / name)
            proof = verify(directory, expected_manifest_sha256)
            sync_revision(directory)
            directory.rename(target)
        return {**proof, 'recovered_path': str(target)}
