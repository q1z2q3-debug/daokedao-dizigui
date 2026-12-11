# -*- coding: utf-8 -*-
"""弟子规 · 跟读音轨：若干 TTS 段 + 每段后留白，拼成一条可跟读的音轨。

用法：python3 scripts/audio_follow.py 001 总叙 2.2 seg1.wav seg2.wav ...
产物：音频/第001课-总叙-跟读.mp3（同时写一条 -朗诵.mp3 供课页播放器取用）

要点：
- alimiter 必带 level=false，否则削波（听着像乱码）；
- 跟读留白 2.0–2.4 秒，短了孩子跟不上，长了孩子走神；
- 只做 atempo=0.98 的微调，不大幅拉长；
- 前后各留 0.5 / 1.6 秒，成片峰值 ≤ −1.4 dBFS。
"""
import os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(*a):
    subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def sil(path, sec):
    run("ffmpeg", "-v", "error", "-y", "-f", "lavfi",
        "-i", "anullsrc=r=44100:cl=mono", "-t", str(sec), path)


def main():
    if len(sys.argv) < 5:
        print("usage: audio_follow.py NNN 标题 留白秒 wav...")
        return 1
    no, title, pause = sys.argv[1], sys.argv[2], sys.argv[3]
    segs = sys.argv[4:]
    tmp = tempfile.mkdtemp()
    head, tail, p = (os.path.join(tmp, "h.wav"), os.path.join(tmp, "t.wav"),
                     os.path.join(tmp, "p.wav"))
    sil(head, 0.5); sil(tail, 1.6); sil(p, float(pause))

    norm_segs = []
    for i, s in enumerate(segs):
        ns = os.path.join(tmp, "n%d.wav" % i)
        run("ffmpeg", "-v", "error", "-y", "-i", s,
            "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", ns)
        norm_segs.append(ns)

    parts = [head]
    for i, s in enumerate(norm_segs):
        parts.append(s)
        parts.append(p if i != len(norm_segs) - 1 else tail)
    listfile = os.path.join(tmp, "list.txt")
    with open(listfile, "w") as f:
        f.write("\n".join(f"file '{p}'" for p in parts))
    joined = os.path.join(tmp, "joined.wav")
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0",
        "-i", listfile, "-ar", "44100", "-ac", "1", joined)

    os.makedirs(os.path.join(ROOT, "音频"), exist_ok=True)
    out = os.path.join(ROOT, "音频", f"第{int(no):03d}课-{title}-朗诵.mp3")
    run("ffmpeg", "-v", "error", "-y", "-i", joined,
        "-af", "highpass=70,atempo=0.98,volume=4dB,alimiter=limit=0.85:level=false",
        "-ar", "44100", "-ac", "1", "-b:a", "96k", out)
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", out], capture_output=True, text=True)
    peak = subprocess.run(["ffmpeg", "-i", out, "-af", "volumedetect", "-f", "null", "-"],
                          capture_output=True, text=True).stderr
    for line in peak.splitlines():
        if "max_volume" in line:
            print(line.strip())
    print("ok", os.path.basename(out), round(float(dur.stdout.strip()), 2), "s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
