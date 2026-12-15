"""Smoke tests: run scripts/assemble.py end to end and inspect the real GIF and MP4.

Requires Pillow and ffmpeg/ffprobe. If a tool is missing the test is SKIPPED
(never reported as passed).
"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

SKILL = Path(__file__).resolve().parents[1]
SCRIPT = SKILL / "scripts" / "assemble.py"
CELL = 100
ROWS = COLS = 3
MS = 400


def make_sheet(path: Path) -> None:
    """3x3 sheet of nine different cells, so the sequence is not static."""
    sheet = Image.new("RGB", (CELL * COLS, CELL * ROWS))
    for i in range(ROWS * COLS):
        r, c = divmod(i, COLS)
        color = ((i * 28) % 256, (255 - i * 28) % 256, (i * 50) % 256)
        sheet.paste(color, (c * CELL, r * CELL, (c + 1) * CELL, (r + 1) * CELL))
    sheet.save(path)


class SmokeOutputsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if shutil.which("ffmpeg") is None or shutil.which("ffprobe") is None:
            raise unittest.SkipTest("ffmpeg/ffprobe ausente: smoke de MP4 não executado")
        cls.tmp = Path(tempfile.mkdtemp())
        sheet = cls.tmp / "sheet.png"
        make_sheet(sheet)
        out = cls.tmp / "out" / "01"
        out.parent.mkdir()
        res = subprocess.run(
            [sys.executable, str(SCRIPT), str(sheet), str(out),
             "--rows", str(ROWS), "--cols", str(COLS), "--ms", str(MS)],
            capture_output=True, text=True)
        cls.returncode = res.returncode
        cls.stderr = res.stderr
        cls.gif = out.with_suffix(".gif")
        cls.mp4 = out.with_suffix(".mp4")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(getattr(cls, "tmp", ""), ignore_errors=True)

    def test_script_exits_zero(self):
        self.assertEqual(self.returncode, 0, self.stderr)

    def test_gif_has_nine_frames_loop_and_cell_size(self):
        self.assertTrue(self.gif.exists())
        with Image.open(self.gif) as im:
            self.assertEqual(im.size, (CELL, CELL))
            self.assertEqual(im.info.get("loop"), 0, "GIF deve repetir em loop")
            frames = 0
            durations = set()
            try:
                while True:
                    durations.add(im.info.get("duration"))
                    frames += 1
                    im.seek(im.tell() + 1)
            except EOFError:
                pass
        self.assertEqual(frames, ROWS * COLS)
        self.assertEqual(durations, {MS})

    def test_mp4_is_h264_with_cell_size_and_duration(self):
        self.assertTrue(self.mp4.exists())
        probe = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=codec_name,width,height,nb_frames",
             "-show_entries", "format=duration", "-of", "json", str(self.mp4)],
            capture_output=True, text=True, check=True)
        data = json.loads(probe.stdout)
        stream = data["streams"][0]
        self.assertEqual(stream["codec_name"], "h264")
        self.assertEqual((int(stream["width"]), int(stream["height"])), (CELL, CELL))
        expected = ROWS * COLS * MS / 1000
        self.assertAlmostEqual(float(data["format"]["duration"]), expected, delta=0.25)


if __name__ == "__main__":
    unittest.main()
