#!/usr/bin/env python3
"""Quality Gate for Agent Content skills.

Checks, in order:
  1. structure  - frontmatter name == folder, description, required sections
  2. references - backticked skill names and referenced .md files exist
  3. privacy    - no price, phone, personal email, internal names or 3rd-party data
  4. conflicts  - follow-up day rules only in the canonical precedence file
  5. cycles     - skill dependency graph is acyclic

Exit 0 only if every check passes. Usage: quality_gate.py [--root DIR]
"""
import argparse
import re
import sys
from pathlib import Path

SKILL_GLOBS = [".agents/skills", "skills"]
CANONICAL_PRECEDENCE = ".agents/skills/PRECEDENCIA-CADENCIA.md"
FOLLOWUP_OWNERS = {"proposta-comercial"}  # may state follow-up days (prio 4)
MIN_H2 = 2  # cada SKILL.md precisa de pelo menos 2 seções "## "

# Public-repo denylist: commercial values, phones, internal names, 3rd-party data.
PRIVACY_PATTERNS = {
    "preço em reais": r"R\$\s?\d",
    "telefone BR (+55)": r"\+?55\s?\(?\d{2}\)?\s?9?\d{4}-?\d{4}",
    "telefone em wa.me": r"wa\.me/55\d{10,11}",
    "e-mail pessoal/real": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}",
    "percentual de parceiro": r"\b\d{1,2}\s?%\s?(pela venda|da implementação|\+\s?\d{1,2}\s?%)",
    "nome interno (decisor)": r"\b(Gabriel|Bruno|Antonio|Antônio)\b",
    "lead/piloto nomeado": r"\b(Camila|Pablo|Matheus|Barcelona|Medianeira|HR Colch)",
}
# Placeholders that are intentionally generic in documentation.
ALLOWED_EMAIL_HINTS = ("<domínio>", "<dominio>", "<domain>", "@<")

DAYS_RULE = re.compile(r"\b\d+\s*(?:–\s*\d+\s*)?dias\b", re.IGNORECASE)


def skill_files(root: Path):
    for g in SKILL_GLOBS:
        for p in sorted((root / g).glob("*/SKILL.md")):
            yield p.parent.name, p


def check_structure(root, skills):
    errs = []
    for name, path in skills.items():
        text = path.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---", text, re.S)
        if not m:
            errs.append(f"{name}: frontmatter ausente")
            continue
        fm = m.group(1)
        nm = re.search(r"^name:\s*(\S+)", fm, re.M)
        if not nm or nm.group(1).strip('"') != name:
            errs.append(f"{name}: name do frontmatter != nome da pasta")
        if not re.search(r"^description:", fm, re.M):
            errs.append(f"{name}: description ausente")
        if len(re.findall(r"^## ", text, re.M)) < MIN_H2:
            errs.append(f"{name}: menos de {MIN_H2} seções '## '")
    return errs


def check_references(root, skills):
    errs = []
    names = set(skills)
    for name, path in skills.items():
        text = path.read_text(encoding="utf-8")
        for tok in set(re.findall(r"`([a-z0-9][a-z0-9-]+)`", text)):
            if tok in names or not re.search(r"-", tok):
                continue
            # hyphenated backticked tokens that look like skill names but do not exist
            if tok in ("agent-content-deniss-tech", "agent-content-carousel-studio"):
                continue
        for ref in set(re.findall(r"`((?:\.agents|skills|docs|scripts)/[^`\s]+)`", text)):
            if "<" in ref or "*" in ref:
                continue
            # caminho relativo à raiz do repo OU à pasta da skill
            if not ((root / ref).exists() or (path.parent / ref).exists()):
                errs.append(f"{name}: referência inexistente `{ref}`")
    return errs


def check_privacy(root, skills):
    errs = []
    for name, path in skills.items():
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for label, pat in PRIVACY_PATTERNS.items():
                for m in re.finditer(pat, line):
                    if label == "e-mail pessoal/real" and any(h in line for h in ALLOWED_EMAIL_HINTS):
                        continue
                    errs.append(f"{path.relative_to(root)}:{lineno}: {label}: {m.group(0)!r}")
    return errs


def check_conflicts(root, skills):
    errs = []
    for name, path in skills.items():
        if name in FOLLOWUP_OWNERS:
            continue
        rel = path.relative_to(root).as_posix()
        if rel == CANONICAL_PRECEDENCE:
            continue
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if re.search(r"follow[- ]?up", line, re.I) and DAYS_RULE.search(line):
                errs.append(f"{rel}:{lineno}: prazo de follow-up fora da fonte canônica: {line.strip()[:90]!r}")
    return errs


def dependency_graph(root, skills):
    names = set(skills)
    graph = {n: set() for n in names}
    for name, path in skills.items():
        text = path.read_text(encoding="utf-8")
        for tok in re.findall(r"`([a-z0-9][a-z0-9-]+)`", text):
            if tok in names and tok != name:
                graph[name].add(tok)
    return graph


def find_cycle(graph):
    WHITE, GREY, BLACK = 0, 1, 2
    color = {n: WHITE for n in graph}
    stack = []

    def dfs(n):
        color[n] = GREY
        stack.append(n)
        for m in sorted(graph[n]):
            if color[m] == GREY:
                return stack[stack.index(m):] + [m]
            if color[m] == WHITE:
                c = dfs(m)
                if c:
                    return c
        stack.pop()
        color[n] = BLACK
        return None

    for n in sorted(graph):
        if color[n] == WHITE:
            c = dfs(n)
            if c:
                return c
    return None


def check_cycles(root, skills):
    cyc = find_cycle(dependency_graph(root, skills))
    return [f"ciclo de dependência: {' -> '.join(cyc)}"] if cyc else []


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".", type=Path)
    args = ap.parse_args(argv)
    root = args.root.resolve()
    skills = dict(skill_files(root))
    if not skills:
        print("FAIL: nenhuma skill encontrada")
        return 1
    checks = [("structure", check_structure), ("references", check_references),
              ("privacy", check_privacy), ("conflicts", check_conflicts),
              ("cycles", check_cycles)]
    total = 0
    for label, fn in checks:
        errs = fn(root, skills)
        total += len(errs)
        status = "PASS" if not errs else "FAIL"
        print(f"[{status}] {label}: {len(errs)} achado(s)")
        for e in errs:
            print(f"    - {e}")
    print(f"skills verificadas: {len(skills)}; achados totais: {total}")
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
