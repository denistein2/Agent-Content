"""Testes locais do inventário da skill de economia de tokens em vídeo. Sem rede."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

RAIZ = Path(__file__).resolve().parents[2]
SCRIPT = RAIZ / ".agents" / "skills" / "economia-de-tokens-em-video" / "scripts" / "inventario.py"


class TestInventarioVideo(unittest.TestCase):
    def rodar(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-I", "-X", "utf8", str(SCRIPT), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )

    def test_lacunas_e_entregaveis(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "video-teste"
            (base / "frames").mkdir(parents=True)
            (base / "qa").mkdir()
            (base / "brief.json").write_text(
                json.dumps({"id": "teste", "fps": 30, "duracao": 0.2, "cenas": []}),
                encoding="utf-8",
            )
            (base / "scene.html").write_text("<html></html>", encoding="utf-8")
            (base / "estado-video.md").write_text("# Estado\n", encoding="utf-8")
            for i in range(6):
                if i in (4, 5):
                    continue
                (base / "frames" / f"f_{i:04d}.png").write_bytes(b"png")
            (base / "saida.mp4").write_bytes(b"mp4")
            (base / "capa-principal.jpg").write_bytes(b"jpg")
            (base / "track.wav").write_bytes(b"wav")

            r = self.rodar(str(base))

            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("frames: 4/6; faltam 2: 4-5", r.stdout)
            self.assertIn("estado: estado-video.md", r.stdout)
            self.assertIn("scene.html: sha256=", r.stdout)
            self.assertIn("saida.mp4: 3 B; sha256=", r.stdout)
            self.assertIn("capa-principal.jpg: 3 B; sha256=", r.stdout)
            self.assertIn("qa: 0 arquivo(s)", r.stdout)

    def test_sequencia_completa_e_brief_invalido(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "video-cheio"
            (base / "frames").mkdir(parents=True)
            (base / "brief.json").write_text("{invalido", encoding="utf-8")
            for i in range(3):
                (base / "frames" / f"f_{i:04d}.png").write_bytes(b"png")

            r = self.rodar(str(base), "--fps", "30", "--duracao", "0.1")

            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("brief.json inválido", r.stdout)
            self.assertIn("frames: 3/3 (sequência completa)", r.stdout)
            self.assertIn("entregáveis (0):", r.stdout)

    def test_pasta_inexistente(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = self.rodar(str(Path(tmp) / "nao-existe"))
        self.assertEqual(r.returncode, 2)
        self.assertIn("Pasta não existe", r.stderr)


if __name__ == "__main__":
    unittest.main()
