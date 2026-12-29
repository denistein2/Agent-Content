#!/usr/bin/env python3
"""Inventário compacto de uma produção de vídeo 2D. Somente leitura.

Uso: python -I -X utf8 inventario.py <pasta-do-projeto> [--fps 30] [--duracao 20]

Lê brief.json, se existir, para fps e duração. Não abre PNGs, não entra em
node_modules e não imprime conteúdo de log: mostra só fontes com hash curto,
contagem e lacunas dos quadros, entregáveis com SHA-256 e contagens de apoio.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

FONTES_GLOBS = (
    "brief.json",
    "package.json",
    "scene*.html",
    "styles.css",
    "*.js",
    "*.mjs",
    "*.cjs",
)
QUADRO_RE = re.compile(r"^f_(\d+)\.png$")
IGNORAR_FONTES = {"package-lock.json"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for pedaco in iter(lambda: f.read(1024 * 1024), b""):
            h.update(pedaco)
    return h.hexdigest()


def tamanho(n: int) -> str:
    valor = float(n)
    for unidade in ("B", "KB", "MB", "GB"):
        if valor < 1024 or unidade == "GB":
            return f"{int(valor)} {unidade}" if unidade == "B" else f"{valor:.1f} {unidade}"
        valor /= 1024
    return f"{n} B"


def resumir_faixas(numeros: list[int], limite: int = 8) -> str:
    if not numeros:
        return "nenhuma"
    faixas: list[str] = []
    inicio = anterior = numeros[0]
    for n in numeros[1:]:
        if n == anterior + 1:
            anterior = n
            continue
        faixas.append(str(inicio) if inicio == anterior else f"{inicio}-{anterior}")
        inicio = anterior = n
    faixas.append(str(inicio) if inicio == anterior else f"{inicio}-{anterior}")
    if len(faixas) > limite:
        return ", ".join(faixas[:limite]) + f" (+{len(faixas) - limite} faixas)"
    return ", ".join(faixas)


def ler_brief(raiz: Path) -> tuple[dict | None, str | None]:
    caminho = raiz / "brief.json"
    if not caminho.is_file():
        return None, None
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except (OSError, ValueError) as erro:
        return None, f"brief.json inválido: {erro}"
    if not isinstance(dados, dict):
        return None, "brief.json inválido: raiz precisa ser um objeto"
    return dados, None


def fontes_do_projeto(raiz: Path) -> list[Path]:
    vistas: dict[str, Path] = {}
    for padrao in FONTES_GLOBS:
        for p in sorted(raiz.glob(padrao)):
            if p.is_file() and p.name not in IGNORAR_FONTES:
                vistas.setdefault(p.name, p)
    return [vistas[n] for n in sorted(vistas)]


def inventariar(raiz: Path, fps_cli: float | None, duracao_cli: float | None) -> list[str]:
    brief, aviso = ler_brief(raiz)
    fps = fps_cli if fps_cli is not None else float((brief or {}).get("fps", 30))
    duracao = duracao_cli if duracao_cli is not None else float((brief or {}).get("duracao", 20))
    if fps <= 0 or duracao <= 0:
        raise ValueError("fps e duracao precisam ser maiores que zero")
    total = max(0, int(round(fps * duracao)))

    linhas = [f"# Inventário de vídeo: {raiz.name}", ""]
    linhas.append(f"brief: {'presente' if brief is not None else 'ausente'}; fps={fps:g}; duracao={duracao:g}s; quadros esperados={total}")
    if aviso:
        linhas.append(aviso)

    estado = [p.name for p in sorted(raiz.glob("estado-video.md"))]
    estado += [p.name for p in sorted(raiz.glob("ESTADO-*.md"))]
    linhas.append("estado: " + (", ".join(dict.fromkeys(estado)) if estado else "ausente"))

    fontes = fontes_do_projeto(raiz)
    linhas.append(f"fontes ({len(fontes)}):")
    if not fontes:
        linhas.append("- nenhuma")
    for p in fontes:
        linhas.append(f"- {p.name}: sha256={sha256(p)[:12]} ({tamanho(p.stat().st_size)})")

    pasta_frames = raiz / "frames"
    if pasta_frames.is_dir():
        indices = sorted({int(m.group(1)) for p in pasta_frames.iterdir() if p.is_file() and (m := QUADRO_RE.match(p.name))})
        presentes = set(indices)
        esperados = set(range(total))
        faltando = sorted(esperados - presentes)
        extras = sorted(n for n in presentes if n < 0 or n >= total)
        contagem = len(presentes & esperados)
        if not faltando:
            detalhe = "sequência completa"
            if extras:
                detalhe += f"; {len(extras)} fora da faixa esperada"
            linhas.append(f"frames: {contagem}/{total} ({detalhe})")
        else:
            linhas.append(f"frames: {contagem}/{total}; faltam {len(faltando)}: {resumir_faixas(faltando)}")
            if extras:
                linhas.append(f"frames fora da faixa esperada: {len(extras)}")
    else:
        linhas.append(f"frames: pasta ausente ({total} esperados)")

    entregaveis = []
    for p in sorted(raiz.iterdir()):
        if not p.is_file():
            continue
        nome = p.name.lower()
        if nome.endswith(".mp4") or nome.startswith("capa") and nome.endswith((".png", ".jpg", ".jpeg")) or nome == "track.wav":
            entregaveis.append(p)
    linhas.append(f"entregáveis ({len(entregaveis)}):")
    if not entregaveis:
        linhas.append("- nenhum MP4, capa ou track.wav na raiz")
    for p in entregaveis:
        linhas.append(f"- {p.name}: {tamanho(p.stat().st_size)}; sha256={sha256(p)}")

    for nome_pasta in ("assets", "previews", "qa"):
        pasta = raiz / nome_pasta
        if pasta.is_dir():
            arquivos = [p for p in pasta.iterdir() if p.is_file()]
            linhas.append(f"{nome_pasta}: {len(arquivos)} arquivo(s) na pasta")
        else:
            linhas.append(f"{nome_pasta}: pasta ausente")

    return linhas


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inventário compacto de produção de vídeo 2D (somente leitura).")
    parser.add_argument("projeto", type=Path, help="pasta do projeto de vídeo")
    parser.add_argument("--fps", type=float, default=None, help="sobrescreve o fps do brief.json (padrão: 30)")
    parser.add_argument("--duracao", type=float, default=None, help="sobrescreve a duração do brief.json em segundos (padrão: 20)")
    args = parser.parse_args(argv)
    raiz = args.projeto.expanduser().resolve()
    if not raiz.is_dir():
        print(f"Pasta não existe: {raiz}", file=sys.stderr)
        return 2
    try:
        linhas = inventariar(raiz, args.fps, args.duracao)
    except (OSError, ValueError) as erro:
        print(f"Falha no inventário: {erro}", file=sys.stderr)
        return 2
    print("\n".join(linhas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
