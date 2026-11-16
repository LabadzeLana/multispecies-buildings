#!/usr/bin/env python3
"""tools/make_ambience_audio.py — builds a page's looping ambience for shared/dogs-ambience.js.

Reads a source recording (never modified) and writes <out-base>.m4a (AAC) and <out-base>.ogg
(Opus): raised to a target integrated loudness with a peak limiter, then made into a seamless
loop by cross-fading its tail into its head (equal power), so a plain looping buffer has no
gap or click. All metadata is dropped.

Needs numpy and an ffmpeg binary (found on PATH, or the one bundled with imageio-ffmpeg).

Usage:
    python3 tools/make_ambience_audio.py <source> <out-base> [--lufs -26] [--xfade 3]
Example:
    python3 tools/make_ambience_audio.py building/building.WAV media/building/building-ambience
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import wave

import numpy as np

RATE = 48000
PEAK_LIMIT_DB = -3.0
AAC_KBPS = 112
OPUS_KBPS = 72


def ffmpeg_bin():
    found = shutil.which("ffmpeg")
    if found:
        return found
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def loudness(ff, args):
    out = subprocess.run([ff, "-hide_banner", "-nostats", *args, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    tail = out[out.rfind("Summary:"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", tail).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail).group(1))


def decode(ff, src, gain_db):
    limit = 10 ** (PEAK_LIMIT_DB / 20)
    chain = f"volume={gain_db:.2f}dB,alimiter=limit={limit:.4f}:attack=5:release=80:level=disabled"
    raw = subprocess.run([ff, "-hide_banner", "-v", "error", "-i", src, "-af", chain,
                          "-ac", "2", "-ar", str(RATE), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype="<f4").reshape(-1, 2).astype(np.float64)


def make_loop(x, xfade_s):
    n = int(RATE * xfade_s)
    # AAC is coded in 1024-sample frames and decoders return whole frames: keep the loop an exact
    # multiple of 1024 so the decoded buffer has no padded silence at its end (a gap at the loop point)
    x = x[:len(x) - ((len(x) - n) % 1024)]
    t = np.linspace(0, np.pi / 2, n)[:, None]
    head = x[:n] * np.sin(t) + x[-n:] * np.cos(t)   # the tail fades out under the head fading in
    return np.vstack([head, x[n:-n]])


def write_wav(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).round().astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(pcm.tobytes())


def main():
    args = sys.argv[1:]
    target = float(args[args.index("--lufs") + 1]) if "--lufs" in args else -26.0
    xfade = float(args[args.index("--xfade") + 1]) if "--xfade" in args else 3.0
    src, base = args[0], args[1]
    ff = ffmpeg_bin()
    os.makedirs(os.path.dirname(base), exist_ok=True)

    src_lufs, src_peak = loudness(ff, ["-i", src])
    gain = target - src_lufs
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "loop.wav")
        for _ in range(4):   # the limiter takes a little loudness back; nudge the gain to land on target
            loop = make_loop(decode(ff, src, gain), xfade)
            write_wav(wav, loop)
            got, peak = loudness(ff, ["-i", wav])
            if abs(got - target) < 0.2:
                break
            gain += target - got
        common = ["-map_metadata", "-1", "-vn"]
        subprocess.run([ff, "-hide_banner", "-v", "error", "-y", "-i", wav, *common, "-c:a", "aac_at",
                        "-b:a", f"{AAC_KBPS}k", "-movflags", "+faststart", base + ".m4a"], check=True)
        subprocess.run([ff, "-hide_banner", "-v", "error", "-y", "-i", wav, *common, "-c:a", "libopus",
                        "-b:a", f"{OPUS_KBPS}k", base + ".ogg"], check=True)

    print(f"source  {src_lufs:.1f} LUFS, peak {src_peak:.1f} dBFS; gain {gain:+.1f} dB, limiter at {PEAK_LIMIT_DB} dBFS")
    print(f"loop    {len(loop) / RATE:.2f} s ({len(loop)} samples), {got:.1f} LUFS, peak {peak:.1f} dBFS")
    for ext in (".m4a", ".ogg"):
        l, p = loudness(ff, ["-i", base + ext])
        print(f"{os.path.basename(base + ext):28s} {os.path.getsize(base + ext) / 1024:7.1f} KB  {l:.1f} LUFS, peak {p:.1f} dBFS")


if __name__ == "__main__":
    main()
