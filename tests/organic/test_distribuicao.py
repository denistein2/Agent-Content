"""Contagens sintéticas vivem apenas em memória e diretórios temporários."""
import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLAN = ROOT / ".agents/skills/distribuicao-organica/references/plano.csv"
CLI = ROOT / "scripts/distribuicao_organica.py"


class TestePiloto(unittest.TestCase):
    def setUp(self):
        with PLAN.open(encoding="utf-8", newline="") as f:
            self.rows = list(csv.DictReader(f))
        self.assertEqual(len(self.rows), 28)

    def run_cli(self, error=False):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "dados.csv"
            with path.open("w", encoding="utf-8", newline="") as f:
                out = csv.DictWriter(f, fieldnames=self.rows[0].keys())
                out.writeheader()
                out.writerows(self.rows)
            run = subprocess.run([sys.executable, "-I", str(CLI), str(path)],
                                 capture_output=True, text=True, timeout=10)
            self.assertEqual(run.returncode, 2 if error else 0, run.stderr)
            if error:
                self.assertIn("error:", run.stderr)
            return run.stderr if error else run.stdout

    def fill(self, foto=4, ilustrado=1):
        for r in self.rows:
            saves = foto if r["formato"] == "foto" else ilustrado
            r.update(estado="72h", alcance=1000, salvamentos=saves)

    def test_plano(self):
        self.assertTrue(all(r["estado"] == "rascunho" and not any(list(r.values())[8:])
                            for r in self.rows))
        self.assertIn("SEM_DADOS", self.run_cli())

    def test_foto(self):
        self.fill()
        out = self.run_cli()
        self.assertIn("RETESTAR_FOTO", out)
        self.assertIn("+3.00", out)
        self.assertIn("leads: —", out)

    def test_ilustrado(self):
        self.fill(0, 4)
        self.assertIn("RETESTAR_ILUSTRADO", self.run_cli())

    def test_empate_normalizado(self):
        self.fill(2, 1)
        for r in self.rows:
            if r["formato"] == "foto":
                r["alcance"] = 2000
        self.assertIn("INCONCLUSIVO", self.run_cli())

    def test_ordem_inverte(self):
        self.fill()
        for r in self.rows:
            if int(r["dia"]) <= 7:
                r["salvamentos"] += 10
        self.assertIn("INCONCLUSIVO", self.run_cli())

    def test_maioria_simples_nao_basta(self):
        self.fill()
        for r in self.rows:
            if int(r["par"][1:]) <= 6:
                r["salvamentos"] = 0
        self.assertIn("INCONCLUSIVO", self.run_cli())

    def test_aguardar_ultima_janela(self):
        self.fill()
        self.rows[-1].update(estado="pendente", alcance="", salvamentos="")
        self.assertIn("AGUARDAR", self.run_cli())

    def test_perdas(self):
        self.fill()
        self.rows[0]["alcance"] = 0
        self.rows[1]["salvamentos"] = ""
        self.rows[2].update(estado="excluido", alcance="", salvamentos="")
        out = self.run_cli()
        self.assertIn("11/14", out)
        self.assertIn("P01", out)
        self.assertIn("P02", out)
        self.assertIn("P03", out)

    def test_amostra_insuficiente(self):
        self.fill()
        for r in self.rows[:5]:
            r["alcance"] = 0
        self.assertIn("INCONCLUSIVO", self.run_cli())

    def test_sem_minimo_por_ordem(self):
        self.fill()
        for i in [0, 3, 4]:
            self.rows[i]["salvamentos"] = ""
        self.assertIn("INCONCLUSIVO", self.run_cli())

    def test_secundaria_pareada(self):
        self.fill()
        self.rows[0]["leads"] = 0
        self.rows[14]["leads"] = 2
        self.rows[1]["leads"] = 80
        self.assertIn("leads: 1 par", self.run_cli())

    def test_invalidos(self):
        self.fill()
        for field, val in [('alcance', -1), ('salvamentos', 'NaN'), ('leads', '1.5'),
                           ('estado', '24h'), ('hora','13:00'), ('gancho','mudou'),
                           ('par','P02'), ('formato','foto'), ('conversoes','-2')]:
            with self.subTest(field=field):
                copy = self.rows[0].copy()
                self.rows[0][field] = val
                self.run_cli(error=True)
                self.rows[0] = copy

    def test_metrica_em_rascunho(self):
        self.rows[0]['leads'] = 0
        self.run_cli(error=True)

    def test_duplicata(self):
        self.rows[-1] = self.rows[0]
        self.run_cli(error=True)

    def test_falta_linha(self):
        self.rows.pop()
        self.run_cli(error=True)
