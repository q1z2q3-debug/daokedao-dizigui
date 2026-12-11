# -*- coding: utf-8 -*-
"""元曲主图 · 仿儿童简约绘画（001 天净沙·秋思）

三步出图：素描（铅笔线稿）→ 上色（蜡笔平涂）→ 成片（暖光、影、题款）。
画法要点：线要"手不稳"，一抖三折；色要"涂出线外"，块面留白；
形要简到孩子能画，意要留到大人看得出神。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import scenepaint as sp

W, H = 1328, 1776
R = random.Random(20261209)

PAPER = (250, 243, 226)
SKY = (172, 205, 208)
SKY_W = (246, 198, 148)
HILL_B = (170, 166, 134)
HILL_F = (141, 130, 100)
ROAD = (232, 198, 142)
INK = (72, 60, 48)
PENCIL = (102, 110, 124)
SUN = (230, 138, 80)
STREAM = (168, 198, 202)
STREAM_D = (138, 172, 178)
HOUSE = (236, 219, 192)
ROOF = (168, 100, 76)
TREE = (104, 80, 56)
LEAF = (172, 122, 68)
CROW = (50, 45, 40)
RED = (196, 88, 74)
CLOAK = (118, 132, 148)


def paper():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(2200):
        x, y = R.uniform(0, W), R.uniform(0, H)
        d.line([(x, y), (x + R.uniform(-9, 9), y + R.uniform(-3, 3))],
               fill=(126, 108, 84, R.randint(5, 18)), width=1)
    return im


def _walk(pts, step=4.0):
    out = []
    for i in range(len(pts) - 1):
        x0, y0 = pts[i]; x1, y1 = pts[i + 1]
        L = math.hypot(x1 - x0, y1 - y0) or 1
        n = max(1, int(L / step))
        for k in range(n):
            t = k / n
            out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
    out.append(pts[-1])
    return out


def line(im, pts, w=3.0, tone=INK, alpha=230, jit=1.6, passes=2, taper=True):
    d = ImageDraw.Draw(im, "RGBA")
    base = _walk(pts, 3.5)
    for p in range(passes):
        n = len(base)
        for i, (x, y) in enumerate(base):
            t = i / max(1, n - 1)
            k = (0.6 + 0.55 * math.sin(t * math.pi)) if taper else 1.0
            r = w * 0.5 * k * (0.78 + 0.35 * R.random())
            nx = x + R.uniform(-jit, jit) + (0.7 * (1 if p else -1))
            ny = y + R.uniform(-jit, jit)
            d.ellipse([nx - r, ny - r, nx + r, ny + r],
                      fill=tuple(tone) + (int(alpha * (0.6 + 0.4 * R.random())),))
    return im


def _jpoly(pts, amp=3.0, step=5.0):
    return [(x + R.uniform(-amp, amp), y + R.uniform(-amp, amp))
            for x, y in _walk(pts, step)]


def fill(im, pts, color, amp=3.0, feather=1.2, grain=0.10, grow=1, alpha=250):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(_jpoly(pts, amp), fill=255)
    if grow:
        mask = mask.filter(ImageFilter.MaxFilter(3))
    mask = mask.filter(ImageFilter.GaussianBlur(feather))
    noise = Image.effect_noise((W, H), 40)
    nmask = ImageChops.multiply(mask, noise.point(lambda v: 245 - int(v * grain)))
    flat = Image.new("RGB", (W, H), color)
    tex = Image.effect_noise((W, H), 18).point(lambda v: int(236 + v * 0.075))
    flat = ImageChops.multiply(flat, Image.merge("RGB", [tex, tex, tex]))
    flat = flat.convert("RGBA")
    flat.putalpha(ImageChops.multiply(nmask, Image.new("L", (W, H), alpha)))
    im.paste(flat, (0, 0), flat)
    return im


def dab(im, pts, color, r=6.0, n=30, alpha=235):
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(n):
        p = R.choice(pts)
        rr = r * (0.55 + 0.85 * R.random())
        d.ellipse([p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr],
                  fill=tuple(color) + (int(alpha * (0.6 + 0.4 * R.random())),))
    return im


def scribble(im, pts, color, n=6, alpha=90, jit=6):
    for _ in range(n):
        x, y = R.choice(pts)
        line(im, [(x, y), (x + R.uniform(18, 48), y + R.uniform(-12, 12))],
             w=5.0, tone=color, alpha=alpha, passes=1, jit=jit, taper=False)
    return im


def ring(im, cx, cy, r, w=3.0, tone=INK, alpha=210, jit=1.8, squash=1.0):
    pts = [(cx + r * math.cos(a) + R.uniform(-jit, jit),
            cy + r * math.sin(a) * squash + R.uniform(-jit, jit))
           for a in [i * 2 * math.pi / 56 for i in range(57)]]
    return line(im, pts, w=w, tone=tone, alpha=alpha, passes=1)


# ---------- 景物 ----------
def ground(im):
    fill(im, [(0, 1200), (400, 1218), (900, 1206), (1328, 1214),
              (1328, 1776), (0, 1776)], (234, 215, 172), amp=4, grain=0.14, alpha=245)
    line(im, [(0, 1200), (400, 1218), (900, 1206), (1328, 1214)],
         w=2.0, tone=(176, 152, 108), alpha=140)
    # 地纹：一道一道浅浅的横
    for _ in range(28):
        x = R.uniform(0, 1328); y = R.uniform(1400, 1760)
        line(im, [(x, y), (x + R.uniform(30, 80), y + R.uniform(-4, 4))],
             w=2.4, tone=(206, 184, 138), alpha=90, passes=1, jit=1.6)
    return im


def sky(im):
    top = [(0, 0), (1328, 0), (1328, 1012), (1120, 1026), (860, 992),
           (560, 1020), (260, 984), (0, 1008)]
    fill(im, top, SKY, amp=4, grain=0.14, alpha=238)
    warm = [(0, 700), (420, 676), (760, 700), (1100, 666), (1328, 694),
            (1328, 1016), (1080, 1030), (860, 994), (560, 1022), (0, 1010)]
    fill(im, warm, SKY_W, amp=6, grain=0.14, alpha=190)
    for cx, cy, rw in [(250, 300, 90), (420, 262, 56), (1160, 300, 66)]:
        ring(im, cx, cy, rw, w=6, tone=(250, 246, 232), alpha=210, jit=2.6, squash=0.42)
    line(im, [(0, 1008), (260, 984), (560, 1020), (860, 992), (1120, 1026),
              (1328, 1012)], w=2.2, tone=(150, 140, 116), alpha=140)
    return im


def hills(im):
    back = [(0, 1012), (200, 984), (420, 1008), (700, 970), (960, 1004),
            (1180, 976), (1328, 998), (1328, 1140), (0, 1140)]
    fill(im, back, HILL_B, amp=3.5, grain=0.16)
    line(im, back[:7], w=2.6, tone=(120, 112, 88))
    front = [(0, 1092), (260, 1068), (560, 1094), (880, 1060), (1150, 1098),
             (1328, 1072), (1328, 1222), (0, 1222)]
    fill(im, front, HILL_F, amp=3.5, grain=0.16)
    line(im, front[:6], w=2.8, tone=(96, 88, 68))
    for _ in range(26):
        x = R.uniform(20, 1300); y = R.uniform(1075, 1130)
        line(im, [(x, y), (x + R.uniform(14, 30), y + 3)], w=2.0,
             tone=(88, 80, 60), alpha=60, passes=1, jit=1.5)
    return im


def sun(im, final=False):
    cx, cy, r = 1000, 628, 124
    ring(im, cx, cy, r + 4, w=7, tone=(214, 108, 58), alpha=120)
    fill(im, [(cx + r * math.cos(a), cy + r * math.sin(a))
              for a in [i * 2 * math.pi / 46 for i in range(47)]], SUN, amp=4, grain=0.16)
    ring(im, cx, cy, r, w=3.4, tone=(196, 104, 56))
    scribble(im, [(cx + R.uniform(-70, 70), cy + R.uniform(-70, 70)) for _ in range(8)],
             (242, 170, 104), n=8, alpha=110)
    return im


def stream(im):
    body = [(860, 1312), (920, 1294), (1000, 1310), (1090, 1292), (1190, 1306),
            (1328, 1294), (1328, 1420), (1190, 1408), (1080, 1428), (960, 1410),
            (900, 1424), (860, 1410)]
    fill(im, body, STREAM, amp=3.2, grain=0.14)
    line(im, body[:6], w=2.8, tone=(96, 124, 130))
    fill(im, [(860, 1312), (920, 1294), (1000, 1310), (1090, 1292), (1190, 1306),
              (1328, 1294), (1328, 1322), (1190, 1334), (1080, 1322), (960, 1338),
              (900, 1324), (860, 1326)], (146, 172, 172), amp=2.4, grain=0.16, alpha=150)
    line(im, body[6:][::-1], w=2.8, tone=(96, 124, 130))
    fill(im, [(860, 1384), (960, 1396), (1080, 1398), (1200, 1402), (1328, 1396),
              (1328, 1420), (1190, 1408), (1080, 1428), (960, 1410), (900, 1424),
              (860, 1410)], STREAM_D, amp=3, grain=0.14, alpha=170)
    for x0, y0, L in [(920, 1350, 62), (1090, 1362, 48), (1210, 1342, 42),
                      (970, 1386, 38)]:
        line(im, [(x0, y0), (x0 + L * 0.5, y0 - 6), (x0 + L, y0)], w=2.2,
             tone=(244, 248, 240), alpha=190)
    return im


def bridge(im):
    x0, x1, base = 872, 1058, 1300
    arc = [(x0, base), (x0 + 26, base - 40), (x0 + 84, base - 56),
           (x1 - 26, base - 40), (x1, base)]
    under = [(x0, base + 18), (x0 + 30, base - 16), (x0 + 86, base - 32),
             (x1 - 30, base - 16), (x1, base + 18)]
    fill(im, arc + under[::-1], (216, 188, 148), amp=2.4, grain=0.16)
    line(im, arc, w=3.4)
    line(im, under, w=3.0, tone=(140, 112, 80))
    # 栏柱
    for t in (0.22, 0.5, 0.78):
        i2 = int(t * (len(arc) - 1)); px, py = arc[i2]
        line(im, [(px, py), (px, py - 30)], w=2.6)
        line(im, [(px - 4, py - 30), (px + 4, py - 30)], w=2.4, passes=1)
    # 桥栏横木
    rail = [(p[0], p[1] - 28) for p in arc]
    line(im, rail, w=2.8, tone=(120, 94, 68))
    # 桥下影
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse([x0 + 30, base - 6, x1 - 30, base + 26],
                                fill=(70, 86, 88, 60))
    im = Image.alpha_composite(im.convert("RGBA"),
                               lay.filter(ImageFilter.GaussianBlur(7))).convert("RGB")
    return im


def houses(im):
    for cx, base, w, h in [(1136, 1288, 132, 100), (1272, 1298, 100, 78)]:
        fill(im, [(cx - w / 2, base), (cx + w / 2, base), (cx + w / 2, base - h),
                  (cx - w / 2, base - h)], HOUSE, amp=2, grain=0.14)
        line(im, [(cx - w / 2, base), (cx + w / 2, base), (cx + w / 2, base - h),
                  (cx - w / 2, base - h), (cx - w / 2, base)], w=3.2)
        roof = [(cx - w / 2 - 20, base - h), (cx, base - h - 50),
                (cx + w / 2 + 20, base - h), (cx + w / 2 - 8, base - h + 10),
                (cx, base - h - 30), (cx - w / 2 + 8, base - h + 10)]
        fill(im, roof, ROOF, amp=2, grain=0.16)
        line(im, [(cx - w / 2 - 20, base - h), (cx, base - h - 50),
                  (cx + w / 2 + 20, base - h)], w=3.4)
        fill(im, [(cx - 26, base - 62), (cx + 2, base - 62),
                  (cx + 2, base - 34), (cx - 26, base - 34)], (150, 172, 182), amp=1.6)
        line(im, [(cx - 26, base - 62), (cx + 2, base - 62), (cx + 2, base - 34),
                  (cx - 26, base - 34), (cx - 26, base - 62)], w=2.4)
        line(im, [(cx - 12, base - 62), (cx - 12, base - 34)], w=1.6, alpha=180)
        fill(im, [(cx + 26, base - 48), (cx + 54, base - 48),
                  (cx + 54, base), (cx + 26, base)], (124, 92, 72), amp=1.6)
        line(im, [(cx + 26, base - 48), (cx + 54, base - 48), (cx + 54, base)], w=2.2)
        smoke = [(cx + 14, base - h - 54), (cx + 4, base - h - 100),
                 (cx + 30, base - h - 140), (cx + 14, base - h - 186)]
        for k in range(3):
            line(im, [(p[0] + R.uniform(-9, 9), p[1] + R.uniform(-6, 6)) for p in smoke],
                 w=2.6, tone=(238, 236, 228), alpha=150, passes=1, jit=4)
    return im


def crom(pts, steps=26):
    """Catmull-Rom：把几个控制点拉成顺手的一条弧。"""
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for k in range(steps):
            t = k / steps
            t2, t3 = t * t, t * t * t
            out.append((
                0.5 * (2 * p1[0] + (-p0[0] + p2[0]) * t
                       + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                       + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
                0.5 * (2 * p1[1] + (-p0[1] + p2[1]) * t
                       + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                       + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)))
    out.append(pts[-1])
    return out


def branch(im, pts, w0, w1, color, alpha=250, steps=26):
    """带收锋的枝：中轴用样条拉顺，粗细按 0.85 次幂收，接头不顿。"""
    cl = crom(pts, steps)
    n = len(cl)
    poly, rev = [], []
    for k, q in enumerate(cl):
        a = cl[max(0, k - 1)]; b = cl[min(n - 1, k + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        t = k / (n - 1)
        w = w1 + (w0 - w1) * (1 - t) ** 0.85
        poly.append((q[0] + nx * w, q[1] + ny * w))
        rev.append((q[0] - nx * w, q[1] - ny * w))
    fill(im, _jpoly(poly + rev[::-1], 1.6, 6), color, amp=1.3, grain=0.2, alpha=alpha)
    # 一侧的暗边：光从左上来，右下压一道
    shade = [(q[0] + (q[1] - cl[max(0, k - 1)][1]) * 0, q[1]) for k, q in
             enumerate([(p[0] + 2, p[1] + 2) for p in cl])]
    line(im, shade, w=2.0, tone=(72, 54, 40), alpha=120, passes=1, jit=1.4)
    return im


def leaf_cluster(im, x, y, n=6, r=7):
    for _ in range(n):
        dab(im, [(x + R.uniform(-6, 6), y + R.uniform(-6, 6))], LEAF,
            r=r, n=5, alpha=240)


def twig(im, x, y, ang, L, w=1.8, color=(84, 62, 42)):
    ex, ey = x + L * math.cos(ang), y + L * math.sin(ang)
    branch(im, [(x, y), ((x + ex) / 2 + R.uniform(-6, 6), (y + ey) / 2 + R.uniform(-6, 6)),
                (ex, ey)], w, 0.7, color, steps=14)
    return ex, ey


def tree(im):
    x, y = 306, 1244
    trunk = [(x, y), (x - 6, y - 120), (x + 14, y - 236), (x + 2, y - 340),
             (x + 12, y - 410)]
    branch(im, trunk, 13, 6.5, TREE, alpha=252, steps=30)
    for dx, dy in [(-58, 8), (64, 6), (-82, 22)]:
        branch(im, [(x + dx * 0.4, y - 8), (x + dx, y + dy)], 6, 1.2, (92, 70, 50))
    # 两主枝：一向右上、一向左上，皆是弧不是折
    mainA = [(x + 10, y - 396), (x + 78, y - 424), (x + 136, y - 462), (x + 176, y - 500)]
    mainB = [(x + 2, y - 332), (x + 70, y - 316), (x + 136, y - 336), (x + 178, y - 322)]
    mainC = [(x - 4, y - 268), (x - 72, y - 288), (x - 118, y - 322)]
    mainD = [(x, y - 214), (x + 68, y - 196), (x + 118, y - 220)]
    for k, b in enumerate([mainA, mainB, mainC, mainD]):
        branch(im, b, 8.5 - k * 1.8, 1.4, (96, 72, 50), steps=22)
    # 二级枝：从梢上挑，细而不乱
    for (tx, ty), base_ang in [((176, 500 + 306 - 306), 0)]:
        pass
    tips = [(x + 176, y - 500), (x + 178, y - 322), (x - 118, y - 322),
            (x + 118, y - 220), (x + 136, y - 462), (x + 136, y - 336)]
    for i, (tx, ty) in enumerate(tips):
        ang = -1.35 if i % 2 == 0 else -2.5
        ex, ey = twig(im, tx, ty, ang, R.uniform(34, 52), w=2.0)
        leaf_cluster(im, ex, ey, n=4, r=5)
    # 枝中侧出的小杈
    for bx, by, ang in [(x + 78, y - 424, -1.1), (x + 70, y - 316, -2.5),
                        (x - 72, y - 288, -2.9), (x + 68, y - 196, -1.9)]:
        ex, ey = twig(im, bx, by, ang, R.uniform(26, 40), w=1.5)
        leaf_cluster(im, ex, ey, n=3, r=4)
    # 树皮
    for _ in range(10):
        px = x + R.uniform(-16, 28); py = y - R.uniform(40, 390)
        line(im, [(px, py), (px + R.uniform(-3, 5), py - R.uniform(24, 50))],
             w=1.8, tone=(72, 54, 40), alpha=110, passes=1, jit=2)
    # 枯藤：垂下来的圈，钩在枝上
    for i in range(5):
        px = x + R.uniform(40, 150); py = y - R.uniform(300, 420)
        L = R.uniform(58, 100)
        curl = [(px, py), (px + 10, py + L * 0.32), (px - 8, py + L * 0.62),
                (px + 5, py + L * 0.9), (px - 5, py + L * 1.04)]
        line(im, curl, w=1.9, tone=(84, 64, 46), alpha=200, passes=1, jit=2.4)
    return im


def crows(im):
    for cx, cy, s in [(700, 470, 1.0), (788, 418, 0.85), (596, 522, 0.72)]:
        pts = [(cx - 24 * s, cy - 4 * s), (cx - 4 * s, cy - 18 * s), (cx, cy - 6 * s),
               (cx + 6 * s, cy - 19 * s), (cx + 26 * s, cy - 2 * s)]
        line(im, pts, w=3.2, tone=CROW, jit=1.2)
    return im


def road(im):
    spine = [(104, 1776), (320, 1682), (560, 1560), (724, 1430),
             (800, 1350), (856, 1308)]
    left = [(x - (18 + 0.030 * (y - 1260)), y) for x, y in spine]
    right = [(x + (18 + 0.030 * (y - 1260)), y) for x, y in spine]
    fill(im, left + right[::-1], ROAD, amp=2.2, grain=0.16)
    line(im, left, w=2.6, alpha=190)
    line(im, right, w=2.6, alpha=190)
    line(im, [(x - 6, y) for x, y in spine[1:]], w=1.8, tone=(180, 148, 100),
         alpha=150, passes=1)
    line(im, [(x + 8, y) for x, y in spine[1:]], w=1.8, tone=(180, 148, 100),
         alpha=150, passes=1)
    end = spine[-1]
    line(im, [end, (846, 1252), (900, 1232), (916, 1160), (1006, 900)],
         w=1.6, tone=(150, 122, 88), alpha=140, passes=1, jit=3.6)
    return im


def ell(cx, cy, rx, ry, n=22, squash_bottom=1.0):
    return [(cx + rx * math.cos(a),
             cy + ry * math.sin(a) * (squash_bottom if math.sin(a) > 0 else 1.0))
            for a in [i * 2 * math.pi / n for i in range(n)]]


def horse(im, x=580, y=1546):
    """瘦马：圆肚、短颈、细腿、小骑者，背向天涯。"""
    body = ell(x - 2, y - 78, 49, 29, 22, 0.92)
    fill(im, body, (206, 182, 148), amp=2, grain=0.18)
    line(im, body + [body[0]], w=2.6)
    branch(im, [(x + 36, y - 94), (x + 46, y - 108), (x + 52, y - 118)],
           11, 8, (204, 180, 146), steps=12)
    head = ell(x + 58, y - 126, 16, 11, 18, 0.95)
    fill(im, head, (212, 188, 154), amp=1.6, grain=0.18)
    line(im, head + [head[0]], w=2.8)
    line(im, [(x + 64, y - 134), (x + 68, y - 148)], w=2.2)
    line(im, [(x + 70, y - 133), (x + 74, y - 146)], w=1.8)
    fill(im, ell(x + 71, y - 123, 4, 3, 10), (190, 164, 132), amp=1)
    for t in (0.15, 0.4, 0.65, 0.85):
        px = x + 34 + 18 * t; py = y - 94 - 24 * t
        line(im, [(px, py), (px - 4, py + 8)], w=2.0, tone=(110, 84, 58),
             alpha=170, passes=1, jit=1.0)
    for dx, back in [(-28, 0), (-12, -2), (14, 2), (30, 0)]:
        line(im, [(x + dx, y - 60), (x + dx + back, y - 30), (x + dx + back, y + 4)],
             w=2.4, tone=(120, 96, 68), jit=1.0)
        line(im, [(x + dx + back - 4, y + 4), (x + dx + back + 4, y + 4)],
             w=2.2, tone=(96, 76, 54), passes=1)
    line(im, [(x - 48, y - 78), (x - 64, y - 64), (x - 76, y - 40)],
         w=3.2, tone=(118, 92, 64), alpha=215)
    line(im, [(x - 48, y - 72), (x - 60, y - 52), (x - 68, y - 30)],
         w=2.2, tone=(118, 92, 64), alpha=185, passes=1)
    # 鞍布
    fill(im, [(x - 24, y - 94), (x + 14, y - 96), (x + 12, y - 80),
              (x - 22, y - 78)], (172, 82, 66), amp=1.4, alpha=225)
    # 骑者：小身子、前倾、围巾一条
    rx, ry = x - 8, y - 100
    fill(im, [(rx - 13, ry + 18), (rx + 13, ry + 16), (rx + 9, ry - 4),
              (rx - 10, ry - 5)], CLOAK, amp=1.4)
    line(im, [(rx - 13, ry + 18), (rx + 13, ry + 16), (rx + 9, ry - 4),
              (rx - 10, ry - 5), (rx - 13, ry + 18)], w=2.4)
    fill(im, ell(rx, ry - 14, 8, 8, 16), (238, 212, 182), amp=1)
    ring(im, rx, ry - 14, 8.5, w=2.2, tone=(96, 88, 72))
    line(im, [(rx + 6, ry - 10), (rx + 28, ry - 20), (rx + 46, ry - 16)],
         w=2.2, tone=(176, 74, 62), passes=1, jit=1.2)
    line(im, [(rx + 6, ry - 6), (rx + 24, ry), (rx + 40, ry + 4)],
         w=1.7, tone=(204, 96, 82), passes=1, jit=1.2)
    line(im, [(rx + 9, ry - 2), (x + 40, y - 106), (x + 52, y - 120)],
         w=1.4, tone=(96, 76, 56), alpha=190, passes=1, jit=1.0)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse([x - 80, y + 2, x + 80, y + 20], fill=(96, 78, 56, 60))
    im = Image.alpha_composite(im.convert("RGBA"),
                               lay.filter(ImageFilter.GaussianBlur(6))).convert("RGB")
    return im


def leaves_fly(im):
    for _ in range(10):
        x, y = R.uniform(520, 1200), R.uniform(720, 1200)
        a = R.uniform(-.45, .45); L = R.uniform(10, 15)
        line(im, [(x, y), (x + L * math.cos(a), y + L * math.sin(a))],
             w=2.4, tone=LEAF, alpha=170, passes=1, jit=1.6)
    return im


def grass(im):
    for _ in range(90):
        x = R.uniform(0, 1328)
        y = R.uniform(1236, 1430) if x < 600 else R.uniform(1430, 1700)
        line(im, [(x, y), (x + R.uniform(-6, 8), y - R.uniform(10, 26))],
             w=2.2, tone=(150, 128, 84), alpha=150, passes=1, jit=1.2)
    return im


def stones(im):
    for _ in range(16):
        x, y = R.uniform(80, 1240), R.uniform(1440, 1730)
        r = R.uniform(6, 14)
        jp = [(x + r * math.cos(a), y + r * 0.6 * math.sin(a))
              for a in [i * 0.6 for i in range(-5, 6)]]
        fill(im, jp, (196, 186, 164), amp=1.5, grain=0.18, alpha=220)
        line(im, jp, w=2.0, tone=(150, 140, 118), alpha=180, passes=1)
    return im


# ---------- 素描 ----------
def sketch(im):
    d = ImageDraw.Draw(im, "RGBA")
    for pts in [[(0, 1002), (1328, 1002)], [(1000, 300), (1000, 980)],
                [(120, 1776), (360, 1664), (596, 1516), (742, 1404),
                 (844, 1306), (902, 1268), (960, 1226)]]:
        d.line(_walk(pts, 9), fill=PENCIL + (38,), width=1)
    pts = [(1000 + 128 * math.cos(a), 628 + 128 * math.sin(a))
           for a in [i * 2 * math.pi / 54 for i in range(55)]]
    line(im, pts, w=2.0, tone=PENCIL, alpha=165, passes=1)
    for pts, w in [([(0, 1012), (200, 984), (420, 1008), (700, 970), (960, 1004),
                     (1180, 976), (1328, 998)], 2.0),
                   ([(0, 1092), (260, 1068), (560, 1094), (880, 1060),
                     (1150, 1098), (1328, 1072)], 2.2)]:
        line(im, pts, w=w, tone=PENCIL, alpha=150, passes=1)
    for pts in [[(608, 1300), (720, 1278), (860, 1300), (1010, 1278),
                 (1160, 1296), (1328, 1282)],
                [(608, 1404), (700, 1422), (850, 1404), (1000, 1426),
                 (1150, 1404), (1328, 1416)]]:
        line(im, pts, w=1.8, tone=PENCIL, alpha=155, passes=1)
    arc = [(872, 1300), (898, 1260), (956, 1244), (1032, 1260), (1058, 1300)]
    line(im, arc, w=2.2, tone=PENCIL, alpha=190, passes=1)
    line(im, [(872, 1318), (902, 1284), (956, 1268), (1030, 1284), (1058, 1318)],
         w=1.6, tone=PENCIL, alpha=150, passes=1)
    for cx, base, w, h in [(1136, 1288, 132, 100), (1272, 1298, 100, 78)]:
        line(im, [(cx - w / 2, base), (cx + w / 2, base), (cx + w / 2, base - h),
                  (cx - w / 2, base - h), (cx - w / 2, base)], w=2.0, tone=PENCIL, alpha=175)
        line(im, [(cx - w / 2 - 20, base - h), (cx, base - h - 50),
                  (cx + w / 2 + 20, base - h)], w=2.2, tone=PENCIL, alpha=175)
        line(im, [(cx - 26, base - 62), (cx + 2, base - 62), (cx + 2, base - 34),
                  (cx - 26, base - 34), (cx - 26, base - 62)], w=1.6, tone=PENCIL, alpha=150)
    line(im, [(294, 1244), (290, 1114), (318, 994), (304, 894), (314, 824)],
         w=2.4, tone=(96, 92, 88), alpha=200)
    line(im, [(330, 1244), (326, 1114), (352, 994), (340, 894), (348, 824)],
         w=1.8, tone=(96, 92, 88), alpha=170)
    for b in [[(316, 842), (380, 808), (434, 774)],
              [(310, 900), (386, 922), (448, 896), (484, 914)],
              [(304, 958), (236, 944), (190, 908)],
              [(306, 1014), (376, 1030), (426, 1004)]]:
        line(im, b, w=2.2, tone=(96, 92, 88), alpha=190)
    line(im, [(120, 1776), (360, 1664), (596, 1516), (742, 1404), (844, 1306),
              (902, 1268)], w=1.8, tone=PENCIL, alpha=140)
    line(im, [(150, 1700), (390, 1606), (616, 1480), (770, 1390)],
         w=1.2, tone=PENCIL, alpha=95, passes=1)
    x, y = 580, 1546
    body = [(x - 42, y - 96), (x - 10, y - 112), (x + 26, y - 110), (x + 48, y - 90),
            (x + 44, y - 62), (x + 10, y - 48), (x - 28, y - 52), (x - 48, y - 72),
            (x - 42, y - 96)]
    line(im, body, w=2.2, tone=(96, 92, 88), alpha=190)
    line(im, [(x + 40, y - 100), (x + 54, y - 152), (x + 80, y - 168)], w=2.2,
         tone=(96, 92, 88))
    line(im, [(x + 44, y - 146), (x + 92, y - 172), (x + 98, y - 146),
              (x + 48, y - 120)], w=2.0, tone=(96, 92, 88), alpha=180)
    for dx in (-30, -14, 14, 30):
        line(im, [(x + dx, y - 58), (x + dx, y - 16), (x + dx, y + 8)],
             w=1.8, tone=(96, 92, 88), alpha=185)
    rx, ry = x - 8, y - 126
    line(im, [(rx - 20, ry + 30), (rx + 20, ry + 30), (rx + 16, ry - 2),
              (rx - 16, ry - 2), (rx - 20, ry + 30)], w=2.0, tone=(94, 98, 110))
    ring(im, rx, ry - 16, 12, w=2.0, tone=(94, 98, 110), alpha=190)
    line(im, [(rx + 10, ry - 8), (rx + 54, ry - 20), (rx + 88, ry - 8)],
         w=2.0, tone=(94, 98, 110), alpha=180)
    for cx, cy, s in [(700, 470, 1.0), (788, 418, 0.85), (596, 522, 0.72)]:
        line(im, [(cx - 24 * s, cy - 4 * s), (cx - 4 * s, cy - 18 * s), (cx, cy - 6 * s),
                  (cx + 6 * s, cy - 19 * s), (cx + 26 * s, cy - 2 * s)],
             w=2.0, tone=(94, 98, 110), alpha=180, passes=1)
    for _ in range(46):
        x, y = R.uniform(120, 560), R.uniform(1500, 1740)
        line(im, [(x, y), (x + 24, y + 5)], w=1.3, tone=(120, 126, 138),
             alpha=70, passes=1, jit=1)
    for _ in range(30):
        x, y = R.uniform(250, 400), R.uniform(1180, 1380)
        line(im, [(x, y), (x + 4, y + 18)], w=1.2, tone=(116, 122, 136),
             alpha=60, passes=1, jit=1)
    for _ in range(22):
        x, y = R.uniform(40, 1290), R.uniform(1075, 1125)
        line(im, [(x, y), (x + 26, y + 4)], w=1.2, tone=(120, 126, 138),
             alpha=55, passes=1, jit=1)
    return im


# ---------- 成片 ----------
def warm_light(im):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay, "RGBA")
    ld.ellipse([560, 260, 1460, 1120], fill=(250, 186, 112, 22))
    lay = lay.filter(ImageFilter.GaussianBlur(180))
    return Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(mask)
    d.ellipse([-300, -340, W + 300, H + 260], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(190))
    ink = Image.new("RGB", (W, H), (246, 236, 216))
    return Image.composite(im, ink, mask)


def paper_tooth(im):
    n = Image.effect_noise((W, H), 10)
    return ImageChops.add(im, Image.merge("RGB", [n.point(lambda v: int(v * 0.022))] * 3))


def scene(im, final=False):
    im = sky(im)
    im = hills(im)
    im = sun(im, final=final)
    im = ground(im)
    im = stream(im)
    im = bridge(im)
    im = houses(im)
    im = grass(im)
    im = stones(im)
    im = road(im)
    im = tree(im)
    im = crows(im)
    im = horse(im)
    if final:
        im = leaves_fly(im)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        d = ImageDraw.Draw(im)
        sp.caption(d, "天净沙 · 秋思", "元 · 马致远", [
            "枯藤老树昏鸦，小桥流水人家，",
            "古道西风瘦马。夕阳西下，",
            "断肠人在天涯。",
        ], title_xy=(88, 128), ink=(64, 54, 44), sub=(112, 96, 74),
           rule=(186, 136, 72))
    return paper_tooth(im)


def edge_mask(col):
    """色块之间的分界，比亮度边缘更靠得住。"""
    a = ImageChops.difference(col, ImageChops.offset(col, 2, 0)).convert("L")
    b = ImageChops.difference(col, ImageChops.offset(col, 0, 2)).convert("L")
    e = ImageChops.lighter(a, b).point(lambda v: 255 if v > 26 else 0)
    return e.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8))


def sketch_from(im):
    col = scene(paper())
    mask = edge_mask(col)
    md = ImageDraw.Draw(mask)
    md.rectangle([0, 0, W - 1, 2], fill=0)
    md.rectangle([0, H - 3, W - 1, H - 1], fill=0)
    md.rectangle([0, 0, 2, H - 1], fill=0)
    md.rectangle([W - 3, 0, W - 1, H - 1], fill=0)
    ink = Image.new("RGB", (W, H), PENCIL)
    im = Image.composite(ink, im, mask.point(lambda v: int(v * 0.86)))
    d = ImageDraw.Draw(im, "RGBA")
    # 起稿的辅助线：地平、日光轴、路的中线
    for pts in [[(0, 1004), (1328, 1004)], [(1000, 320), (1000, 980)],
                [(104, 1776), (320, 1682), (560, 1560), (724, 1430), (856, 1308)]]:
        d.line(_walk(pts, 10), fill=PENCIL + (34,), width=1)
    # 排线：地、树根、山坡
    for _ in range(56):
        x, y = R.uniform(120, 640), R.uniform(1460, 1740)
        line(im, [(x, y), (x + 26, y + 5)], w=1.4, tone=(118, 124, 138),
             alpha=80, passes=1, jit=1)
    for _ in range(30):
        x, y = R.uniform(240, 380), R.uniform(1180, 1400)
        line(im, [(x, y), (x + 4, y + 18)], w=1.3, tone=(114, 120, 136),
             alpha=60, passes=1, jit=1)
    for _ in range(24):
        x, y = R.uniform(40, 1290), R.uniform(1072, 1128)
        line(im, [(x, y), (x + 26, y + 4)], w=1.3, tone=(118, 124, 138),
             alpha=55, passes=1, jit=1)
    return im


def main():
    for stage, name in [("sketch", "第001课-素描.png"),
                        ("color", "第001课-上色.png"),
                        ("final", "第001课.png")]:
        im = build(stage)
        im.save(f"图/{name}")
        print("ok", name, im.size)


if __name__ == "__main__":
    main()
