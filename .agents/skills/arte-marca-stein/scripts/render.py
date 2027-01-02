#!/usr/bin/env python3
"""Monta a arte 1080x1350 no padrão da marca, confere o layout e salva PNG + HTML.

Uso: render.py arte.json saida.png [--marca marca.json] [--cenas pasta]
Saída 0 = arte salva e conferida; 1 = reprovada (o PNG fica como *_REPROVADA.png).
"""
import argparse
import base64
import html
import json
import re
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
L, A = 1080, 1350
COR = re.compile(r"#[0-9A-Fa-f]{6}")
esc = html.escape


def luminancia(cor):
    canais = [int(cor[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in canais]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    x, y = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def validar(arte, marca):
    """Erros de conteúdo e cor que dá para achar antes de desenhar."""
    erros = []
    if len(arte.get("titulo", [])) != 2:
        erros.append("titulo precisa de 2 linhas: o que faz / o que vende")
    if len(arte.get("rodape", [])) != 2:
        erros.append("rodape precisa de 2 textos: perfil / credencial")
    cartoes = arte.get("cartoes", [])
    if len(cartoes) not in (1, 4):
        erros.append(f"use 4 cartões (panorama) ou 1 (produto único); vieram {len(cartoes)}")
    cores = []
    for i, c in enumerate(cartoes, 1):
        faltam = [k for k in ("nome", "venda", "selo", "cor", "alt") if not c.get(k)]
        if bool(c.get("cena")) == bool(c.get("tela")):
            erros.append(f"cartão {i}: use cena (desenho) ou tela (print real), uma das duas")
        if c.get("tela") and len(cartoes) != 1:
            erros.append(f"cartão {i}: tela só na arte de 1 produto; em 4 cartões o print fica ilegível")
        if c.get("tela") and not c.get("nota"):
            erros.append(f"cartão {i}: tela precisa de nota com 2 linhas, como Tela real do sistema / com dados de exemplo")
        if faltam:
            erros.append(f"cartão {i}: falta {', '.join(faltam)}")
        cor = c.get("cor", "")
        if not COR.fullmatch(cor):
            erros.append(f"cartão {i}: cor inválida {cor!r}, use #RRGGBB")
        elif contraste(cor, "#FFFFFF") < 4.5:
            erros.append(f"cartão {i}: {cor} é clara demais (contraste {contraste(cor, '#FFFFFF'):.1f} com branco, mínimo 4.5)")
        cores.append(cor.upper())
    if len(set(cores)) != len(cores):
        erros.append("dois cartões com a mesma cor de painel: uma cor por produto")
    for k in ("texto_leve", "destaque", "texto"):
        if contraste(marca[k], marca["fundo"]) < 4.5:
            erros.append(f"marca: {k} sem contraste com o fundo")
    if contraste(marca["apoio"], marca["cartao"]) < 4.5:
        erros.append("marca: apoio sem contraste com o cartao")
    return erros


def cena(c, pasta):
    svg = (pasta / f"{c['cena']}.svg").read_text(encoding="utf-8")
    for k, v in c.get("textos", {}).items():
        svg = svg.replace("{{" + k + "}}", esc(v))
    sobra = re.findall(r"\{\{(\w+)\}\}", svg)
    if sobra:
        raise ValueError(f"cena {c['cena']}: faltam os textos {', '.join(sobra)}")
    return svg.replace("<svg ", f'<svg class="cena" role="img" aria-label="{esc(c["alt"])}" ', 1)


def imagem(caminho, classe, alt):
    dados = base64.b64encode(caminho.read_bytes()).decode()
    return f'<img class="{classe}" alt="{esc(alt)}" src="data:image/png;base64,{dados}">'


def tela(c, pasta):
    """Print real grande e a nota de dados de exemplo ao lado."""
    return imagem(pasta / c["tela"], "tela", c["alt"]) + f'<div class="nota"><b>{esc(c["nota"][0])}</b>{esc(c["nota"][1])}</div>'


def montar(arte, marca, pasta_marca, pasta_cenas, pasta_arte=Path(".")):
    unico = len(arte["cartoes"]) == 1
    logo = (pasta_marca / marca["logo"]).read_text(encoding="utf-8")
    logo = re.sub(r'\s(width|height)="\d+"', "", logo, count=2)
    t, x = marca["fonte_titulo"], marca["fonte_texto"]
    cards = "".join(
        f'<section><div class="painel{" real" if c.get("tela") else ""}" style="background:{c["cor"]}">'
        f'{tela(c, pasta_arte) if c.get("tela") else cena(c, pasta_cenas)}'
        f'<div class="selo">{esc(c["selo"])}</div></div>'
        f'<div class="fala"><h2>{esc(c["nome"])}</h2><p>{esc(c["venda"])}</p></div></section>'
        for c in arte["cartoes"])
    familias = f"family={t.replace(' ', '+')}:wght@400;700&family={x.replace(' ', '+')}:wght@500;600;700"
    css = f"""
*{{box-sizing:border-box;margin:0}}
body{{width:{L}px;height:{A}px;padding:56px;background:{marca['fundo']};color:{marca['texto']};font-family:'{x}',sans-serif;display:flex;flex-direction:column;justify-content:space-between}}
header{{display:flex;align-items:center;gap:16px;font:400 34px/1 '{t}',sans-serif;color:{marca['texto_leve']}}}
header svg{{width:60px;height:60px}} header b{{font-weight:700;color:{marca['texto']}}}
h1{{font:700 102px/1.08 '{t}',sans-serif;letter-spacing:-.025em}} h1 span{{display:block;white-space:nowrap;width:max-content}} h1 span+span{{color:{marca['destaque']}}}
main{{display:grid;grid-template-columns:repeat({1 if unico else 2},minmax(0,1fr));gap:20px}}
section{{background:{marca['cartao']};border-radius:24px;overflow:hidden}}
.painel{{position:relative;aspect-ratio:474/206;overflow:hidden}} .cena{{display:block;width:100%;height:100%}}
.selo{{position:absolute;left:{36 if unico else 20}px;top:{36 if unico else 20}px;background:{marca['selo']};border-radius:10px;padding:7px 14px;font-size:{32 if unico else 24}px;line-height:1.2;font-weight:600;white-space:nowrap}}
.real{{aspect-ratio:auto;height:660px}} .real .selo{{left:688px;top:36px;font-size:27px}}
.tela{{position:absolute;left:36px;top:36px;width:620px;border-radius:24px 24px 0 0}}
.nota{{position:absolute;left:688px;right:20px;bottom:36px;font-size:28px;line-height:1.25;font-weight:500}} .nota b{{display:block;font-size:38px;line-height:1.12;margin-bottom:10px}}
.fala{{padding:{'32px 36px 36px' if unico else '20px 24px 24px'};display:flex;flex-direction:column;gap:{10 if unico else 6}px}}
h2{{font:700 {58 if unico else 36}px/1.2 '{t}',sans-serif}} p{{font-size:{42 if unico else 30}px;line-height:1.3;font-weight:500;color:{marca['apoio']}}}
footer{{display:flex;justify-content:space-between;align-items:baseline;gap:24px;font-size:30px;line-height:1.2;white-space:nowrap;color:{marca['texto_leve']};font-weight:500}} footer b{{font-weight:700;color:{marca['texto']}}}
"""
    return f"""<!doctype html><html lang="{esc(arte.get('idioma', 'pt-BR'))}"><head><meta charset="utf-8"><title>{esc(' '.join(arte['titulo']))}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{esc(familias)}&amp;display=swap"><style>{css}</style></head>
<body><header>{logo}<div><b>{esc(marca['nome_forte'])}</b> {esc(marca['nome_leve'])}</div></header>
<h1><span>{esc(arte['titulo'][0])}</span><span>{esc(arte['titulo'][1])}</span></h1>
<main>{cards}</main>
<footer><b>{esc(arte['rodape'][0])}</b><span>{esc(arte['rodape'][1])}</span></footer></body></html>"""


# Diminui o título até caber em uma linha por frase; devolve os defeitos medidos na tela.
CONFERIR = """(fontes) => {
  const q = s => [...document.querySelectorAll(s)], r = e => e.getBoundingClientRect(), erros = [];
  const linhas = e => Math.round(e.offsetHeight / parseFloat(getComputedStyle(e).lineHeight));
  const mede = f => { const s = document.createElement('span'); s.style.cssText = 'position:absolute;font-size:80px;font-family:' + f;
    s.textContent = 'mmmmilWQ'; document.body.append(s); const w = s.offsetWidth; s.remove(); return w; };
  for (const f of fontes) if (mede(`'${f}',monospace`) === mede('monospace')) erros.push(`fonte ${f} não carregou`);
  const h1 = document.querySelector('h1'); let t = 102;
  while (t > 72 && q('h1 span').some(s => s.offsetWidth > 968)) h1.style.fontSize = (--t) + 'px';
  if (q('h1 span').some(s => s.offsetWidth > 968)) erros.push('título longo demais: encurta a frase');
  if (r(document.querySelector('footer')).bottom > 1295 || document.documentElement.scrollHeight > 1350) erros.push('conteúdo passou da altura da arte');
  const filhos = [...document.body.children].filter(e => r(e).height); const vaos = filhos.slice(1).map((e, i) => r(e).top - r(filhos[i]).bottom);
  if (Math.min(...vaos) < 24) erros.push('blocos colados: menos de 24px entre eles');
  const [f1, f2] = document.querySelector('footer').children;
  if (r(f2).right > 1025 || r(f1).right + 24 > r(f2).left) erros.push('rodapé longo demais: encurta a credencial');
  q('section').forEach(s => {
    const nome = s.querySelector('h2').textContent, p = r(s.querySelector('.painel')), selo = r(s.querySelector('.selo'));
    if (linhas(s.querySelector('h2')) > 1) erros.push(`${nome}: nome quebrou em 2 linhas`);
    if (linhas(s.querySelector('p')) > 2) erros.push(`${nome}: frase passou de 2 linhas`);
    for (const e of s.querySelectorAll('.cena rect,.cena circle,.cena path,.cena text,.cena polygon,.cena ellipse')) {
      const b = r(e);
      if (!e.closest('[data-fundo]') && b.left < selo.right && b.right > selo.left && b.top < selo.bottom && b.bottom > selo.top)
        erros.push(`${nome}: selo encosta no desenho (<${e.tagName}>)`);
      if (e.tagName === 'text' && (b.left < p.left || b.right > p.right || b.bottom > p.bottom || b.top < p.top))
        erros.push(`${nome}: texto "${e.textContent}" cortado no desenho`);
    }
    const nota = s.querySelector('.nota'), img = s.querySelector('.tela');
    if (img && (!img.naturalWidth || img.naturalWidth < 1200)) erros.push(`${nome}: print pequeno demais (mínimo 1200px de largura)`);
    if (nota && (r(nota).left < r(img).right || nota.scrollWidth > nota.clientWidth)) erros.push(`${nome}: nota não cabe ao lado da tela`);
    if (img && selo.left < r(img).right + 16) erros.push(`${nome}: selo encosta na tela`);
    if (img && r(img).bottom < p.bottom) erros.push(`${nome}: print baixo demais, sobra buraco embaixo da tela`);
    if (img && r(img).bottom > p.bottom + 40) erros.push(`${nome}: print alto demais, a parte de baixo será cortada`);
    const textos = [...s.querySelectorAll('.cena text')];
    for (const e of textos) for (const c of s.querySelectorAll('.cena path[fill=none],.cena circle')) {
      const a = r(e), b = r(c); if (a.left < b.left && a.right > b.left && a.top < b.bottom && a.bottom > b.top)
        erros.push(`${nome}: texto "${e.textContent}" bate no ícone ao lado`);
    }
  });
  return {titulo: t, erros};
}"""


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("arte", type=Path)
    ap.add_argument("saida", type=Path)
    ap.add_argument("--marca", type=Path, default=ASSETS / "marca-stein.json")
    ap.add_argument("--cenas", type=Path, default=ASSETS / "cenas")
    a = ap.parse_args(argv)
    arte = json.loads(a.arte.read_text(encoding="utf-8"))
    marca = json.loads(a.marca.read_text(encoding="utf-8"))
    erros = validar(arte, marca)
    if erros:
        print("REPROVADA antes de desenhar:", *erros, sep="\n  - ")
        return 1
    try:
        pagina = montar(arte, marca, a.marca.resolve().parent, a.cenas, a.arte.resolve().parent)
    except (OSError, ValueError) as e:
        print(f"REPROVADA: {e}")
        return 1
    from playwright.sync_api import sync_playwright
    a.saida.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        nav = p.chromium.launch()
        tela = nav.new_page(viewport={"width": L, "height": A})
        tela.set_content(pagina, wait_until="load")
        tela.evaluate("document.fonts.ready")
        r = tela.evaluate(CONFERIR, [marca["fonte_titulo"], marca["fonte_texto"]])
        ok = not r["erros"]
        png = a.saida if ok else a.saida.with_name(a.saida.stem + "_REPROVADA.png")
        tela.screenshot(path=str(png))
        final = tela.content()
        nav.close()
    png.with_suffix(".html").write_text(final, encoding="utf-8")
    print(f"{'APROVADA nas medidas' if ok else 'REPROVADA'}: {png} (título {r['titulo']}px)")
    for e in dict.fromkeys(r["erros"]):
        print("  -", e)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
