# -*- coding: utf-8 -*-
"""把若干段 TTS 出的 wav 拼成一条朗诵音轨，电平统一后存 mp3。

用法：python3 scripts/audio_ingest.py 001 天净沙·秋思 seg1.wav [seg2.wav ...]
产物：音频/第001课-天净沙·秋思-朗诵.mp3
要点（承宋词卷踩坑）：
- alimiter 必带 level=false，否则削波；
- 段间 0.9 秒静音；
- atempo 0.92 只说慢一点，不做大幅拉长（大幅拉长会出「慢放」声染）。
"""
import os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(*a):
    subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    if len(sys.argv) < 4:
        print("usage: audio_ingest.py NNN 标题 wav...")
        return 1
    no, title = sys.argv[1], sys.argv[2]
    segs = sys.argv[3:]
    tmp = tempfile.mkdtemp()
    sil = os.path.join(tmp, "sil.wav")
    run("ffmpeg", "-v", "error", "-y", "-f", "lavfi",
        "-i", "anullsrc=r=44100:cl=mono", "-t", "0.9", sil)
    parts, lst = [], []
    for i, s in enumerate(segs):
        parts.append(s)
        lst.append(s)
        if i != len(segs) - 1:
            parts.append(sil)
            lst.append(sil)
    listfile = os.path.join(tmp, "list.txt")
    with open(listfile, "w") as f:
        f.write("\n".join(f"file '{p}'" for p in parts))
    joined = os.path.join(tmp, "joined.wav")
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0",
        "-i", listfile, "-ar", "44100", "-ac", "1", joined)
    out = os.path.join(ROOT, "音频", f"第{int(no):03d}课-{title}-朗诵.mp3")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    run("ffmpeg", "-v", "error", "-y", "-i", joined,
        "-af", "highpass=60,atempo=0.92,alimiter=limit=0.85:level=false",
        "-ar", "44100", "-ac", "1", "-b:a", "96k", out)
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", out], capture_output=True, text=True)
    print("ok", os.path.basename(out), round(float(d.stdout.strip()), 2), "s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
