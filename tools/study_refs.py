#!/usr/bin/env python3
"""Turn reference videos into things a model can study (stills, not motion).

For each <dir>/*.mp4 writes <dir>/_study/<stem>/:
  stats.json   duration, shots, cut times, shot lengths, loudness
  beats.jpg    a frame every ~2.5 s plus one after each hard cut (max 30), in order
  hook.jpg     first 3 s at 4 fps (how the video opens)
  motion_N.jpg 2 s at 4 fps at 25/50/75% of the video (how things move frame to frame)
Motion-graphics films often morph instead of cutting, so "shots" undercounts scenes; beats.jpg covers both.

Usage: python3 study_refs.py <videos_dir> [--force] [--jobs N]
Needs ffmpeg/ffprobe. Reference videos are for study only; never reuse their footage or audio.
"""
import json, re, statistics, subprocess, sys, tempfile
from pathlib import Path

W = 384  # thumbnail width


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def duration(v):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)]).stdout.strip())


def cut_times(v):
    err = run(["ffmpeg", "-i", str(v), "-vf", "select='gt(scene,0.2)',showinfo", "-an", "-f", "null", "-"]).stderr
    return [round(float(t), 2) for t in re.findall(r"pts_time:([\d.]+)", err)]


def loudness(v):
    err = run(["ffmpeg", "-i", str(v), "-vn", "-af", "ebur128", "-f", "null", "-"]).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    return float(m[-1]) if m else None


def grid(v, times, out, cols):
    """Grab a frame at each time, label it, tile into one image."""
    with tempfile.TemporaryDirectory() as tmp:
        for i, t in enumerate(times):
            run(["ffmpeg", "-y", "-ss", f"{t:.2f}", "-i", str(v), "-frames:v", "1",
                 "-vf", f"scale={W}:-2,drawtext=text='{t:.1f}s':x=6:y=6:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6",
                 f"{tmp}/{i:03d}.png"])
        n = len(list(Path(tmp).glob("*.png")))
        if not n:
            return
        rows = (n + cols - 1) // cols
        run(["ffmpeg", "-y", "-framerate", "1", "-i", f"{tmp}/%03d.png",
             "-vf", f"tile={cols}x{rows}:padding=4:color=black", "-frames:v", "1", "-q:v", "3", str(out)])


def study(v, force=False):
    out = v.parent / "_study" / v.stem
    if (out / "stats.json").exists() and not force:
        return "skip"
    out.mkdir(parents=True, exist_ok=True)
    d = duration(v)
    cuts = [t for t in cut_times(v) if 0.2 < t < d - 0.2]
    bounds = [0.0, *cuts, d]
    shots = [(bounds[i], bounds[i + 1]) for i in range(len(bounds) - 1)]
    lens = [round(b - a, 2) for a, b in shots]
    stats = {
        "file": v.name, "duration_s": round(d, 2), "shots": len(shots),
        "avg_shot_s": round(statistics.mean(lens), 2), "median_shot_s": round(statistics.median(lens), 2),
        "cuts_per_min": round(len(cuts) / d * 60, 1), "cut_times": cuts,
        "shot_lengths": lens, "integrated_lufs": loudness(v),
    }
    # every ~2.5 s, plus just after each hard cut; max 30 evenly picked
    step = max(2.5, d / 30)
    times = sorted({round(i * step, 1) for i in range(int(d / step) + 1)} | {round(c + 0.3, 1) for c in cuts})
    times = [t for t in times if t < d - 0.1]
    if len(times) > 30:
        times = [times[round(i * (len(times) - 1) / 29)] for i in range(30)]
    grid(v, times, out / "beats.jpg", cols=6)
    grid(v, [i / 4 for i in range(12)], out / "hook.jpg", cols=6)
    for n, frac in enumerate((0.25, 0.5, 0.75), 1):
        t0 = d * frac
        grid(v, [t0 + i / 4 for i in range(8)], out / f"motion_{n}.jpg", cols=4)
    (out / "stats.json").write_text(json.dumps(stats, indent=1))  # written last = done marker
    return f"{stats['shots']} shots, {stats['avg_shot_s']}s avg"


def selftest():
    """Shot maths on a fake cut list, no ffmpeg."""
    d, cuts = 10.0, [2.0, 5.0]
    bounds = [0.0, *cuts, d]
    lens = [bounds[i + 1] - bounds[i] for i in range(len(bounds) - 1)]
    assert lens == [2.0, 3.0, 5.0] and statistics.median(lens) == 3.0
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest(); sys.exit()
    root = Path(sys.argv[1])
    force = "--force" in sys.argv
    jobs = int(sys.argv[sys.argv.index("--jobs") + 1]) if "--jobs" in sys.argv else 1
    vids = [v for v in sorted(root.glob("*.mp4")) if not v.with_suffix(".mp4.part").exists()]
    from concurrent.futures import ThreadPoolExecutor  # ffmpeg does the work; threads just wait on it
    with ThreadPoolExecutor(jobs) as ex:
        for v, r in zip(vids, ex.map(lambda v: study(v, force), vids)):
            print(v.name[:70], "→", r, flush=True)
