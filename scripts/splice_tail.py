#!/usr/bin/env python3
"""把一个外来的尾字音，换到目标音轨末字的位置上。

用于 TTS 把句尾单字读错（如「却」读成 qù）时：另录一段含该字正确读音的短句
（如「退却」），切出该字，替换目标音轨末字，交叉淡化 30ms，电平按 RMS 对齐。

用法：python3 scripts/splice_tail.py 目标.mp3 参考.wav 输出.wav \
         --target-start 19.40 --ref-start 0.58 --ref-end 0.95
目标末字起点 target-start（秒）；参考字区间 ref-start/ref-end。
"""
import argparse
import subprocess
import sys

import librosa
import numpy as np
import soundfile as sf

SR = 16000


def load(path):
    y, sr = librosa.load(path, sr=SR, mono=True)
    return y


def rms(x):
    return float(np.sqrt(np.mean(x ** 2)) + 1e-9)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("reference")
    ap.add_argument("out")
    ap.add_argument("--target-start", type=float, required=True)
    ap.add_argument("--ref-start", type=float, required=True)
    ap.add_argument("--ref-end", type=float, required=True)
    ap.add_argument("--xfade", type=float, default=0.03)
    a = ap.parse_args()

    y = load(a.target)
    r = load(a.reference)

    t0 = int(a.target_start * SR)
    ref = r[int(a.ref_start * SR):int(a.ref_end * SR)]
    head = y[:t0]
    tail_start = t0 + len(ref)
    tail = y[tail_start:]

    xf = int(a.xfade * SR)
    # 电平对齐
    ref = ref * (rms(head[-int(0.3 * SR):]) / rms(ref))
    ref = ref * 0.95  # 末字略收，避免突兀

    # 交叉淡化：head 尾与新字头、新字尾与 tail 头
    win = np.hanning(2 * xf)
    head_out = head.copy()
    head_out[-xf:] *= win[:xf]
    new = ref.copy()
    new[:xf] *= win[xf:]
    joined = np.concatenate([head_out, new])

    tail_out = tail.copy()
    if len(tail) > xf:
        tail_out[:xf] *= win[:xf]
        joined[-xf:] *= win[xf:]
    joined = np.concatenate([joined, tail_out])

    # 归一化到与原先相近的峰值
    orig_peak = float(np.abs(y).max())
    cur = float(np.abs(joined).max())
    if cur > 0:
        joined = joined * min(1.0, orig_peak / cur)

    sf.write(a.out, joined, SR, subtype="PCM_16")
    print(f"ok {a.out} {len(joined)/SR:.2f}s 新字 {len(ref)/SR:.2f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
