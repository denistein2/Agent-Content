#!/usr/bin/env python3
"""Analisa uma cópia privada do plano de distribuição. Não faz chamadas externas."""
import argparse
import csv
from fractions import Fraction
from pathlib import Path
from statistics import median

PLAN = ("par", "dia", "hora", "formato", "gancho", "palavra", "acao")
OUTCOMES = ("salvamentos", "compartilhamentos", "visitas", "leads", "conversoes")
COUNTS = ("alcance", *OUTCOMES)
COLUMNS = (*PLAN, "estado", *COUNTS)
SLOTS = ("12:30", "19:30")
FORMATS = ("ilustrado", "foto")


def read_plan(path):
    rows = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != list(COLUMNS):
            raise ValueError("Use o cabeçalho original do plano, com vírgulas.")
        for row in reader:
            line = reader.line_num
            if None in row or None in row.values():
                raise ValueError(f"Linha {line} com quantidade incorreta de colunas.")
            for name in PLAN:
                if not row[name].strip():
                    raise ValueError(f"Linha {line} sem {name}.")
            state = row["estado"]
            if state not in ("rascunho", "pendente", "72h", "excluido"):
                raise ValueError(f"Linha {line} com estado inválido.")
            for name in COUNTS:
                val = row[name].strip()
                if val and (state != "72h" or len(val) > 20 or not val.isascii() or not val.isdecimal()):
                    raise ValueError(f"Linha {line} com {name} inválido para o estado.")
                row[name] = int(val) if val else None
            key = (row["dia"], row["hora"])
            if key in rows:
                raise ValueError(f"Linha {line} repete um horário do mesmo dia.")
            rows[key] = row
    if len(rows) != 28:
        raise ValueError("Preserve as 28 linhas, inclusive as excluídas.")
    pairs = []
    for i in range(14):
        day, slot = divmod(i, 2)
        pair_id = f"P{i + 1:02}"
        pair = {}
        for week in range(2):
            fmt = FORMATS[(day + slot + week) % 2]
            row = rows.get((str(day + 1 + 7 * week), SLOTS[slot]))
            if not row or row["par"] != pair_id or row["formato"] != fmt:
                raise ValueError(f"{pair_id} fora do desenho de alocação.")
            pair[fmt] = row
        for name in ("gancho", "palavra", "acao"):
            if pair["foto"][name] != pair["ilustrado"][name]:
                raise ValueError(f"{pair_id} com {name} diferente entre versões.")
        pairs.append((pair["foto"], pair["ilustrado"]))
    return pairs


def loss_reason(pair):
    for row in pair:
        if row["estado"] != "72h":
            return row["estado"]
        if not row["alcance"]:
            return "alcance ausente ou zero"
        if row["salvamentos"] is None:
            return "salvamentos ausentes"
    return None


def delta(pair, metric="salvamentos"):
    photo, art = pair
    return 1000 * (Fraction(photo[metric], photo["alcance"])
                   - Fraction(art[metric], art["alcance"]))


def decide(states, groups):
    if states == {"rascunho"}:
        return "SEM_DADOS"
    if states & {"rascunho", "pendente"}:
        return "AGUARDAR"
    if min(map(len, groups)) >= 5:
        values = groups[0] + groups[1]
        for sign, fmt in [(1, "FOTO"), (-1, "ILUSTRADO")]:
            wins = sum(sign * v > 0 for v in values)
            if 3 * wins >= 2 * len(values) and all(sign * median(g) > 0 for g in groups):
                return "RETESTAR_" + fmt
    return "INCONCLUSIVO"


def show(values):
    return f"{float(median(values)):+.2f}" if values else "—"


def report(pairs):
    states = {row["estado"] for pair in pairs for row in pair}
    valid, losses = [], []
    groups = ([], [])
    for pair in pairs:
        photo, art = pair
        reason = loss_reason(pair)
        if reason:
            losses.append(f"{photo['par']} ({reason})")
            continue
        valid.append(pair)
        group = 0 if int(photo["dia"]) < int(art["dia"]) else 1
        groups[group].append(delta(pair))
    values = groups[0] + groups[1]
    print("Decisão:", decide(states, groups))
    print(f"Pares válidos: {len(valid)}/14")
    print("Fora do cálculo:", ", ".join(losses) or "nenhum")
    print("Mediana de foto menos ilustrado por mil contas alcançadas")
    print("salvamentos:", show(values))
    for label, group in zip(("foto primeiro", "ilustrado primeiro"), groups):
        print(f"  {label} (n={len(group)}): {show(group)}")
    print("Pares a favor de foto / ilustrado / empate:",
          sum(v > 0 for v in values), "/", sum(v < 0 for v in values), "/", values.count(0))
    for metric in OUTCOMES[1:]:
        diffs = [delta(p, metric) for p in valid if all(r[metric] is not None for r in p)]
        detail = f"{len(diffs)} par{'es' if len(diffs) > 1 else ''}, {show(diffs)}"
        print(f"{metric}: {detail if diffs else '—'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    try:
        report(read_plan(args.csv))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
