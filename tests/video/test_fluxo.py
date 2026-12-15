"""Teste local sem rede, dados de cliente ou arquivos de fixture persistentes."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2] / ".agents" / "skills"


def run_skill(skill, script, *params, status=0):
    file = ROOT / ("agent-content-video-" + skill) / "scripts" / (script + ".py")
    res = subprocess.run([sys.executable, file, *params], capture_output=True, text=True)
    if res.returncode != status:
        raise AssertionError((res.returncode, res.stdout, res.stderr))
    if res.stdout:
        return json.loads(res.stdout)


class TestVideo(unittest.TestCase):
    def test_pipeline(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            original = base / "palco.mp4"
            silent = base / "apoio.mp4"
            cmd = ["ffmpeg", "-v", "error", "-n"]
            subprocess.run([*cmd, "-f", "lavfi", "-i", "testsrc2=s=256x144:r=24:d=4",
                            "-f", "lavfi", "-i", "sine=f=560:d=4:r=48000",
                            "-c:v", "libx264", "-c:a", "aac", original], check=True)
            subprocess.run([*cmd, "-stream_loop", "1", "-i", original,
                            "-an", "-c:v", "copy", silent], check=True)
            report = run_skill("diagnostico", "mapear", silent, original)
            self.assertEqual([x["audio"] for x in report["fontes"]], [False, True])
            self.assertGreaterEqual(len(report["pares"][0]["intervalos_s"]), 2)
            bad = run_skill("revisao", "verificar", silent, base / "muted", status=2)
            self.assertIn("Sem faixa de áudio", bad["falhas"])
            spec = {"width": 256, "height": 144, "fps": 24,
                    "video": [{"file": original.name, "in": 0, "frames": 40},
                              {"file": silent.name, "in": 15, "frames": 40}],
                    "audio": [{"file": original.name, "in": 2, "at": 0, "frames": 80}]}
            plan, final = base / "cut.json", base / "montagem.mp4"
            plan.write_text(json.dumps(spec))
            run_skill("montagem", "montar", plan, final)
            run_skill("montagem", "montar", plan, final, status=2)
            ok = run_skill("revisao", "verificar", final, base / "valid",
                           "--size", "256x144", "--fps", "24", "--duration", "3.333",
                           "--cuts", "1.6667")
            self.assertFalse(ok["falhas"])
            self.assertEqual(ok["revisao_humana"], "PENDENTE")
            self.assertTrue({39, 40, 41} <= set(ok["medicoes"]["quadros"].values()))
            wrong = run_skill("revisao", "verificar", final, base / "wrong",
                              "--duration", "5", "--subs", status=2)
            self.assertEqual(len(wrong["falhas"]), 2)


if __name__ == "__main__":
    unittest.main()
