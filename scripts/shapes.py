# -*- coding: utf-8 -*-
"""画具：树、屋、桥、人。

这一套不是为了画得像，是为了让同一棵树在四十课里长得一样。
每个函数只给位置与尺度，形制固定；颜色一律带透明度，好压在底色上。
"""
import math
import random


def _tone(c, a):
    return (c[0], c[1], c[2], a)


# ── 树 ────────────────────────────────────────────────────────────────

def pine(d, x, y, h, tone=(74, 84, 62), seed=0):
    """松：一段干，四层塔，每层一块扇形面，下缘排针。"""
    r = random.Random(seed)
    d.line([(x, y), (x + r.randint(-3, 3), y - h * 0.50)], fill=_tone((84, 74, 58), 255),
           width=max(4, int(h * 0.05)))
    for lv in range(5):
        yy = y - h * (0.36 + lv * 0.135)
        span = h * (0.34 - lv * 0.055) * (1 + r.uniform(-0.06, 0.06))
        apex = (x + r.randint(-2, 2), yy - span * 0.30)
        left = (x - span, yy + span * 0.16)
        right = (x + span, yy + span * 0.16)
        # 扇形面：下缘略成波浪
        under = []
        n = 7
        for k in range(n + 1):
            t = k / n
            px = left[0] + t * (right[0] - left[0])
            py = left[1] + (right[1] - left[1]) * t + math.sin(t * math.pi) * span * 0.10
            under.append((px, py))
        d.polygon([apex] + under, fill=_tone(tone, 225))
        # 层内再压两小丛，破掉整齐边
        for c in range(2):
            ccx = x + (c - 0.5) * span * 0.9 + r.randint(-6, 6)
            ccy = yy - span * 0.06
            cr = span * 0.34
            d.ellipse([ccx - cr, ccy - cr * 0.40, ccx + cr, ccy + cr * 0.42], fill=_tone(tone, 150))
        # 针：沿下缘向外斜出
        for k in range(24):
            t = (k + 0.5) / 24
            px = left[0] + t * (right[0] - left[0])
            py = left[1] + (right[1] - left[1]) * t + math.sin(t * math.pi) * span * 0.10
            ang = math.radians(88 + (t - 0.5) * 40)
            ln = span * (0.20 + r.uniform(0, 0.06))
            d.line([(px, py), (px + math.cos(ang) * ln * 0.2, py + math.sin(ang) * ln)],
                   fill=_tone(tone, 235), width=max(2, int(h * 0.007)))
        # 层间阴影
        d.line([(under[0][0], under[0][1]), (under[-1][0], under[-1][1])],
               fill=_tone((52, 62, 44), 140), width=max(2, int(h * 0.01)))


def bamboo(d, x, y, h, n=3, tone=(96, 116, 76), seed=0):
    """竹：有节的竿，节上出枝，枝端出剑叶。"""
    r = random.Random(seed)
    for i in range(n):
        cx = x + (i - (n - 1) / 2) * h * 0.10 + r.randint(-6, 6)
        cy = y - abs(i - (n - 1) / 2) * h * 0.06
        top = cy - h * (0.92 + r.uniform(-0.06, 0.06))
        seg = 7
        for s in range(seg):
            y0 = cy - (cy - top) * s / seg
            y1 = cy - (cy - top) * (s + 1) / seg
            d.line([(cx, y0), (cx + 2, y1)], fill=_tone(tone, 235), width=max(3, int(h * 0.012)))
            d.line([(cx - 5, y1), (cx + 6, y1)], fill=_tone(tone, 240), width=max(2, int(h * 0.007)))
        for s in range(3):
            sy = cy - (cy - top) * (0.45 + s * 0.18)
            side = -1 if (s + i) % 2 else 1
            bx = cx + side * h * 0.09
            d.line([(cx, sy), (bx, sy - h * 0.04)], fill=_tone(tone, 225), width=max(2, int(h * 0.006)))
            for k in range(3):
                lx = bx + side * (k * h * 0.030)
                ly = sy - h * 0.04 + k * h * 0.012
                ex = lx + side * h * 0.045
                ey = ly - h * 0.034 + k * h * 0.005
                d.polygon([(lx, ly - h * 0.006), (lx, ly + h * 0.006), (ex, ey)],
                          fill=_tone(tone, 215))


def willow(d, x, y, h, tone=(112, 124, 80), leaf=(140, 152, 96), seed=0):
    """柳：干斜上，主枝横出，柳条近乎垂下，条上排细叶。"""
    r = random.Random(seed)
    top = (x + r.randint(-8, 8), y - h * 0.62)
    d.line([(x, y), top], fill=_tone((92, 78, 60), 255), width=max(7, int(h * 0.052)))
    for k in range(5):
        a = math.radians(-150 + k * 33 + r.uniform(-6, 6))
        bx = top[0] + math.cos(a) * h * 0.22
        by = top[1] + math.sin(a) * h * 0.13
        d.line([top, (bx, by)], fill=_tone((96, 82, 62), 235), width=max(3, int(h * 0.018)))
        for j in range(3):
            sx = bx + (j - 1) * h * 0.055
            sy = by + j * h * 0.02
            length = h * (0.46 + r.uniform(-0.06, 0.08))
            tip = (sx + r.randint(-6, 6), sy + length)
            d.line([(sx, sy), ((sx + tip[0]) / 2 + 4, (sy + tip[1]) / 2), tip],
                   fill=_tone(tone, 200), width=2, joint="curve")
            for t in range(7):
                q = (t + 1) / 8
                px = sx + (tip[0] - sx) * q
                py = sy + (tip[1] - sy) * q
                for sgn in (-1, 1):
                    d.line([(px, py), (px + sgn * 5, py + 8)], fill=_tone(leaf, 210), width=2)


def bananaleaf(d, x, y, size, tone=(112, 140, 84), angle=250, seed=0):
    """芭蕉：一片长叶，主脉一条，两侧叶脉七道，边上有裂。"""
    a = math.radians(angle)
    L = size
    wid = size * 0.19
    ux, uy = math.cos(a), math.sin(a)
    vx, vy = -math.sin(a), math.cos(a)
    left, right = [], []
    n = 8
    for k in range(n + 1):
        t = k / n
        w = wid * math.sin(t * math.pi) ** 0.75
        left.append((x + ux * L * t + vx * w, y + uy * L * t + vy * w))
        right.append((x + ux * L * t - vx * w, y + uy * L * t - vy * w))
    d.polygon(left + right[::-1], fill=_tone(tone, 235))
    d.line([(x, y), (x + ux * L, y + uy * L)], fill=_tone((70, 88, 58), 220),
           width=max(2, int(size * 0.016)))
    for k in range(1, 7):
        t = k / 7
        w = wid * math.sin(t * math.pi) ** 0.75
        px, py = x + ux * L * t, y + uy * L * t
        for sgn in (-1, 1):
            d.line([(px, py), (px + sgn * vx * w, py + sgn * vy * w)],
                   fill=_tone((70, 88, 58), 120), width=2)


def plum(d, x, y, h, tone=(84, 74, 60), flower=(246, 242, 228), seed=0):
    """梅：折枝三弯，旁出两叉，枝上点白花。"""
    r = random.Random(seed)
    pts = [(x, y)]
    ang = -92
    for s in range(5):
        ang += r.choice([-14, 10, -8])
        pts.append((pts[-1][0] + math.cos(math.radians(ang)) * h * 0.20,
                    pts[-1][1] + math.sin(math.radians(ang)) * h * 0.20))
    for s in range(len(pts) - 1):
        d.line([pts[s], pts[s + 1]], fill=_tone(tone, 250), width=max(3, int(h * 0.034)) - s * 2)
    blooms = []
    for s in range(2, len(pts) - 1):
        base = pts[s]
        for sgn in (-1, 1):
            if r.random() < 0.35:
                continue
            bx = base[0] + sgn * h * (0.13 + r.uniform(0, 0.05))
            by = base[1] - h * (0.03 + r.uniform(0, 0.08))
            d.line([base, (bx, by)], fill=_tone(tone, 235), width=max(2, int(h * 0.016)))
            blooms.append((bx, by))
            blooms.append(((bx + base[0]) / 2, (by + base[1]) / 2))
    blooms.append(pts[-1])
    for (bx, by) in blooms:
        for k in range(5):
            pa = math.radians(k * 72 + seedy(bx, by))
            px = bx + math.cos(pa) * h * 0.026
            py = by + math.sin(pa) * h * 0.026
            d.ellipse([px - h * 0.017, py - h * 0.017, px + h * 0.017, py + h * 0.017],
                      fill=_tone(flower, 240))


def seedy(x, y):
    return int(abs(x + y) * 7) % 360


# ── 屋 ────────────────────────────────────────────────────────────────

def roof(d, cx, y, w, hgt, tone=(92, 82, 68), ink=(70, 62, 52), hip=True, style="xieshan"):
    """屋顶：梯形坡面 + 两端起翘 + 正脊 + 瓦垄。y 为檐口高度。"""
    half = w / 2
    ridge_half = half * 0.60
    body = [(cx - ridge_half, y - hgt), (cx + ridge_half, y - hgt),
            (cx + half, y - hgt * 0.04), (cx - half, y - hgt * 0.04)]
    d.polygon(body, fill=_tone(tone, 250))
    # 两端起翘
    for sgn in (-1, 1):
        d.polygon([(cx + sgn * half, y - hgt * 0.04),
                   (cx + sgn * half * 1.10, y - hgt * 0.22),
                   (cx + sgn * half * 0.94, y - hgt * 0.02)], fill=_tone(tone, 250))
    # 檐口一条厚边
    d.line([(cx - half * 1.08, y - hgt * 0.16), (cx, y - hgt * 0.02),
            (cx + half * 1.08, y - hgt * 0.16)], fill=_tone(ink, 240),
           width=max(3, int(hgt * 0.10)), joint="curve")
    # 正脊
    d.rectangle([cx - ridge_half - w * 0.03, y - hgt - hgt * 0.10,
                 cx + ridge_half + w * 0.03, y - hgt], fill=_tone(ink, 255))
    for sgn in (-1, 1):
        d.ellipse([cx + sgn * (ridge_half + w * 0.03) - w * 0.02,
                   y - hgt - hgt * 0.14,
                   cx + sgn * (ridge_half + w * 0.03) + w * 0.02,
                   y - hgt + hgt * 0.02], fill=_tone(ink, 255))
    # 瓦垄
    n = max(6, int(w / 26))
    for k in range(n):
        t = (k + 0.5) / n
        d.line([(cx + (t - 0.5) * ridge_half * 2, y - hgt),
                (cx + (t - 0.5) * half * 2, y - hgt * 0.05)],
               fill=_tone(ink, 130), width=2)


def house(d, cx, base, w, h, tone=(150, 138, 118), roof_tone=(96, 86, 72), seed=0, lit=False):
    """一座屋：台基、墙、门、窗、屋顶。"""
    r = random.Random(seed)
    ww = w * 0.78
    d.rectangle([cx - ww / 2, base - h, cx + ww / 2, base], fill=_tone(tone, 250))
    d.rectangle([cx - ww / 2, base - h * 0.06, cx + ww / 2, base], fill=_tone((110, 100, 86), 255))
    # 门
    d.rectangle([cx - w * 0.09, base - h * 0.42, cx + w * 0.09, base - h * 0.04],
                fill=_tone((72, 62, 52), 255))
    # 窗
    win = (238, 224, 194, 240) if lit else (206, 192, 164, 235)
    for sgn in (-1, 1):
        d.rectangle([cx + sgn * w * 0.24 - w * 0.07, base - h * 0.62,
                     cx + sgn * w * 0.24 + w * 0.07, base - h * 0.34], fill=win)
        d.line([(cx + sgn * w * 0.24, base - h * 0.62), (cx + sgn * w * 0.24, base - h * 0.34)],
               fill=_tone((120, 106, 88), 200), width=2)
    roof(d, cx, base - h, w, h * 0.42, tone=roof_tone)


def tower(d, cx, base, w, h, floors=2, tone=(150, 138, 118), roof_tone=(96, 86, 72), lit=False):
    """楼：二三层叠起，每层一檐。"""
    for f in range(floors):
        fh = h / floors
        fy = base - f * fh
        fw = w * (1 - f * 0.16)
        d.rectangle([cx - fw / 2, fy - fh * 0.74, cx + fw / 2, fy], fill=_tone(tone, 250))
        win = (238, 224, 194, 240) if lit else (208, 194, 166, 235)
        for sgn in (-1, 1):
            d.rectangle([cx + sgn * fw * 0.20 - fw * 0.10, fy - fh * 0.60,
                         cx + sgn * fw * 0.20 + fw * 0.10, fy - fh * 0.24], fill=win)
        roof(d, cx, fy - fh * 0.74, fw * 1.12, fh * 0.30, tone=roof_tone)


def pavilion(d, cx, base, w, h, tone=(126, 118, 104), roof_tone=(92, 86, 76)):
    """亭：四柱、栏杆、尖顶。"""
    d.rectangle([cx - w * 0.38, base - h, cx + w * 0.38, base - h * 0.86], fill=_tone(tone, 255))
    for k in range(4):
        px = cx - w * 0.34 + k * w * 0.225
        d.line([(px, base), (px, base - h * 0.9)], fill=_tone(tone, 255), width=max(3, int(w * 0.035)))
    for k in range(3):
        d.line([(cx - w * 0.34 + k * w * 0.30, base - h * 0.28),
                (cx - w * 0.34 + (k + 1) * w * 0.30, base - h * 0.28)],
               fill=_tone(tone, 240), width=max(2, int(w * 0.022)))
    roof(d, cx, base - h * 0.9, w, h * 0.34, tone=roof_tone)


def citywall(d, x0, x1, base, h, tone=(156, 148, 130), ink=(116, 108, 92), gate=None):
    """城墙：垛口、砖缝、门洞。"""
    d.rectangle([x0, base - h, x1, base], fill=_tone(tone, 255))
    n = max(4, int((x1 - x0) / (h * 0.42)))
    for k in range(n):
        px = x0 + (k + 0.5) * (x1 - x0) / n
        d.rectangle([px - h * 0.12, base - h, px + h * 0.12, base - h * 0.76], fill=_tone(ink, 255))
    rows = 4
    for r in range(rows):
        yy = base - h * (0.10 + r * 0.16)
        d.line([(x0, yy), (x1, yy)], fill=_tone(ink, 120), width=2)
        off = 0 if r % 2 else h * 0.16
        xx = x0 + off
        while xx < x1:
            d.line([(xx, yy), (xx, yy - h * 0.16)], fill=_tone(ink, 90), width=2)
            xx += h * 0.32
    if gate:
        gw = h * 0.9
        d.arc([gate - gw / 2, base - h * 0.92, gate + gw / 2, base + h * 0.1], 180, 360,
              fill=_tone(ink, 255), width=int(h * 0.16))


def bridge(d, cx, y, span, rise, tone=(150, 142, 120), ink=(112, 104, 86), rail=True):
    """拱桥：石拱、桥面、栏柱。"""
    d.arc([cx - span / 2, y - rise, cx + span / 2, y + rise], 180, 360, fill=_tone(tone, 255),
          width=int(span * 0.06))
    d.line([(cx - span / 2, y), (cx + span / 2, y)], fill=_tone(tone, 255), width=int(span * 0.045))
    # 石缝
    for k in range(1, 8):
        t = k / 8
        px = cx - span / 2 + t * span
        py = y - rise * 0.9 * math.sin(t * math.pi)
        d.line([(px, py), (px, py + rise * 0.14)], fill=_tone(ink, 130), width=2)
    if rail:
        for k in range(7):
            t = k / 6
            px = cx - span / 2 * 0.86 + t * span * 0.86
            py = y - rise * 0.82 * math.sin(t * math.pi)
            d.line([(px, py), (px, py - rise * 0.22)], fill=_tone(ink, 235), width=max(2, int(span * 0.008)))
        for k in range(6):
            t0, t1 = k / 6, (k + 1) / 6
            p0 = (cx - span / 2 * 0.86 + t0 * span * 0.86, y - rise * 0.82 * math.sin(t0 * math.pi))
            p1 = (cx - span / 2 * 0.86 + t1 * span * 0.86, y - rise * 0.82 * math.sin(t1 * math.pi))
            d.line([(p0[0], p0[1] - rise * 0.22), (p1[0], p1[1] - rise * 0.22)],
                   fill=_tone(ink, 200), width=2)


# ── 人 ────────────────────────────────────────────────────────────────

def _dark(tone, k=0.72):
    return tuple(int(c * k) for c in tone[:3]) + (255,)


def leaf_shape(d, cx, cy, size, tone, angle=0, alpha=255):
    """五裂掌状叶（梧桐），按 angle 旋转成轮廓多边形。"""
    import math
    pts = []
    for i in range(26):
        t = i / 25 * math.tau - math.pi / 2
        # 五裂：以极角做 5 峰调制
        lobes = 5
        r = size * (0.24 + 0.80 * (abs(math.cos(lobes / 2 * t)) ** 0.35))
        pts.append((cx + int(r * math.cos(t + math.radians(angle))),
                    cy + int(r * math.sin(t + math.radians(angle)))))
    d.polygon(pts, fill=tone[:3] + (alpha,))
    # 主脉
    d.line([(cx, cy), (cx + int(size * 1.0 * math.cos(math.radians(angle))),
                       cy + int(size * 1.0 * math.sin(math.radians(angle))))],
           fill=_dark(tone, 0.8), width=max(1, int(size * 0.07)))


def figure(d, x, y, h, tone=(48, 44, 40), back=True, staff=False, hat=False):
    """背影小人：发髻、斜肩、宽袖、腰带、裙摆开衩、两腿着鞋。"""
    ink = tone[:3] + (255,)
    dark = _dark(tone, 0.78)
    # 头（略椭）与发髻
    hr = h * 0.051
    d.ellipse([x - hr, y - h, x + hr, y - h + hr * 2.1], fill=ink)
    d.ellipse([x - hr * 0.42, y - h - hr * 0.55, x + hr * 0.42, y - h + hr * 0.5], fill=ink)
    # 颈
    d.rectangle([x - h * 0.014, y - h + hr * 1.9, x + h * 0.014, y - h * 0.838], fill=ink)
    # 斜肩 + 上身
    sy = y - h * 0.825
    d.polygon([(x - h * 0.052, sy - h * 0.008), (x - h * 0.100, sy + h * 0.020),
               (x - h * 0.092, sy + h * 0.062), (x + h * 0.092, sy + h * 0.062),
               (x + h * 0.100, sy + h * 0.020), (x + h * 0.052, sy - h * 0.008)],
              fill=ink)
    d.polygon([(x - h * 0.092, sy + h * 0.058), (x + h * 0.092, sy + h * 0.058),
               (x + h * 0.074, sy + h * 0.185), (x - h * 0.074, sy + h * 0.185)],
              fill=ink)
    # 两袖：自肩垂至腰下，袖口外张
    for sgn in (-1, 1):
        d.polygon([(x + sgn * h * 0.092, sy + h * 0.020),
                   (x + sgn * h * 0.128, sy + h * 0.155),
                   (x + sgn * h * 0.140, sy + h * 0.255),
                   (x + sgn * h * 0.086, sy + h * 0.245),
                   (x + sgn * h * 0.074, sy + h * 0.130)],
                  fill=ink)
        # 袖口一道内缘，让袖形立起来
        d.line([(x + sgn * h * 0.138, sy + h * 0.250), (x + sgn * h * 0.088, sy + h * 0.242)],
               fill=dark, width=max(1, int(h * 0.006)))
    # 腰带
    d.polygon([(x - h * 0.076, sy + h * 0.180), (x + h * 0.076, sy + h * 0.180),
               (x + h * 0.076, sy + h * 0.206), (x - h * 0.076, sy + h * 0.206)],
              fill=dark)
    # 裙摆：A 形外撇，中开衩
    sk = sy + h * 0.206
    d.polygon([(x - h * 0.076, sk), (x - h * 0.006, sk),
               (x - h * 0.010, y - h * 0.215), (x - h * 0.126, y - h * 0.195)], fill=ink)
    d.polygon([(x + h * 0.006, sk), (x + h * 0.076, sk),
               (x + h * 0.126, y - h * 0.195), (x + h * 0.010, y - h * 0.215)], fill=ink)
    # 裙上两道折
    for sgn in (-1, 1):
        d.line([(x + sgn * h * 0.030, sk + h * 0.010), (x + sgn * h * 0.052, y - h * 0.210)],
               fill=dark, width=max(1, int(h * 0.005)))
    # 腿与鞋
    for sgn in (-1, 1):
        d.polygon([(x + sgn * h * 0.026, y - h * 0.150), (x + sgn * h * 0.058, y - h * 0.150),
                   (x + sgn * h * 0.050, y - h * 0.030), (x + sgn * h * 0.026, y - h * 0.030)],
                  fill=ink)
        d.polygon([(x + sgn * h * 0.020, y - h * 0.034), (x + sgn * h * 0.056, y - h * 0.034),
                   (x + sgn * h * 0.062, y - h * 0.008), (x + sgn * h * 0.018, y - h * 0.008)],
                  fill=dark)
    if staff:
        d.line([(x + h * 0.135, y - h * 1.00), (x + h * 0.155, y - h * 0.02)],
               fill=_tone((120, 100, 76), 255), width=max(3, int(h * 0.013)))

