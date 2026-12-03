#!/usr/bin/env python3
"""Measure the style of a reference video so it can be reproduced on purpose.

Usage:
  python3 analyze_reference.py <url-or-file> --name <style-slug> [--out styles/<slug>]
                               [--scene 0.30] [--transcribe]

Writes into --out (default: styles/<slug>/ in the repo):
  source.<ext>          the downloaded reference (URLs only; git-ignored)
  analysis.json         every number below, machine-readable
  ANALYSIS.md           the same numbers, readable
  shots.jpg             one frame from the middle of every shot, with timestamps
  hook.jpg              the first 3 s at 4 fps (thumbnail + hook)
  frames/               full-size stills (one per shot, max 24) to study type, layout and captions

Measured: format, duration, cuts (ffmpeg scene score), shot-length stats, pace over time,
palette (weighted), brightness/saturation, motion energy per second, loudness, tempo and
how many cuts land on a beat, and — with --transcribe and an ElevenLabs key — words per second.
What it cannot measure (fonts, caption design, transitions' shape, mood) is read from the
sheets by looking at them; STYLE.md records which is which.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import statistics as st
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parents[4]


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def fetch(src: str, out: Path) -> Path:
    if re.match(r"^https?://", src):
        tmpl = str(out / "source.%(ext)s")
        r = run(["yt-dlp", "-q", "--no-playlist", "-f", "bv*[height<=1920]+ba/b", "--merge-output-format", "mp4",
                 "-o", tmpl, src])
        files = sorted(out.glob("source.*"))
        if r.returncode != 0 or not files:
            sys.exit(f"download failed: {r.stderr.strip()[-400:]}")
        return files[0]
    p = Path(src).expanduser().resolve()
    if not p.exists():
        sys.exit(f"not found: {p}")
    return p


def probe(p: Path) -> dict:
    r = run(["ffprobe", "-v", "error", "-show_entries",
             "stream=codec_type,width,height,r_frame_rate:format=duration", "-of", "json", str(p)])
    j = json.loads(r.stdout)
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), {})
    num, den = (v.get("r_frame_rate", "30/1").split("/") + ["1"])[:2]
    return {"width": v.get("width"), "height": v.get("height"),
            "fps": round(float(num) / float(den or 1), 2),
            "duration": round(float(j["format"]["duration"]), 3),
            "has_audio": any(s["codec_type"] == "audio" for s in j["streams"])}


def detect_cuts(p: Path, thr: float) -> list[float]:
    r = run(["ffmpeg", "-hide_banner", "-i", str(p), "-filter:v",
             f"select='gt(scene,{thr})',showinfo", "-an", "-f", "null", "-"])
    ts = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    ts += spike_cuts(p)  # catches dark-to-dark and same-palette cuts the scene score misses
    out = []
    for t in sorted(ts):  # merge flashes / double hits closer than 0.12 s
        if not out or t - out[-1] > 0.12:
            out.append(round(t, 3))
    return out


def spike_cuts(p: Path, fps: int = 30) -> list[float]:
    """A frame whose difference from the previous one jumps far above its neighbours is a cut."""
    w, h = 64, 114
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"fps={fps},scale={w}:{h},format=gray",
                        "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, dtype=np.uint8)
    n = a.size // (w * h)
    if n < 3:
        return []
    a = a[: n * w * h].reshape(n, h, w).astype(np.int16)
    d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
    cuts = []
    for i in range(len(d)):
        lo, hi = max(0, i - 8), min(len(d), i + 9)
        neigh = np.delete(d[lo:hi], i - lo)
        base = float(np.median(neigh)) if neigh.size else 0.0
        if d[i] > 6 and d[i] > 4 * base + 2:
            cuts.append((i + 1) / fps)
    return cuts


def grab(p: Path, t: float, w: int = 0) -> Image.Image:
    from io import BytesIO
    vf = ["-vf", f"scale={w}:-2"] if w else []
    # the video track can end before the container (audio tail): step back until a frame exists
    for back in (0, 0.25, 0.5, 1.0, 2.0, 4.0):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t - back):.3f}", "-i", str(p),
                            "-frames:v", "1", *vf, "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
        if r.stdout:
            return Image.open(BytesIO(r.stdout)).convert("RGB")
    raise RuntimeError(f"no video frame near t={t:.2f}s in {p}")


def font(size):
    for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def sheet(images: list[tuple[str, Image.Image]], cols: int, out: Path, tw: int = 240):
    if not images:
        return
    th = int(tw * images[0][1].height / images[0][1].width)
    rows = (len(images) + cols - 1) // cols
    S = Image.new("RGB", (cols * tw, rows * th), (20, 20, 20))
    d = ImageDraw.Draw(S)
    f = font(18)
    for i, (label, im) in enumerate(images):
        x, y = (i % cols) * tw, (i // cols) * th
        S.paste(im.resize((tw, th)), (x, y))
        d.rectangle([x, y, x + 8 + len(label) * 11, y + 24], fill=(0, 0, 0))
        d.text((x + 4, y + 2), label, fill=(255, 220, 0), font=f)
    S.save(out, quality=88)


def palette(frames: list[Image.Image], k: int = 16) -> list[dict]:
    strip = Image.new("RGB", (64 * len(frames), 64))
    for i, f in enumerate(frames):
        strip.paste(f.resize((64, 64)), (64 * i, 0))
    q = strip.quantize(colors=k, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()[: k * 3]
    counts = sorted(q.getcolors(), reverse=True)
    tot = sum(c for c, _ in counts)
    merged: list[list] = []  # fold near-identical colours (RGB distance < 36) into the larger one
    for c, i in counts:
        rgb = np.array(pal[i * 3:i * 3 + 3], dtype=float)
        for m in merged:
            if np.linalg.norm(m[0] - rgb) < 36:
                m[1] += c
                break
        else:
            merged.append([rgb, c])
    merged.sort(key=lambda m: -m[1])
    return [{"hex": "#%02x%02x%02x" % tuple(int(v) for v in m[0]), "share": round(m[1] / tot, 3)}
            for m in merged if m[1] / tot >= 0.004]


def accents(pal: list[dict]) -> list[str]:
    """The most saturated, not-too-dark colours: what a style uses for emphasis, however little area."""
    def sat(hx):
        r, g, b = (int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5))
        mx, mn = max(r, g, b), min(r, g, b)
        return 0 if mx < 0.15 else (mx - mn) / mx
    return [c["hex"] for c in sorted(pal, key=lambda c: -sat(c["hex"])) if sat(c["hex"]) > 0.35][:3]


def tone(frames):
    hsv = [np.asarray(f.resize((96, 96)).convert("HSV"), dtype=np.float32) for f in frames]
    s = np.mean([h[..., 1].mean() for h in hsv]) / 255
    v = np.mean([h[..., 2].mean() for h in hsv]) / 255
    return round(float(v), 3), round(float(s), 3)


def motion_energy(p: Path, dur: float) -> list[float]:
    """Mean absolute frame difference per second (0-255 scale), sampled at 6 fps, 64x114 grey."""
    w, h = 64, 114
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"fps=6,scale={w}:{h},format=gray",
                        "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, dtype=np.uint8)
    n = a.size // (w * h)
    if n < 2:
        return []
    a = a[: n * w * h].reshape(n, h, w).astype(np.int16)
    d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
    per = [float(d[i * 6:(i + 1) * 6].mean()) for i in range(int(np.ceil(len(d) / 6)))]
    return [round(x, 1) for x in per]


def audio_stats(p: Path, cuts: list[float]) -> dict:
    out = {}
    r = run(["ffmpeg", "-hide_banner", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"])
    m = re.search(r"Summary:.*?I:\s+(-?[0-9.]+) LUFS.*?Peak:\s+(-?[0-9.]+|-inf) dBFS", r.stderr, re.S)
    if m:
        out["integrated_lufs"] = float(m.group(1))
        out["true_peak_dbfs"] = m.group(2)
    try:
        import librosa
        with tempfile.TemporaryDirectory() as td:
            wav = Path(td) / "a.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", "22050", str(wav)], check=True)
            y, sr = librosa.load(str(wav), sr=22050)
        tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
        bt = librosa.frames_to_time(beats, sr=sr)
        out["tempo_bpm"] = round(float(np.atleast_1d(tempo)[0]), 1)
        if len(bt) and cuts:
            near = [min(abs(bt - c)) <= 0.08 for c in cuts]
            out["cuts_on_beat_pct"] = round(100 * sum(near) / len(near))
        rms = librosa.feature.rms(y=y)[0]
        out["quiet_fraction"] = round(float((rms < 0.01).mean()), 3)
    except Exception as e:  # noqa: BLE001
        out["tempo_note"] = f"tempo not measured: {e.__class__.__name__}"
    return out


def speech(p: Path, out: Path) -> dict:
    helper = REPO / ".claude/skills/video-use/helpers/transcribe.py"
    env = dict(os.environ)
    env.setdefault("ELEVENLABS_API_KEY", "proxy-injected")
    r = subprocess.run([sys.executable, str(helper), str(p), "--edit-dir", str(out / "edit")], env=env,
                       capture_output=True, text=True)
    js = list((out / "edit" / "transcripts").glob("*.json"))
    if r.returncode != 0 or not js:
        return {"speech_note": "transcription failed: " + (r.stderr or r.stdout)[-200:]}
    d = json.load(open(js[0]))
    words = [w for w in d.get("words", []) if w.get("type") == "word"]
    if not words:
        return {"words": 0}
    span = words[-1]["end"] - words[0]["start"]
    return {"words": len(words), "words_per_sec": round(len(words) / max(span, 0.1), 2),
            "speech_starts_at": round(words[0]["start"], 2), "transcript": d.get("text", "").strip()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--name", required=True)
    ap.add_argument("--out")
    ap.add_argument("--scene", type=float, default=0.30, help="cut threshold (0.2 sensitive … 0.45 strict)")
    ap.add_argument("--transcribe", action="store_true")
    a = ap.parse_args()

    out = Path(a.out) if a.out else REPO / "styles" / a.name
    (out / "frames").mkdir(parents=True, exist_ok=True)
    src = fetch(a.src, out)
    info = probe(src)
    dur = info["duration"]
    cuts = [c for c in detect_cuts(src, a.scene) if 0.05 < c < dur - 0.05]
    bounds = [0.0] + cuts + [dur]
    shots = [round(b - a_, 3) for a_, b in zip(bounds, bounds[1:])]

    mids = [(bounds[i] + bounds[i + 1]) / 2 for i in range(len(shots))]
    pick = mids if len(mids) <= 48 else [mids[int(i * len(mids) / 48)] for i in range(48)]
    imgs = [(f"{t:.1f}s", grab(src, t, 480)) for t in pick]
    sheet(imgs, 6, out / "shots.jpg")
    hook = [(f"{t:.2f}", grab(src, t, 480)) for t in np.arange(0, min(3.0, dur - 0.05), 0.25)]
    sheet(hook, 6, out / "hook.jpg")
    for i, t in enumerate(pick[:24]):
        grab(src, t).save(out / "frames" / f"shot{i + 1:02d}_{t:.1f}s.jpg", quality=90)

    sample = [grab(src, t, 320) for t in np.linspace(0.1, dur - 0.1, min(24, max(6, len(pick))))]
    bright, sat = tone(sample)
    energy = motion_energy(src, dur)
    thirds = [round(len([c for c in cuts if lo <= c < hi]) / max(hi - lo, 0.1), 2)
              for lo, hi in [(0, dur / 3), (dur / 3, 2 * dur / 3), (2 * dur / 3, dur)]]

    res = {"source": a.src, "format": info,
           "aspect": f"{info['width']}x{info['height']}",
           "cuts": cuts,
           "shots": {"count": len(shots), "mean_s": round(st.mean(shots), 2),
                     "median_s": round(st.median(shots), 2), "min_s": min(shots), "max_s": max(shots),
                     "cuts_per_sec": round(len(cuts) / dur, 2),
                     "cuts_per_sec_by_third": thirds,
                     "first_cut_at": cuts[0] if cuts else None,
                     "lengths": shots},
           "look": {"palette": (pl := palette(sample)), "accents": accents(pl), "brightness": bright, "saturation": sat},
           "motion_energy_per_sec": energy,
           "audio": audio_stats(src, cuts) if info["has_audio"] else {"note": "no audio"}}
    if a.transcribe and info["has_audio"]:
        res["speech"] = speech(src, out)
    json.dump(res, open(out / "analysis.json", "w"), indent=1)

    s, au, sp = res["shots"], res["audio"], res.get("speech", {})
    pal = " ".join(f"`{c['hex']}` {int(c['share'] * 100)}%" for c in res["look"]["palette"])
    md = f"""# Measured: {a.name}

Source: {a.src}
Format: {res['aspect']} @ {info['fps']} fps, {dur:.1f}s, audio: {info['has_audio']}

## Editing rhythm
- Shots: **{s['count']}**, mean **{s['mean_s']}s**, median {s['median_s']}s (min {s['min_s']}s, max {s['max_s']}s)
- Cuts per second: **{s['cuts_per_sec']}** overall; by thirds {s['cuts_per_sec_by_third']}
- First cut at: {str(s['first_cut_at']) + 's' if s['first_cut_at'] is not None else 'no cuts'}
- Motion energy per second (0 still … 40+ very busy): {energy}

## Look
- Palette (share of frame area): {pal}
- Accents (most saturated): {' '.join('`'+c+'`' for c in res['look']['accents']) or 'none'}
- Mean brightness {bright} · saturation {sat} (0–1)

## Sound
- Loudness: {au.get('integrated_lufs', '?')} LUFS, true peak {au.get('true_peak_dbfs', '?')} dBFS
- Tempo: {au.get('tempo_bpm', '?')} BPM · cuts on a beat: {au.get('cuts_on_beat_pct', '?')}% · quiet fraction {au.get('quiet_fraction', '?')}
""" + (f"- Speech: {sp.get('words_per_sec', '?')} words/s, starts at {sp.get('speech_starts_at', '?')}s\n" if sp else "") + """
## Sheets
- `hook.jpg` — first 3 s at 4 fps · `shots.jpg` — every shot · `frames/` — full-size stills
"""
    (out / "ANALYSIS.md").write_text(md)
    print(md)


if __name__ == "__main__":
    main()
