# -*- coding: utf-8 -*-
"""弟子规 · 画法 v2（015 起用；001–014 保留旧图不动）

比 v1 多的是四样：**厚度**（家具正面＋台面两条线）、**影子**（物件与人的落地影）、
**光**（窗外一片斜光落在墙上地上）、**褶**（衣纹、布纹、木纹各三两道）。
人仍只画背影或侧影，不画正脸；线仍要手抖，但收笔带一点提按。
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter

W, H = 1328, 1776

PAPER = (246, 240, 228)
WALL_HI = (240, 231, 213)
WALL_LO = (222, 209, 188)
FLOOR_FAR = (196, 168, 132)
FLOOR_NEAR = (214, 186, 148)
INK = (46, 40, 34)
SOFT = (104, 90, 74)
RED = (163, 72, 54)
WOOD_D = (128, 92, 60)
WOOD_L = (176, 137, 96)
CLOTH_A = (92, 108, 124)
CLOTH_B = (176, 132, 104)
CLOTH_C = (150, 160, 138)
WARM = (244, 204, 146)
SHADOW = (86, 62, 44)


# ---------------------------------------------------------------- 基础
def _paper(img):
    r = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(r)
    rr = random.Random(7)
    for _ in range(2600):
        d.point((rr.randrange(W), rr.randrange(H)), fill=rr.randrange(4, 16))
    for _ in range(120):
        x, y = rr.randrange(W), rr.randrange(H)
        d.line([(x, y), (x + rr.randrange(-40, 40), y + rr.randrange(-12, 12))],
               fill=rr.randrange(4, 10), width=1)
    r = r.filter(ImageFilter.GaussianBlur(2.2))
    img.paste(Image.new("RGB", (W, H), (224, 213, 194)), (0, 0), r)


def canvas():
    im = Image.new("RGB", (W, H), PAPER)
    _paper(im)
    return im


def _jitter(pts, amp=1.8, seed=0):
    rr = random.Random(seed)
    return [(x + rr.uniform(-amp, amp), y + rr.uniform(-amp, amp)) for x, y in pts]


def ink(d, pts, w=5, col=INK, close=False, seed=1, amp=1.6, taper=True):
    seq = list(pts)
    if close:
        seq.append(seq[0])
    seq = _jitter(seq, amp, seed)
    rr = random.Random(seed)
    for i, (a, b) in enumerate(zip(seq, seq[1:])):
        n = max(3, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 7))
        ps = []
        for k in range(n + 1):
            t = k / n
            ps.append((a[0] + (b[0] - a[0]) * t + rr.uniform(-1, 1),
                       a[1] + (b[1] - a[1]) * t + rr.uniform(-1, 1)))
        ww = w
        if taper and seq[1] is not None:
            ww = max(2, int(w * (1.0 - 0.35 * (i / max(1, len(seq) - 2)))))
        d.line(ps, fill=col, width=ww, joint="curve")


def poly(im, d, pts, col, outline=INK, w=4, seed=2, shadow=None):
    if shadow:
        sx, sy, sr = shadow
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse([sx - sr, sy - sr * 0.38, sx + sr, sy + sr * 0.38],
                                   fill=SHADOW + (36,))
        im.paste(sh, (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
    d.polygon(pts, fill=col)
    if outline:
        ink(d, pts, w, outline, close=True, seed=seed)


def shadow_blob(im, cx, cy, rx, ry=None, a=34):
    ry = ry or rx * 0.36
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=SHADOW + (a,))
    im.paste(sh, (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))


def grain(d, x0, y0, x1, y1, n=6, col=(86, 60, 40), seed=0):
    rr = random.Random(seed)
    for i in range(n):
        y = y0 + (y1 - y0) * (i + 0.5) / n
        pts = [(x0 + 8, y + rr.uniform(-2, 2)), (x1 - 8, y + rr.uniform(-4, 4))]
        d.line(pts, fill=col + (150,), width=2)


# ---------------------------------------------------------------- 空间
def room(im, d, floor_y=1120, wall_top=120, vanish=560):
    """墙有上下渐变，地有透视木纹，墙脚有一道踢脚线。"""
    for y in range(wall_top, floor_y):                     # 墙上暗下亮的渐变
        t = (y - wall_top) / max(1, floor_y - wall_top)
        c = tuple(int(WALL_HI[i] * (1 - t) + WALL_LO[i] * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    for y in range(floor_y, H):
        t = (y - floor_y) / max(1, H - floor_y)
        c = tuple(int(FLOOR_FAR[i] * (1 - t) + FLOOR_NEAR[i] * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    ink(d, [(0, wall_top), (W, wall_top - 4)], 3, SOFT, seed=3, amp=1)
    d.rectangle([0, floor_y - 16, W, floor_y], fill=(206, 192, 170))
    ink(d, [(0, floor_y), (W, floor_y - 6)], 6, seed=4)
    # 地缝：近大远小
    for i in range(7):
        y = floor_y + 22 + int((H - floor_y - 40) * (i / 7) ** 1.4)
        ink(d, [(0, y), (W, y - 3)], 2, (176, 148, 112), seed=10 + i, amp=1)
    y = floor_y
    for i in range(9):                                     # 透视线
        x = int(60 + i * 152) - vanish
        ink(d, [(x + vanish * 0.0, floor_y), (x, H)], 2, (180, 152, 116), seed=20 + i, amp=1)
    _light(im, d, floor_y)


def _light(im, d, floor_y, x=780):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(lay)
    dd.polygon([(x - 240, 300), (x + 250, 300), (x + 470, floor_y + 200), (x - 20, floor_y + 200)],
               fill=(255, 232, 186, 26))
    im.paste(lay, (0, 0), lay.filter(ImageFilter.GaussianBlur(46)))


def window(d, x=800, y=340, w=380, h=430, night=False):
    sky = (78, 96, 116) if night else (176, 202, 208)
    d.rectangle([x, y, x + w, y + h], fill=sky)
    if night:
        d.ellipse([x + w * 0.62, y + h * 0.22, x + w * 0.82, y + h * 0.42], fill=(246, 238, 210))
    else:
        d.ellipse([x + w * 0.68, y + h * 0.16, x + w * 0.84, y + h * 0.32], fill=(250, 240, 206))
    d.rectangle([x - 14, y - 14, x + w + 14, y + h + 14], fill=(146, 108, 72))
    d.rectangle([x, y, x + w, y + h], fill=sky)
    ink(d, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], 7, close=True)
    ink(d, [(x + w / 2, y), (x + w / 2, y + h)], 5)
    ink(d, [(x, y + h / 2), (x + w, y + h / 2)], 5)
    ink(d, [(x - 20, y + h + 16), (x + w + 20, y + h + 14)], 5, seed=9)


def curtain(d, x, y0, y1, w=110, col=(206, 190, 166)):
    poly_pts = [(x, y0), (x + w, y0 + 12), (x + w * 0.8, y1), (x - 10, y1 - 16)]
    poly(Image.new("RGB", (1, 1)), d, poly_pts, col, None)
    for i in range(3):
        ink(d, [(x + 18 + i * 28, y0 + 20), (x + 6 + i * 30, y1 - 24)], 2, (170, 152, 128), seed=30 + i)


# ---------------------------------------------------------------- 家具
def table(im, d, cx, y, w=560, h=150, depth=54, col=WOOD_L):
    x0, x1 = cx - w // 2, cx + w // 2
    shadow_blob(im, cx, y + h + 12, w * 0.56, a=40)
    # 台面（有厚度）
    top = [(x0, y), (x1, y), (x1 - 8, y - depth), (x0 + 8, y - depth)]
    poly(im, d, top, (196, 156, 112), INK, 4, seed=5)
    poly(im, d, [(x0, y), (x1, y), (x1, y + 22), (x0, y + 22)], col, INK, 4, seed=6)
    grain(d, x0, y + 4, x1, y + 20, 3, seed=7)
    # 四腿：前两粗、后两细
    for lx, lw in ((x0 + 26, 16), (x1 - 26, 16)):
        poly(im, d, [(lx - lw / 2, y + 20), (lx + lw / 2, y + 20),
                     (lx + lw / 2 - 3, y + h), (lx - lw / 2 + 3, y + h)],
             WOOD_D, INK, 4, seed=int(lx))
    for lx in (x0 + 70, x1 - 70):
        d.line([(lx, y - 10), (lx + 4, y + h - 20)], fill=(150, 116, 82), width=5)


def stool(im, d, cx, y, w=150, h=110, col=WOOD_L):
    shadow_blob(im, cx, y + 6, w * 0.9, a=26)
    poly(im, d, [(cx - w / 2, y - 26), (cx + w / 2, y - 26),
                 (cx + w / 2 - 6, y), (cx - w / 2 + 6, y)], col, INK, 4, seed=9)
    for lx in (cx - w / 2 + 16, cx + w / 2 - 16):
        poly(im, d, [(lx - 8, y), (lx + 8, y), (lx + 6, y + h), (lx - 6, y + h)],
             WOOD_D, INK, 4, seed=int(lx))


def chair(im, d, cx, y, w=200, h=270, col=WOOD_L):
    shadow_blob(im, cx, y + 10, w * 0.9, a=30)
    poly(im, d, [(cx - w / 2, y - 30), (cx + w / 2, y - 30),
                 (cx + w / 2 - 8, y), (cx - w / 2 + 8, y)], col, INK, 4, seed=11)
    for lx in (cx - w / 2 + 14, cx + w / 2 - 14):
        poly(im, d, [(lx - 9, y), (lx + 9, y), (lx + 7, y + h), (lx - 7, y + h)],
             WOOD_D, INK, 4, seed=int(lx))
    # 靠背：框＋三根枨
    bx0, bx1, by0, by1 = cx - w / 2 + 8, cx + w / 2 - 8, y - h, y - 44
    poly(im, d, [(bx0, by0), (bx1, by0), (bx1, by0 + 26), (bx0, by0 + 26)], col, INK, 4, seed=12)
    poly(im, d, [(bx0, by0), (bx0 + 24, by0), (bx0 + 24, by1), (bx0, by1)], col, INK, 4, seed=13)
    poly(im, d, [(bx1 - 24, by0), (bx1, by0), (bx1, by1), (bx1 - 24, by1)], col, INK, 4, seed=14)
    for i in range(3):
        yy = by0 + 60 + i * 54
        d.line([(bx0 + 26, yy), (bx1 - 26, yy - 3)], fill=(120, 88, 58), width=7)


def rack(im, d, cx, y, w=360, h=430):
    """衣桁：一根横杆，两支叉脚。"""
    shadow_blob(im, cx, y + 8, w * 0.7, a=24)
    for lx in (cx - w / 2 + 30, cx + w / 2 - 30):
        ink(d, [(lx, y - h + 60), (lx - 26, y)], 7, seed=int(lx))
        ink(d, [(lx, y - h + 60), (lx + 26, y)], 7, seed=int(lx) + 1)
    ink(d, [(cx - w / 2, y - h + 52), (cx + w / 2, y - h + 46)], 12, seed=31)
    ink(d, [(cx - w / 2, y - h + 78), (cx + w / 2, y - h + 72)], 5, seed=32)


def chest(im, d, x0, y0, w=470, h=300):
    shadow_blob(im, x0 + w // 2, y0 + h + 8, w * 0.56, a=30)
    poly(im, d, [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], WOOD_D, INK, 5, seed=33)
    poly(im, d, [(x0 + 12, y0 + 16), (x0 + w - 12, y0 + 16),
                 (x0 + w - 12, y0 + h - 16), (x0 + 12, y0 + h - 16)], (184, 142, 100), INK, 3, seed=34)
    for i in range(2):
        yy = y0 + 60 + i * (h - 120)
        ink(d, [(x0 + 16, yy), (x0 + w - 16, yy - 3)], 3, (140, 104, 66), seed=35 + i)
    d.rounded_rectangle([x0 + w / 2 - 26, y0 + h / 2 - 22, x0 + w / 2 + 26, y0 + h / 2 + 16],
                        4, fill=(206, 170, 96), outline=INK, width=3)


def chest_small(im, d, x0, y0, w=210, h=150):
    poly(im, d, [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], (190, 150, 104), INK, 4, seed=41)
    ink(d, [(x0 + 10, y0 + 26), (x0 + w - 10, y0 + 24)], 3, (140, 104, 66), seed=42)
    d.ellipse([x0 + w / 2 - 8, y0 + h / 2 - 8, x0 + w / 2 + 8, y0 + h / 2 + 8], fill=(206, 170, 96))


def basin(im, d, cx, y, r=110, col=(206, 214, 208)):
    shadow_blob(im, cx, y + 6, r * 1.15, a=28)
    d.pieslice([cx - r, y - r, cx + r, y + r * 0.9], 0, 180, fill=(198, 206, 200))
    d.ellipse([cx - r, y - r * 0.34, cx + r, y + r * 0.86], fill=col)
    ink(d, [(cx - r, y), (cx + r, y)], 5)
    d.arc([cx - r, y - r, cx + r, y + r], 0, 180, fill=INK, width=5)
    # 水光
    d.arc([cx - r * 0.6, y - r * 0.1, cx + r * 0.6, y + r * 0.5], 200, 330,
          fill=(236, 244, 242), width=6)


def bowl(im, d, cx, y, r=34, col=(198, 132, 96)):
    shadow_blob(im, cx, y + 4, r * 1.2, a=22)
    d.pieslice([cx - r, y - r * 0.8, cx + r, y + r * 1.5], 0, 180, fill=col)
    d.arc([cx - r, y - r * 0.8, cx + r, y + r * 1.5], 0, 180, fill=INK, width=4)
    d.ellipse([cx - r, y - r * 0.52, cx + r, y + r * 0.40], fill=col)
    ink(d, [(cx - r, y), (cx + r, y)], 4)


def cup(im, d, cx, y, r=24, col=(238, 232, 216)):
    shadow_blob(im, cx, y + 2, r * 1.3, a=18)
    poly(im, d, [(cx - r, y - r * 1.5), (cx + r, y - r * 1.5),
                 (cx + r * 0.82, y), (cx - r * 0.82, y)], col, INK, 4, seed=int(cx))
    d.ellipse([cx - r, y - r * 1.62, cx + r, y - r * 1.38], fill=(250, 246, 236))


def kettle(im, d, cx, y, r=52):
    shadow_blob(im, cx, y + 4, r * 1.3, a=26)
    d.ellipse([cx - r, y - r * 1.5, cx + r, y + r * 0.5], fill=(120, 116, 106))
    d.pieslice([cx - r * 0.8, y - r * 1.2, cx + r * 0.8, y + r * 0.3], 0, 180, fill=(138, 132, 120))
    ink(d, [(cx - r * 0.8, y - r * 0.2), (cx + r * 0.8, y - r * 0.2)], 4)
    d.line([(cx + r * 0.7, y - r * 0.8), (cx + r * 1.5, y - r * 1.2)], fill=INK, width=7)
    d.arc([cx - r * 0.55, y - r * 2.0, cx + r * 0.55, y - r * 1.0], 0, 180, fill=INK, width=6)


def shoes(im, d, x, y, n=2, col=(96, 84, 66)):
    for i in range(n):
        dx = x + i * 130
        shadow_blob(im, dx + 45, y + 12, 70, a=20)
        poly(im, d, [(dx, y), (dx + 110, y - 6), (dx + 120, y + 26), (dx + 20, y + 34)],
             col, INK, 4, seed=int(dx))
        d.arc([dx + 74, y - 26, dx + 116, y + 6], 180, 360, fill=INK, width=4)


def hat(im, d, cx, y, r=64, col=(52, 48, 44)):
    shadow_blob(im, cx, y + 4, r * 1.1, a=16)
    d.ellipse([cx - r, y - r * 0.5, cx + r, y + r * 0.28], fill=col)
    d.pieslice([cx - r * 0.62, y - r * 1.5, cx + r * 0.62, y + r * 0.12], 180, 360, fill=col)
    ink(d, [(cx - r, y), (cx + r, y - 2)], 4)


def vase(im, d, cx, y, h=120, col=(150, 170, 156)):
    poly(im, d, [(cx - 18, y - h), (cx + 18, y - h), (cx + 30, y), (cx - 30, y)], col, INK, 4, seed=int(cx))
    for i in range(3):
        d.line([(cx - 2, y - h - 8), (cx - 10 + i * 12, y - h - 62)], fill=(110, 128, 96), width=3)


def lamp(im, d, cx, y, h=150):
    ink(d, [(cx, y), (cx - 4, y - 40)], 6)
    poly(im, d, [(cx - 34, y - 40), (cx + 34, y - 40), (cx + 26, y - h), (cx - 26, y - h)],
         (240, 218, 176), INK, 4, seed=int(cx))
    img_im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(img_im)
    for i in range(8):
        rr = 210 - i * 22
        dd.ellipse([cx - rr, y - h - 40 - rr * 0.8, cx + rr, y - h - 40 + rr * 0.8],
                   fill=(255, 214, 150, 12))
    im.paste(img_im, (0, 0), img_im.filter(ImageFilter.GaussianBlur(40)))


def door(im, d, x0, y0, w=430, h=760):
    """门框＋门槛：门槛用深色一道，正是「勿践阈」。"""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(182, 146, 106))
    ink(d, [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], 9, close=True, seed=51)
    ink(d, [(x0 + w / 2, y0 + 6), (x0 + w / 2, y0 + h - 6)], 5, seed=52)
    poly(im, d, [(x0 - 26, y0 + h - 34), (x0 + w + 26, y0 + h - 38),
                 (x0 + w + 20, y0 + h), (x0 - 20, y0 + h)], (94, 74, 56), INK, 4, seed=53)


def threshold(im, d, x0, x1, y):
    poly(im, d, [(x0, y - 26), (x1, y - 30), (x1, y), (x0, y + 4)], (88, 68, 52), INK, 5, seed=54)


def rug(im, d, cx, y, w=520, h=120, col=(188, 164, 132)):
    shadow_blob(im, cx, y + 6, w * 0.6, a=16)
    poly(im, d, [(cx - w / 2, y + h / 2), (cx + w / 2, y + h / 2),
                 (cx + w / 2 - 40, y - h / 2), (cx - w / 2 + 40, y - h / 2)], col, INK, 3, seed=55)
    for i in range(3):
        d.line([(cx - w * 0.36, y - h / 2 + 20 + i * 26), (cx + w * 0.36, y - h / 2 + 18 + i * 26)],
               fill=(160, 138, 108), width=2)


# ---------------------------------------------------------------- 人
def person(im, d, cx, feet_y, h=620, cloth=CLOTH_A, back=True, seed=61,
           arm="side", hair=(46, 40, 34)):
    """背影/侧影：肩有坡、腰有收、衣有褶、脚有影；头上有发，不画五官。"""
    shadow_blob(im, cx, feet_y + 8, h * 0.30, a=30)
    hh = h * 0.145                      # 头高
    hy = feet_y - h + hh
    sw = h * 0.115                      # 半肩宽
    wa = h * 0.088                      # 半腰宽
    hip = feet_y - h * 0.42
    body = [(cx - sw, hy + hh * 0.72), (cx + sw, hy + hh * 0.70),
            (cx + wa + h * 0.012, hip), (cx + wa * 0.92, feet_y - h * 0.06),
            (cx - wa * 0.92, feet_y - h * 0.06), (cx - wa - h * 0.012, hip)]
    d.polygon(body, fill=cloth)
    d.ellipse([cx - sw * 1.02, hy + hh * 0.5, cx + sw * 1.02, hy + hh * 1.55], fill=cloth)
    ink(d, body, 5, close=True, seed=seed)
    # 衣褶
    for i in range(3):
        x = cx - wa * 0.6 + i * wa * 0.6
        ink(d, [(x, hy + hh * 0.9), (x + wa * 0.25, hip), (x + wa * 0.1, feet_y - h * 0.1)],
            2, (70, 66, 58), seed=seed + i, amp=1)
    # 领口（背影一道弧）
    d.arc([cx - sw * 0.52, hy + hh * 0.62, cx + sw * 0.52, hy + hh * 1.05], 200, 340,
          fill=(58, 52, 46), width=4)
    # 手臂：贴着身侧一道，带手
    if arm in ("side", "raise"):
        ax = cx + sw * 0.86 if back else cx + sw * 0.8
        if arm == "raise":
            ink(d, [(ax, hy + hh), (ax + h * 0.06, hip + 20)], 16, cloth, seed=seed + 4)
            d.ellipse([ax + h * 0.02, hip + 6, ax + h * 0.09, hip + 62], fill=(196, 158, 132))
        else:
            d.polygon([(ax - h * 0.028, hy + hh * 1.05), (ax + h * 0.030, hy + hh * 1.0),
                       (ax + h * 0.016, hip + 16), (ax - h * 0.034, hip + 12)], fill=cloth)
            ink(d, [(ax - h * 0.028, hy + hh * 1.05), (ax + h * 0.030, hy + hh * 1.0),
                    (ax + h * 0.016, hip + 16), (ax - h * 0.034, hip + 12)], 3, close=True, seed=seed + 4)
            d.ellipse([ax - h * 0.02, hip + 8, ax + h * 0.04, hip + 58], fill=(196, 158, 132))
    # 腿与脚
    lw = h * 0.052
    for lx in (cx - wa * 0.5, cx + wa * 0.5):
        d.line([(lx, feet_y - h * 0.34), (lx, feet_y - 8)], fill=(62, 56, 48), width=int(lw))
    for lx in (cx - wa * 0.5, cx + wa * 0.5):
        d.arc([lx - lw, feet_y - 34, lx + lw, feet_y + 8], 0, 180, fill=(48, 42, 36), width=3)
        d.ellipse([lx - lw * 1.5, feet_y - 12, lx + lw * 1.3, feet_y + 10], fill=(52, 46, 40))
    # 头与发
    d.ellipse([cx - hh * 0.86, hy - hh * 0.9, cx + hh * 0.86, hy + hh * 0.9], fill=(198, 162, 136))
    if back:
        d.pieslice([cx - hh * 0.92, hy - hh * 1.0, cx + hh * 0.92, hy + hh * 0.86], 160, 380, fill=hair)
    else:
        d.pieslice([cx - hh * 0.92, hy - hh * 1.0, cx + hh * 0.92, hy + hh * 0.6], 175, 365, fill=hair)
        d.ellipse([cx + hh * 0.2, hy - hh * 0.2, cx + hh * 0.5, hy + hh * 0.12], fill=(188, 152, 128))
    ink(d, [(cx - hh * 0.86, hy), (cx - hh * 0.8, hy + hh * 0.55)], 3, (70, 60, 52), seed=seed + 5)


def child(im, d, cx, feet_y, h=380, cloth=CLOTH_B, seed=71):
    """孩子：头大一圈，肩窄，衣短。"""
    shadow_blob(im, cx, feet_y + 6, h * 0.34, a=26)
    hh = h * 0.19
    hy = feet_y - h + hh
    sw = h * 0.105
    body = [(cx - sw, hy + hh * 0.80), (cx + sw, hy + hh * 0.78),
            (cx + sw * 0.92, feet_y - h * 0.10), (cx - sw * 0.92, feet_y - h * 0.10)]
    d.polygon(body, fill=cloth)
    d.ellipse([cx - sw * 1.02, hy + hh * 0.5, cx + sw * 1.02, hy + hh * 1.55], fill=cloth)
    ink(d, body, 5, close=True, seed=seed)
    d.line([(cx, hy + hh * 0.75), (cx, feet_y - h * 0.12)], fill=(84, 68, 56), width=3)
    for lx in (cx - sw * 0.42, cx + sw * 0.42):
        d.line([(lx, feet_y - h * 0.14), (lx, feet_y - 6)], fill=(74, 62, 52), width=10)
        d.ellipse([lx - 22, feet_y - 14, lx + 22, feet_y + 8], fill=(60, 52, 44))
    d.ellipse([cx - hh * 0.9, hy - hh * 0.88, cx + hh * 0.9, hy + hh * 0.9], fill=(202, 166, 140))
    d.pieslice([cx - hh * 0.96, hy - hh * 1.02, cx + hh * 0.96, hy + hh * 0.82], 160, 380,
               fill=(52, 44, 38))
    ink(d, [(cx - hh * 0.9, hy + hh * 0.1), (cx - hh * 0.82, hy + hh * 0.6)], 3,
        (72, 62, 54), seed=seed + 1)


# ---------------------------------------------------------------- 题款
def caption(d, title, sub, lines, note=""):
    from PIL import ImageFont
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    fp = os.path.join(os.path.dirname(here), "assets", "LXGWWenKai-Regular.ttf")
    f48 = ImageFont.truetype(fp, 50)
    f30 = ImageFont.truetype(fp, 30)
    y0 = 1494
    ink(d, [(112, y0), (1216, y0 - 6)], 3, (156, 136, 112))
    d.text((112, y0 + 22), title, font=f48, fill=(44, 38, 32))
    d.text((1128, y0 + 34), sub, font=f30, fill=(126, 104, 84))
    yy = y0 + 96
    for ln in lines:
        d.text((112, yy), ln, font=f30, fill=(92, 80, 66))
        yy += 44
    if note:
        d.text((112, yy + 8), note, font=f30, fill=(148, 118, 94))


def seal(im):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([1130, 1598, 1222, 1690], 8, fill=RED)
    from PIL import ImageFont
    import os
    fp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                      "assets", "JFZSKSealScript_V3.ttf")
    try:
        f = ImageFont.truetype(fp, 42)
        d.text((1152, 1618), "澤", font=f, fill=(248, 240, 226))
    except Exception:
        pass


def vignette(im):
    lay = Image.new("L", (W, H), 255)
    dd = ImageDraw.Draw(lay)
    dd.ellipse([-300, -260, W + 300, H + 260], fill=206)
    lay = lay.filter(ImageFilter.GaussianBlur(170))
    im.paste(Image.new("RGB", (W, H), (232, 222, 202)), (0, 0),
             Image.eval(lay, lambda v: 255 - v))
