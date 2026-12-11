#!/usr/bin/env python3
"""把一段真人补录的整句音，按本卷口径处理并替换课页音轨。

用法：python3 scripts/audio_replace.py 029 新录音.wav
     python3 scripts/audio_replace.py 042 新录音.wav --title "余力学文·一"

处理：单声道 44.1k、highpass 70、volume 归一（均值对齐 −19.6 dBFS）、
alimiter limit=0.85 level=false、输出 96k mp3 覆盖 `音频/第NNN课-*-朗诵.mp3`。
替换后务必重建站点（build_songci.py → embed_fonts.py）并提交推送。
"""
import argparse
import glob
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO = os.path.join(ROOT, "音频")


def volumedetect_mean(path):
    p = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", path, "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True, text=True)
    for line in p.stderr.splitlines():
        if "mean_volume" in line:
            return float(line.split("mean_volume:")[1].split("dB")[0])
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lesson", help="课号，如 029")
    ap.add_argument("wav", help="真人录音 wav")
    ap.add_argument("--title", help="不填则沿用 音频/ 下已有的课名")
    a = ap.parse_args()
    no = int(a.lesson)
    if not a.title:
        cur = glob.glob(os.path.join(AUDIO, f"第{no:03d}课-*-朗诵.mp3"))
        if not cur:
            sys.exit(f"音频/ 下找不到第{no:03d}课的旧音轨，请用 --title 指定课名")
        a.title = os.path.basename(cur[0])[len(f"第{no:03d}课-"):-len("-朗诵.mp3")]

    mean = volumedetect_mean(a.wav)
    gain = 0.0 if mean is None else round(-19.6 - mean, 1)
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.wav,
                    "-af", f"highpass=70,volume={gain}dB,alimiter=limit=0.85:level=false",
                    "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", tmp], check=True)
    pk = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "volumedetect",
                         "-f", "null", "-"], capture_output=True, text=True).stderr
    peak = [l for l in pk.splitlines() if "max_volume" in l]
    out = os.path.join(AUDIO, f"第{no:03d}课-{a.title}-朗诵.mp3")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp,
                    "-ar", "44100", "-ac", "1", "-b:a", "96k", out], check=True)
    os.unlink(tmp)
    print(f"ok {out}")
    print(f"增益 {gain}dB；{peak[0].strip() if peak else ''}")
    print("下一步：build_songci.py → embed_fonts.py → commit → push")
    return 0


if __name__ == "__main__":
    sys.exit(main())
