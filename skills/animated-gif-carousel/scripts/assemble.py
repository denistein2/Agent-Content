#!/usr/bin/env python3
"""Assemble a row-major spritesheet into a looping GIF and optional MP4.
Requires Pillow; MP4 additionally requires ffmpeg on PATH.
"""
import argparse
import shutil
import subprocess
from pathlib import Path
from PIL import Image, ImageChops

def split_frames(sheet, rows, cols, count):
    w, h = sheet.size
    if rows < 1 or cols < 1 or not 2 <= count <= rows * cols:
        raise ValueError("invalid grid/frame count")
    if w % cols or h % rows:
        raise ValueError("sheet dimensions must divide exactly into equal cells")
    cw, ch = w // cols, h // rows
    frames = [sheet.crop((i % cols * cw, i // cols * ch,
                          (i % cols + 1) * cw, (i // cols + 1) * ch)).convert("RGB")
              for i in range(count)]
    if all(ImageChops.difference(frames[0], f).getbbox() is None for f in frames[1:]):
        raise ValueError("all frames are identical; no animation")
    return frames

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("sheet", type=Path)
    p.add_argument("output", type=Path, help="output prefix, without extension")
    p.add_argument("--rows", type=int, default=3)
    p.add_argument("--cols", type=int, default=3)
    p.add_argument("--frames", type=int)
    p.add_argument("--ms", type=int, default=400)
    p.add_argument("--gif-only", action="store_true")
    args = p.parse_args()
    if not 20 <= args.ms <= 3000 or args.ms % 10:
        p.error("--ms must be 20–3000 and divisible by 10")
    if not args.gif_only and not shutil.which("ffmpeg"):
        p.error("ffmpeg unavailable; install or use --gif-only")
    with Image.open(args.sheet) as sheet:
        frames = split_frames(sheet, args.rows, args.cols,
                              args.frames if args.frames is not None else args.rows * args.cols)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    gif = args.output.with_suffix(".gif")
    frames[0].save(gif, save_all=True, append_images=frames[1:],
                   duration=args.ms, loop=0, disposal=2, optimize=False)
    with Image.open(gif) as check:
        if check.n_frames < 2:
            raise RuntimeError("GIF failed animation verification")
    print(f"{gif}: {frames[0].size}, {len(frames)} input frames")
    if not args.gif_only:
        mp4 = args.output.with_suffix(".mp4")
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-i", str(gif),
                        "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2,fps=30",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags",
                        "+faststart", "-an", str(mp4)], check=True)
        if not mp4.is_file() or mp4.stat().st_size == 0:
            raise RuntimeError("MP4 missing or empty")
        print(mp4)
    print("Manual visual QA and platform compatibility checks remain required.")

if __name__ == "__main__":
    main()
