"""Monta uma lista de cortes de imagem e uma mixagem independente, em quadros."""
import argparse
import json
import math
from pathlib import Path
import re
import subprocess as sp
import tempfile

import numpy as np

RATE = 48000


def ff(*args, log="error"):
    return sp.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", log,
                   "-n", *map(str, args)], stdout=sp.PIPE, stderr=sp.PIPE, check=True)


def integer(n, floor=0):
    if type(n) is not int or n < floor:
        raise ValueError(f"Quadro ou dimensão inválida: {n}")
    return n


def build(recipe, output, work):
    plan = json.loads(recipe.read_text(encoding="utf-8"))
    fps, w, h = [integer(plan[k], 1) for k in ("fps", "width", "height")]
    if w % 2 or h % 2 or not plan["audio"] or not plan["video"]:
        raise ValueError("Informe dimensões pares, vídeo e som")

    def sample(frame):
        return round(frame * RATE / fps)

    def source(cut):
        return (recipe.parent / cut["file"]).resolve(strict=True)

    total = sum(integer(c["frames"], 1) for c in plan["video"])
    mix = np.zeros((sample(total), 2), dtype=np.float32)
    for cut in plan["audio"]:
        begin = integer(cut["in"])
        at = integer(cut["at"])
        count = integer(cut["frames"], 1)
        if at + count > total:
            raise ValueError("Som ultrapassa a linha do tempo")
        start = sample(at)
        size = sample(at + count) - start
        data = ff("-ss", begin / fps, "-i", source(cut), "-t", (size + 2) / RATE,
                  "-map", "0:a:0", "-ac", 2, "-ar", RATE, "-f", "f32le", "-").stdout
        y = np.frombuffer(data, "<f4").reshape(-1, 2)[:size].copy()
        if len(y) < size:
            raise ValueError("Áudio de origem insuficiente")
        fade = float(cut.get("fade_ms", 12))
        gain = float(cut.get("gain_db", 0))
        if not (0 <= fade and math.isfinite(fade) and -96 <= gain <= 24):
            raise ValueError("Rampa ou ganho inválido")
        k = min(round(fade * RATE / 1000), size // 2)
        if k:
            ramp = (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, k)))[:, None]
            y[:k] *= ramp
            y[-k:] *= ramp[::-1]
        mix[start:start + size] += y * (10 ** (gain / 20))

    raw = work / "mix.f32"
    mix.astype("<f4").tofile(raw)
    sound = ["-f", "f32le", "-ar", RATE, "-ac", 2, "-i", raw]
    norm = "loudnorm=I=-14:TP=-1.8:LRA=11"
    scan = ff(*sound, "-af", norm + ":print_format=json", "-f", "null", "-", log="info")
    result = json.loads(re.search(rb'\{[^{}]*"input_i"[^{}]*\}', scan.stderr).group())
    for key in ("I", "TP", "LRA", "thresh"):
        value = float(result["input_" + key.lower()])
        if not math.isfinite(value):
            raise ValueError("Faixa silenciosa ou curta demais para normalizar")
        norm += f":measured_{key}={value}"
    norm += ":offset=" + result["target_offset"] + ":linear=true,aresample=48000"
    norm += f",apad,atrim=end_sample={len(mix)},asetpts=N/SR/TB"
    picture = work / "cortes.yuv"
    with picture.open("xb") as out:
        for cut in plan["video"]:
            count = cut["frames"]
            filt = (f"fps={fps},scale={w}:{h}:force_original_aspect_ratio=decrease:"
                    f"force_divisible_by=2,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p")
            # Um trecho por vez, sem acumular o vídeo na RAM.
            pos = out.tell()
            sp.run(["ffmpeg", "-v", "error", "-nostdin", "-xerror", "-ss",
                    str(integer(cut["in"]) / fps), "-i", str(source(cut)), "-map", "0:V:0",
                    "-vf", filt, "-frames:v", str(count), "-f", "rawvideo", "-"],
                   stdout=out, check=True)
            if out.tell() - pos != w * h * 3 // 2 * count:
                raise ValueError("Vídeo de origem insuficiente")
    ff("-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{w}x{h}", "-r", fps,
       "-i", picture, *sound, "-map", "0:v", "-map", "1:a", "-af", norm,
       "-c:v", "libx264", "-preset", "fast", "-crf", 17, "-c:a", "aac",
       "-b:a", "224k", "-movflags", "+faststart", "-f", "mp4", output)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("recipe", type=Path)
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    if args.output.exists():
        cli.error("Saída existente. Escolha outra versão.")
    try:
        with tempfile.TemporaryDirectory() as tmp:
            build(args.recipe, args.output, Path(tmp))
    except sp.CalledProcessError as exc:
        raise SystemExit((exc.stderr or b"Falha no FFmpeg").decode(errors="replace"))
