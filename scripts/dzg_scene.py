# -*- coding: utf-8 -*-
"""弟子规主图 · 画法库（今日场景，不画古人衣冠）

一张图＝一间屋或一方院：先铺纸，再落墙、地、窗，再落器物，最后落人。
人只画侧脸或背影，不画正脸；线要抖，色要涂出线外；留白给字。
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter

W, H = 1328, 1776
PAPER = (249, 243, 231)
WALL = (238, 226, 205)
FLOOR = (206, 178, 140)
INK = (58, 48, 40)
SOFT = (120, 104, 86)
RED = (163, 72, 54)
BLUE = (108, 140, 156)
GREEN = (122, 140, 106)
WARM = (240, 196, 132)


def canvas(seed=0):
    im = Image.new("RGB", (W, H), PAPER)
    r = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(r)
    rr = random.Random(seed)
    for _ in range(2200):          # 纸纹
        x, y = rr.randrange(W), rr.randrange(H)
        d.point((x, y), fill=rr.randrange(6, 18))
    r = r.filter(ImageFilter.GaussianBlur(2))
    im.paste(Image.new("RGB", (W, H), (226, 216, 198)), (0, 0), r)
    return im


def jline(d, pts, w=5, col=INK, close=False, seed=1):
    """手不稳的线：每段抖两三下。"""
    rr = random.Random(seed)
    seq = pts + ([pts[0]] if close else [])
    for a, b in zip(seq, seq[1:]):
        x1, y1 = a; x2, y2 = b
        n = max(2, int(math.hypot(x2 - x1, y2 - y1) / 8))
        ps = []
        for i in range(n + 1):
            t = i / n
            jx = rr.uniform(-1.6, 1.6) * (0 if i in (0, n) else 1)
            jy = rr.uniform(-1.6, 1.6) * (0 if i in (0, n) else 1)
            ps.append((x1 + (x2 - x1) * t + jx, y1 + (y2 - y1) * t + jy))
        d.line(ps, fill=col, width=w, joint="curve")


def fill(d, pts, col, alpha=255):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).polygon(pts, fill=col + (alpha,))
    return layer


def soft(im, layer, blur=1.4):
    im.paste(layer, (0, 0), layer.filter(ImageFilter.GaussianBlur(blur)))


def hatch(d, box, col=(150, 130, 108), gap=22, slant=14):
    x0, y0, x1, y1 = box
    for x in range(int(x0) - (y1 - y0), int(x1), gap):
        d.line([(x, y1), (x + (y1 - y0) * slant / 100, y0)], fill=col, width=2)


def room(d, floor_y=1150, wall_top=170):
    d.rectangle([0, 0, W, H], fill=PAPER)
    d.rectangle([0, wall_top, W, floor_y], fill=WALL)
    d.rectangle([0, floor_y, W, H], fill=FLOOR)
    jline(d, [(0, wall_top), (W, wall_top)], 3, SOFT)
    jline(d, [(0, floor_y), (W, floor_y)], 6)
    for i in range(6):                       # 地席纹
        y = floor_y + 40 + i * 62
        jline(d, [(0, y), (W, y - 6)], 2, (172, 142, 106), seed=10 + i)
    for i in range(4):                       # 墙板缝
        x = 100 + i * 320
        jline(d, [(x, wall_top + 20), (x, floor_y - 10)], 2, (214, 198, 172), seed=20 + i)


def window(d, x=760, y=380, w=420, h=430, night=False):
    sky = (86, 104, 124) if night else (186, 210, 214)
    d.rectangle([x, y, x + w, y + h], fill=sky)
    jline(d, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], 6, close=True)
    jline(d, [(x + w / 2, y), (x + w / 2, y + h)], 5)
    jline(d, [(x, y + h / 2), (x + w, y + h / 2)], 5)
    if night:
        cx, cy, r = x + w * 0.68, y + h * 0.3, 34
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(246, 238, 208))


def table(d, cx, y, w=520, h=120):
    x0, x1 = cx - w / 2, cx + w / 2
    d.rectangle([x0, y, x1, y + 26], fill=(150, 108, 74))
    jline(d, [(x0, y), (x1, y), (x1, y + 26), (x0, y + 26)], 5, close=True)
    for lx in (x0 + 40, x1 - 40):
        jline(d, [(lx, y + 26), (lx - 6, y + h)], 5)
        jline(d, [(lx, y + 26), (lx + 6, y + h)], 5)


def bowl(d, cx, y, r=34, col=(198, 132, 96)):
    d.pieslice([cx - r, y - r * 0.8, cx + r, y + r * 1.4], 0, 180, fill=col)
    jline(d, [(cx - r, y), (cx + r, y)], 4)
    d.arc([cx - r, y - r * 0.8, cx + r, y + r * 1.4], 0, 180, fill=INK, width=4)


def cup(d, cx, y, r=24, col=(236, 230, 216)):
    d.rounded_rectangle([cx - r, y - r * 1.4, cx + r, y + r * 0.6], 10, fill=col,
                        outline=INK, width=4)


def quilt(d, cx, y, w=420, h=210):
    d.rounded_rectangle([cx - w / 2, y - h, cx + w / 2, y], 24, fill=(214, 176, 160),
                        outline=INK, width=5)
    for i in range(3):
        yy = y - h + 34 + i * 56
        jline(d, [(cx - w / 2 + 24, yy), (cx + w / 2 - 24, yy + 8)], 3, (190, 148, 132), seed=7 + i)


def chair(d, cx, y, w=180, h=240):
    d.rectangle([cx - w / 2, y - h, cx + w / 2, y - h + 24], fill=(126, 96, 68))
    for lx in (cx - w / 2 + 14, cx + w / 2 - 14):
        jline(d, [(lx, y - h + 20), (lx, y)], 6)
    d.rectangle([cx - w / 2, y - h - 90, cx + w / 2, y - h - 60], fill=(126, 96, 68))
    jline(d, [(cx - w / 2, y - h - 90), (cx + w / 2, y - h - 90),
              (cx + w / 2, y - h + 20), (cx - w / 2, y - h + 20)], 5, close=True)


def drawer(d, x0, y0, w=420, h=260):
    for i in range(3):
        y = y0 + i * (h / 3)
        jline(d, [(x0, y), (x0 + w, y), (x0 + w, y + h / 3), (x0, y + h / 3)], 4, close=True)
        d.rounded_rectangle([x0 + w / 2 - 34, y + h / 6 - 8, x0 + w / 2 + 34, y + h / 6 + 8],
                            6, fill=(150, 118, 86))


def person(d, cx, feet_y, h=520, col=(64, 70, 82), back=True, side=True, head_r=None):
    """背影或侧影：头是一团，肩是一线，脚是一撇。"""
    hr = head_r or h * 0.11
    hy = feet_y - h + hr
    d.ellipse([cx - hr, hy - hr, cx + hr, hy + hr], fill=(58, 48, 42))
    neck = h * 0.16
    body_top = hy + hr * 0.9
    bw = h * 0.20
    pts = [(cx - bw * 0.55, body_top), (cx + bw * 0.55, body_top),
           (cx + bw, feet_y), (cx - bw, feet_y)]
    d.polygon(pts, fill=col)
    if side:
        d.ellipse([cx + bw * 0.5, body_top - h * 0.02, cx + bw * 0.5 + h * 0.06,
                   body_top + h * 0.14], fill=col)   # 一只手臂
    jline(d, [(cx - bw * 0.55, body_top), (cx + bw * 0.55, body_top),
              (cx + bw, feet_y), (cx - bw, feet_y)], 5, close=True, col=INK)


def child(d, cx, feet_y, h=300, col=(184, 132, 108)):
    hr = h * 0.16
    d.ellipse([cx - hr, feet_y - h - hr, cx + hr, feet_y - h + hr], fill=(58, 48, 42))
    d.polygon([(cx - h * 0.13, feet_y - h), (cx + h * 0.13, feet_y - h),
               (cx + h * 0.17, feet_y), (cx - h * 0.17, feet_y)], fill=col)


def lamp(d, cx, y, warm=True):
    jline(d, [(cx, y), (cx, y - 90)], 5)
    d.polygon([(cx - 40, y - 90), (cx + 40, y - 90), (cx + 30, y - 190), (cx - 30, y - 190)],
              fill=(236, 214, 176) if warm else (220, 214, 200))
    jline(d, [(cx - 40, y - 90), (cx + 40, y - 90), (cx + 30, y - 190), (cx - 30, y - 190)],
          4, close=True)


def glow(im, cx, cy, r=260):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i in range(9):
        rr = r - i * 22
        d.ellipse([cx - rr, cy - rr * 0.8, cx + rr, cy + rr * 0.8],
                  fill=(255, 214, 150, 10))
    soft(im, layer, 40)


def stain(d, x, y, w=90, h=46, col=(150, 118, 92)):
    d.ellipse([x, y, x + w, y + h], fill=col)


def caption(d, title, sub, lines, note=""):
    y0 = 1500
    jline(d, [(110, y0), (1218, y0 - 6)], 3, (160, 140, 116))
    f = None
    from PIL import ImageFont
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    fp = os.path.join(os.path.dirname(here), "assets", "LXGWWenKai-Regular.ttf")
    try:
        f = ImageFont.truetype(fp, 46)
        fs = ImageFont.truetype(fp, 30)
    except Exception:
        f = fs = None
    d.text((110, y0 + 24), title, font=f, fill=(48, 42, 36))
    d.text((1120, y0 + 34), sub, font=fs, fill=(120, 100, 82))
    yy = y0 + 92
    for ln in lines:
        d.text((110, yy), ln, font=fs, fill=(96, 84, 70))
        yy += 46
    if note:
        d.text((110, yy + 8), note, font=fs, fill=(150, 120, 96))


def seal(im):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([1130, 1600, 1218, 1688], 6, fill=(163, 72, 54))
    from PIL import ImageFont
    import os
    fp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                      "assets", "JFZSKSealScript_V3.ttf")
    try:
        f = ImageFont.truetype(fp, 40)
    except Exception:
        f = None
    d.text((1152, 1620), "澤", font=f, fill=(250, 243, 231))


def vignette(im):
    layer = Image.new("L", (W, H), 255)
    d = ImageDraw.Draw(layer)
    d.ellipse([-260, -220, W + 260, H + 220], fill=210)
    layer = layer.filter(ImageFilter.GaussianBlur(160))
    im.paste(Image.new("RGB", (W, H), (236, 228, 210)), (0, 0), Image.eval(layer, lambda v: 255 - v))
