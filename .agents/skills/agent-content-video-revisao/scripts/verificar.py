"""Medição local e fotogramas de revisão de um MP4. Não aprova conteúdo."""
import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess as sp


def check(args):
    f = str(args.file.resolve(strict=True))
    info = json.loads(sp.check_output(["ffprobe", "-v", "error", "-show_streams",
                                      "-show_format", "-of", "json", f]))
    streams = info["streams"]
    video = next(x for x in streams if x["codec_type"] == "video"
                 and not x.get("disposition", {}).get("attached_pic"))
    audio = next((x for x in streams if x["codec_type"] == "audio"), None)
    fps = float(Fraction(video["avg_frame_rate"]))
    length = float(video["duration"])
    tol = max(1 / fps, 0.05)
    errors, review = [], []
    if "mp4" not in info["format"]["format_name"].split(",") or (
            video["codec_name"], video["pix_fmt"]) != ("h264", "yuv420p"):
        errors.append("Formato fora de MP4 H.264 yuv420p")
    if args.size and args.size != f'{video["width"]}x{video["height"]}':
        errors.append("Dimensões inesperadas")
    if args.fps and abs(args.fps - fps) > 0.001:
        errors.append("Cadência inesperada")
    if args.duration and abs(length - args.duration) > tol:
        errors.append("Duração inesperada")
    if args.subs and not any(x["codec_type"] == "subtitle" for x in streams):
        errors.append("Sem faixa de legenda")
    cmd = ["ffmpeg", "-hide_banner", "-nostdin", "-nostats", "-xerror", "-i", f,
           "-map", "0:V:0", "-vf", "blackdetect=d=0.08:pix_th=0.06"]
    if audio:
        if audio["codec_name"] != "aac":
            errors.append("Esperado AAC")
        for attr in ("duration", "start_time"):
            if attr not in audio or attr not in video or abs(
                    float(audio[attr]) - float(video[attr])) > tol:
                errors.append("Divergência ou ausência de " + attr)
        cmd += ["-map", "0:a:0", "-af",
                "ebur128=peak=true:framelog=verbose,silencedetect=noise=-51dB:d=0.4"]
    elif not args.silent:
        errors.append("Sem faixa de áudio")
    out = sp.run(cmd + ["-f", "null", "-"], capture_output=True, text=True)
    if out.returncode:
        errors.append("Falha de decodificação")
    review.extend(x.split("] ")[-1] for x in out.stderr.splitlines()
                  if re.search(r"black_start:|silence_(start|end):", x))
    measurements = {}
    if audio:
        def measure(label):
            values = re.findall(label + r":\s*([-+\d.inf]+)\s+(?:LUFS|dBFS)", out.stderr)
            return float(values[-1]) if values else float("-inf")
        db, peak = measure("I"), measure("Peak")
        if not math.isfinite(db) or not math.isfinite(peak) or db <= -69.9:
            errors.append("Áudio silencioso ou sem medição válida")
        else:
            measurements.update(lufs=db, pico_dbtp=peak)
            if not -16 <= db <= -12 or peak > -1.4:
                review.append("Conferir nível e pico")
    if not all(0 < c < length for c in args.cuts):
        raise ValueError("Corte fora do vídeo")
    args.folder.mkdir(parents=True, exist_ok=False)
    (args.folder / "ffmpeg.log").write_text(out.stderr, encoding="utf8")
    if not out.returncode:
        last = int(video.get("nb_frames") or round(length * fps)) - 1
        frames = {0, last // 2, last}
        for t in args.cuts:
            frames.update(round(t * fps) + k for k in (-1, 0, 1))
        frames = sorted(n for n in frames if 0 <= n <= last)
        select = "+".join(f"eq(n,{n})" for n in frames)
        sp.run(["ffmpeg", "-v", "error", "-nostdin", "-n", "-i", f, "-map", "0:V:0",
                "-vf", f"select='{select}'", "-fps_mode", "passthrough",
                str(args.folder / "quadro-%04d.png")], check=True)
        pngs = sorted(args.folder.glob("quadro-*.png"))
        if len(pngs) != len(frames):
            errors.append("Amostra de quadros incompleta")
        measurements["quadros"] = dict(zip([p.name for p in pngs], frames))
    digest = hashlib.sha256()
    with open(f, "rb") as inp:
        for block in iter(lambda: inp.read(1048576), b""):
            digest.update(block)
    report = dict(sha256=digest.hexdigest(), duracao=length, fps=fps,
                  audio=bool(audio), medicoes=measurements, falhas=errors,
                  inspecionar=review, revisao_humana="PENDENTE")
    result = json.dumps(report, ensure_ascii=False, indent=2)
    (args.folder / "relatorio.json").write_text(result, encoding="utf-8")
    print(result)
    return 2 if errors else 0


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", type=Path)
    p.add_argument("folder", type=Path)
    p.add_argument("--duration", type=float)
    p.add_argument("--fps", type=float)
    p.add_argument("--size")
    p.add_argument("--cuts", nargs="+", type=float, default=[])
    p.add_argument("--subs", action="store_true")
    p.add_argument("--silent", action="store_true", help="Permitir ausência de faixa")
    raise SystemExit(check(p.parse_args()))
