"""Inventário e coincidências visuais aproximadas entre arquivos locais."""
import argparse
import hashlib
import itertools
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree


def probe(path, fps):
    info = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-of", "json", "-show_entries",
        "format=duration:stream=codec_type,codec_name,width,height,avg_frame_rate,"
        "r_frame_rate,duration,start_time,channels,sample_rate,color_space", str(path)]))
    info["arquivo"] = path.name
    info["audio"] = any(x["codec_type"] == "audio" for x in info["streams"])
    digest = hashlib.sha256()
    with path.open("rb") as inp:
        for block in iter(lambda: inp.read(1048576), b""):
            digest.update(block)
    info["sha256"] = digest.hexdigest()
    raw = subprocess.check_output([
        "ffmpeg", "-nostdin", "-v", "error", "-xerror", "-threads", "2",
        "-i", str(path), "-map", "0:V:0", "-filter_threads", "1", "-vf",
        f"fps={fps},scale=32:18:flags=area,format=gray", "-f", "rawvideo", "-"])
    frames = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 576)
    if not len(frames):
        raise ValueError(f"Sem quadros para comparar em {path.name}")
    return info, frames


def spans(a, b, fps, rms, minimum):
    distances, indices = cKDTree(b).query(a, workers=2)
    start = None
    for i in range(len(a) + 1):
        match = i < len(a) and distances[i] <= 24 * rms
        if start is not None and (not match or abs(i - shift - indices[i]) > 2):
            count = min(i - start, len(b) - (start - shift))
            if count >= fps * minimum and np.mean(np.std(a[start:i], axis=0)) >= 0.8:
                def interval(x):
                    return [round(t / fps, 4) for t in (x, x + count)]
                yield {"a": interval(start), "b": interval(start - shift)}
            start = None
        if start is None and match:
            start, shift = i, i - int(indices[i])


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("files", nargs="+", type=Path)
    cli.add_argument("--fps", type=int, default=24)
    cli.add_argument("--rms", type=float, default=4.0)
    cli.add_argument("--minimum", type=float, default=0.5)
    args = cli.parse_args()
    if not (1 <= args.fps <= 120 and args.minimum > 0 and 0 < args.rms <= 255):
        cli.error("Confira fps, tolerância e duração mínima")
    files, frames = zip(*(probe(p.resolve(strict=True), args.fps) for p in args.files))
    pairs = []
    for i, j in itertools.combinations(range(len(files)), 2):
        hits = list(spans(frames[i], frames[j], args.fps, args.rms, args.minimum))
        pairs.append({"indices_ab": [i, j], "intervalos_s": hits})
    print(json.dumps({"grade_fps": args.fps, "fontes": files, "pares": pairs},
                     indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
