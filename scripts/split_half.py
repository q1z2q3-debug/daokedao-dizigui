# -*- coding: utf-8 -*-
"""把一段两联的朗读切成两联：找中点附近最长的一段静音，在那里下刀。

用法：python3 scripts/split_half.py in.wav out1.wav out2.wav
"""
import re, subprocess, sys


def probes(path):
    p = subprocess.run(["ffmpeg", "-i", path, "-af", "silencedetect=noise=-33dB:d=0.22",
                        "-f", "null", "-"], capture_output=True, text=True)
    log = p.stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([-0-9.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([-0-9.]+)", log)]
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True)
    total = float(dur.stdout.strip())
    spans = []
    for s, e in zip(starts, ends):
        spans.append((s, e))
    if starts and len(starts) > len(ends):
        spans.append((starts[-1], total))
    return spans, total


def main():
    src, o1, o2 = sys.argv[1], sys.argv[2], sys.argv[3]
    spans, total = probes(src)
    mid = total / 2
    if not spans:
        cut = mid
    else:
        best = min(spans, key=lambda se: abs((se[0] + se[1]) / 2 - mid) - (se[1] - se[0]))
        cut = (best[0] + best[1]) / 2
    for out, a, b in ((o1, 0, cut), (o2, cut, total)):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ss", str(a), "-to", str(b),
                        "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", out], check=True)
    print("cut at", round(cut, 2), "of", round(total, 2))


if __name__ == "__main__":
    main()
