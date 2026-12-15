import sys
import unittest
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from assemble import split_frames

class SplitFramesTest(unittest.TestCase):
    def test_row_major(self):
        sheet = Image.new("RGB", (4, 4))
        colors = ["red", "green", "blue", "white"]
        for i, color in enumerate(colors):
            sheet.paste(color, (i % 2 * 2, i // 2 * 2, i % 2 * 2 + 2, i // 2 * 2 + 2))
        frames = split_frames(sheet, 2, 2, 4)
        self.assertEqual([f.getpixel((0, 0)) for f in frames],
                         [(255, 0, 0), (0, 128, 0), (0, 0, 255), (255, 255, 255)])
        self.assertEqual([f.size for f in frames], [(2, 2)] * 4)

    def test_reject_nondivisible_dimensions(self):
        with self.assertRaisesRegex(ValueError, "divide"):
            split_frames(Image.new("RGB", (5, 4)), 2, 2, 4)

    def test_reject_static_sheet(self):
        with self.assertRaisesRegex(ValueError, "identical"):
            split_frames(Image.new("RGB", (4, 4)), 2, 2, 4)

    def test_reject_frame_count(self):
        with self.assertRaisesRegex(ValueError, "count"):
            split_frames(Image.new("RGB", (4, 4)), 2, 2, 5)

if __name__ == "__main__":
    unittest.main()
