"""Testes da arte-marca-stein. Os que desenham são pulados (NOT_RUN) sem Playwright."""
import copy
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
import render

ASSETS = RAIZ / "assets"
MARCA = json.loads((ASSETS / "marca-stein.json").read_text(encoding="utf-8"))
PANORAMA = json.loads((ASSETS / "exemplo-panorama.json").read_text(encoding="utf-8"))
PRODUTO = json.loads((ASSETS / "exemplo-produto.json").read_text(encoding="utf-8"))
TEM_PLAYWRIGHT = importlib.util.find_spec("playwright") is not None


class Conteudo(unittest.TestCase):
    def test_exemplos_validos(self):
        self.assertEqual(render.validar(PANORAMA, MARCA), [])
        self.assertEqual(render.validar(PRODUTO, MARCA), [])

    def test_quantidade_de_cartoes(self):
        a = copy.deepcopy(PANORAMA)
        a["cartoes"].pop()
        self.assertIn("vieram 3", " ".join(render.validar(a, MARCA)))

    def test_selo_obrigatorio(self):
        a = copy.deepcopy(PRODUTO)
        a["cartoes"][0]["selo"] = ""
        self.assertIn("falta selo", " ".join(render.validar(a, MARCA)))

    def test_painel_claro_reprova(self):
        a = copy.deepcopy(PRODUTO)
        a["cartoes"][0]["cor"] = "#FDE047"
        self.assertIn("clara demais", " ".join(render.validar(a, MARCA)))

    def test_cor_repetida_reprova(self):
        a = copy.deepcopy(PANORAMA)
        a["cartoes"][1]["cor"] = a["cartoes"][0]["cor"]
        self.assertIn("mesma cor", " ".join(render.validar(a, MARCA)))

    def test_texto_da_cena_faltando(self):
        with self.assertRaisesRegex(ValueError, "pagamento"):
            render.cena({**PRODUTO["cartoes"][0], "textos": {}}, ASSETS / "cenas")

    def test_tela_exige_nota_e_um_produto(self):
        a = copy.deepcopy(PANORAMA)
        a["cartoes"][0].pop("cena")
        a["cartoes"][0]["tela"] = "t.png"
        erros = " ".join(render.validar(a, MARCA))
        self.assertIn("só na arte de 1 produto", erros)
        self.assertIn("precisa de nota", erros)

    def test_texto_e_escapado(self):
        a = copy.deepcopy(PRODUTO)
        a["cartoes"][0]["nome"] = "<script>x</script>"
        self.assertNotIn("<script>", render.montar(a, MARCA, ASSETS, ASSETS / "cenas"))


@unittest.skipUnless(TEM_PLAYWRIGHT, "NOT_RUN: Playwright ausente")
class Desenho(unittest.TestCase):
    def rodar(self, arte):
        with tempfile.TemporaryDirectory() as d:
            entrada = Path(d) / "a.json"
            entrada.write_text(json.dumps(arte), encoding="utf-8")
            codigo = render.main([str(entrada), str(Path(d) / "a.png")])
            return codigo, sorted(p.name for p in Path(d).glob("*.png"))

    def com_tela(self, largura, altura):
        a = copy.deepcopy(PRODUTO)
        a["cartoes"][0].pop("cena")
        a["cartoes"][0].update(tela="t.png", nota=["Tela real do sistema", "com dados de exemplo"])
        with tempfile.TemporaryDirectory() as d:
            Image.new("RGB", (largura, altura), "white").save(Path(d) / "t.png")
            (Path(d) / "a.json").write_text(json.dumps(a), encoding="utf-8")
            return render.main([str(Path(d) / "a.json"), str(Path(d) / "a.png")])

    def test_tela_aprovada(self):
        self.assertEqual(self.com_tela(1560, 1584), 0)

    def test_tela_pequena_ou_alta_reprova(self):
        self.assertEqual(self.com_tela(780, 792), 1)
        self.assertEqual(self.com_tela(1560, 2600), 1)

    def test_exemplos_aprovados(self):
        for arte in (PANORAMA, PRODUTO):
            self.assertEqual(self.rodar(arte), (0, ["a.png"]))

    def test_frase_longa_reprova(self):
        a = copy.deepcopy(PANORAMA)
        a["cartoes"][0]["venda"] *= 3
        self.assertEqual(self.rodar(a), (1, ["a_REPROVADA.png"]))

    def test_titulo_longo_reprova(self):
        a = copy.deepcopy(PANORAMA)
        a["titulo"][1] = "Eu vendo uma frase que não cabe em uma linha só."
        self.assertEqual(self.rodar(a)[0], 1)

    def test_selo_sobre_desenho_reprova(self):
        a = copy.deepcopy(PANORAMA)
        a["cartoes"][1]["selo"] = "implantação assistida"
        self.assertEqual(self.rodar(a)[0], 1)


if __name__ == "__main__":
    unittest.main()
