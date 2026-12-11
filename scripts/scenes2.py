# -*- coding: utf-8 -*-
"""弟子规 015–023 主图（画法 v2）。用法：python3 scripts/scenes2.py 015"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dzg_scene2 as S
from PIL import Image, ImageDraw
import random


def out(im, no):
    d = ImageDraw.Draw(im)
    S.vignette(im)
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     "docs", "img", f"lesson{no}.jpg")
    im.save(p, quality=93)


def bed(im, d, cx, y, w=520, h=210):
    """木床：床板、被、枕、床脚。"""
    S.shadow_blob(im, cx, y + 12, w * 0.62, a=36)
    S.poly(im, d, [(cx - w / 2, y - h), (cx + w / 2, y - h),
                   (cx + w / 2 - 10, y), (cx - w / 2 + 10, y)], (150, 112, 76), S.INK, 5, seed=81)
    # 被
    S.poly(im, d, [(cx - w / 2 + 16, y - h + 16), (cx + w / 2 - 30, y - h + 12),
                   (cx + w / 2 - 44, y - 40), (cx - w / 2 + 30, y - 36)], (208, 176, 152), S.INK, 4, seed=82)
    for i in range(3):
        d.line([(cx - w * 0.36 + i * 10, y - h + 46 + i * 40),
                (cx + w * 0.32 - i * 8, y - h + 42 + i * 40)], fill=(184, 152, 130), width=3)
    # 枕
    S.poly(im, d, [(cx + w / 2 - 130, y - h - 34), (cx + w / 2 - 30, y - h - 44),
                   (cx + w / 2 - 24, y - h - 4), (cx + w / 2 - 122, y - h + 6)],
           (226, 206, 180), S.INK, 4, seed=83)


def hourglass(im, d, cx, y, h=170):
    S.shadow_blob(im, cx, y + 4, 60, a=18)
    S.ink(d, [(cx - 48, y - h), (cx + 48, y - h)], 7)
    S.ink(d, [(cx - 48, y - h), (cx, y - h / 2), (cx + 48, y - h)], 4, close=True)
    S.ink(d, [(cx - 48, y), (cx, y - h / 2), (cx + 48, y)], 4, close=True)
    S.poly(im, d, [(cx - 40, y - h + 10), (cx, y - h / 2 + 20), (cx + 40, y - h + 10)],
           (232, 214, 176), None, seed=84)
    S.poly(im, d, [(cx - 26, y - 30), (cx + 26, y - 30), (cx + 12, y - 6), (cx - 12, y - 6)],
           (226, 206, 164), None, seed=85)


def towel(im, d, x, y, w=150, h=210, col=(228, 222, 206)):
    S.ink(d, [(x, y - h + 26), (x + w, y - h + 20)], 8)
    S.poly(im, d, [(x + 6, y - h + 26), (x + w - 8, y - h + 20),
                   (x + w - 18, y), (x + w * 0.3, y + 8)], col, S.INK, 4, seed=86)
    for i in range(4):
        d.line([(x + 16 + i * 26, y - h + 40), (x + 10 + i * 26, y - 20)],
               fill=(206, 200, 184), width=3)


def glass(im, d, cx, y, h=90):
    S.poly(im, d, [(cx - 26, y - h), (cx + 26, y - h), (cx + 20, y), (cx - 20, y)],
           (206, 226, 224), S.INK, 4, seed=87, shadow=(cx, y + 6, 40))
    S.ink(d, [(cx - 34, y - h - 34), (cx - 26, y - h - 4)], 9, (220, 196, 120))


def plate(im, d, cx, y, r=86):
    S.shadow_blob(im, cx, y + 6, r * 1.1, a=22)
    d.ellipse([cx - r, y - r * 0.5, cx + r, y + r * 0.42], fill=(236, 230, 214))
    d.ellipse([cx - r, y - r * 0.5, cx + r, y + r * 0.42], outline=S.INK, width=4)
    d.ellipse([cx - r * 0.62, y - r * 0.3, cx + r * 0.62, y + r * 0.24],
              outline=(196, 188, 168), width=3)


def veg(im, d, cx, y, n=7, col=(112, 138, 84)):
    rr = random.Random(cx)
    for i in range(n):
        ex, ey = cx + rr.randint(-52, 52), y + rr.randint(-16, 12)
        d.ellipse([ex - 16, ey - 12, ex + 16, ey + 12], fill=col, outline=(72, 92, 56), width=3)


def paper_slip(im, d, x, y, w=140, h=190):
    S.poly(im, d, [(x, y), (x + w, y - 6), (x + w - 6, y + h), (x + 4, y + h + 4)],
           (246, 240, 224), (170, 150, 124), seed=88)
    for i in range(4):
        d.line([(x + 16, y + 30 + i * 34), (x + w - 18, y + 28 + i * 34)],
               fill=(150, 134, 112), width=2)


def s015():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1130)
    S.window(d, x=120, y=300, w=380, h=400)
    S._light(im, d, 1130, x=320)
    bed(im, d, 760, 1130, w=560, h=190)
    S.child(im, d, 700, 1120, h=300, cloth=(210, 186, 158))   # 坐在床沿
    hourglass(im, d, 1180, 1080, h=160)
    S.caption(d, "谨 · 一", "十五", ["朝起早　夜眠迟　老易至　惜此时",
                                  "晨必盥　兼漱口　便溺回　辄净手"], "窗先亮，沙先漏，人先起")
    S.seal(im); out(im, "015")


def s016():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1100)
    S.curtain(d, 60, 240, 1050)
    S.window(d, x=150, y=300, w=330, h=380)
    S.table(im, d, 720, 1040, w=620, h=170, depth=60)
    S.basin(im, d, 590, 946, r=88)
    S.cup(im, d, 820, 1002, r=24)
    glass(im, d, 912, 1000, h=92)
    towel(im, d, 1030, 1040, w=130, h=200)
    S.child(im, d, 300, 1500, h=430, cloth=(176, 150, 128))
    S.caption(d, "谨 · 二", "十六", ["冠必正　纽必结　袜与履　俱紧切",
                                  "置冠服　有定位　勿乱顿　致污秽"], "一盆水、一块巾、一只杯")
    S.seal(im); out(im, "016")


def s017():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1140)
    S.rack(im, d, 760, 1010, w=420, h=460)
    # 挂在桁上的衣
    S.poly(im, d, [(600, 620), (900, 610), (930, 940), (590, 950)], (128, 144, 160), S.INK, 5, seed=91)
    for i in range(3):
        S.ink(d, [(660 + i * 60, 640), (650 + i * 64, 930)], 2, (96, 110, 126), seed=92 + i)
    S.hat(im, d, 1130, 760, r=70)
    S.shoes(im, d, 190, 1110, n=2)
    S.caption(d, "谨 · 三", "十七", ["衣贵洁　不贵华　上循分　下称家",
                                  "对饮食　勿拣择　食适可　勿过则"], "一桁、一帽、一双鞋，各有各的位置")
    S.seal(im); out(im, "017")


def s018():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1130)
    S.chest(im, d, 120, 760, w=470, h=340)
    S.chest_small(im, d, 960, 940, w=230, h=160)
    S.hat(im, d, 640, 860, r=62)
    S.shoes(im, d, 980, 1110, n=1)
    S.child(im, d, 780, 1500, h=460, cloth=(150, 160, 138))
    S.caption(d, "谨 · 四", "十八", ["年方少　勿饮酒　饮酒醉　最为丑",
                                  "步从容　立端正　揖深圆　拜恭敬"], "匣有盖，物有家，人才不乱")
    S.seal(im); out(im, "018")


def s019():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1150)
    S.window(d, x=860, y=320, w=340, h=380)
    # 叠好的三件素衣
    for i in range(3):
        y = 1080 - i * 96
        S.poly(im, d, [(300, y), (620, y - 8), (620, y - 76), (300, y - 68)],
               (206, 200, 184) if i % 2 else (176, 168, 152), S.INK, 4,
               seed=95 + i, shadow=(460, y + 8, 180))
    paper_slip(im, d, 760, 900)
    # 针线
    d.line([(900, 1030), (1010, 1006)], fill=S.INK, width=3)
    d.ellipse([1010, 1000, 1024, 1014], outline=S.INK, width=3)
    S.caption(d, "谨 · 五", "十九", ["勿践阈　勿跛倚　勿箕踞　勿摇髀",
                                  "缓揭帘　勿有声　宽转弯　勿触棱"], "三件素衣，一处补线")
    S.seal(im); out(im, "019")


def s020():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    S.window(d, x=880, y=300, w=300, h=340)
    S.table(im, d, 620, 1040, w=680, h=180, depth=64)
    plate(im, d, 470, 1000, r=92); veg(im, d, 470, 990)
    plate(im, d, 690, 1000, r=78)
    for i, cx in enumerate((380, 560, 760)):
        S.bowl(im, d, cx, 1020, r=32)
        d.line([(cx + 44, 1012), (cx + 96, 992)], fill=S.INK, width=5)
    S.child(im, d, 1040, 1500, h=430, cloth=(190, 150, 120))
    S.caption(d, "谨 · 六", "二十", ["执虚器　如执盈　入虚室　如有人",
                                  "事勿忙　忙多错　勿畏难　勿轻略"], "菜不多，饭不剩，手要稳")
    S.seal(im); out(im, "020")


def s021():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    S.lamp(im, d, 1180, 1040, h=150)
    S.table(im, d, 760, 1040, w=420, h=170)
    S.kettle(im, d, 690, 1016, r=44)
    S.cup(im, d, 840, 1010, r=22)
    S.cup(im, d, 900, 1016, r=22)
    S.child(im, d, 360, 1500, h=450, cloth=(170, 160, 140))
    # 摆手：一道弧＋一只小手
    d.polygon([(250, 1230), (330, 1190), (345, 1224), (262, 1264)], fill=(186, 150, 124))
    S.ink(d, [(250, 1230), (330, 1190), (345, 1224), (262, 1264)], 3, close=True, seed=99)
    S.caption(d, "谨 · 七", "二十一", ["斗闹场　绝勿近　邪僻事　绝勿问",
                                     "将入门　问孰存　将上堂　声必扬"], "壶在桌上，手不伸过去")
    S.seal(im); out(im, "021")


def s022():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    S.rug(im, d, 760, 1400, w=560, h=150)
    S.person(im, d, 420, 1340, h=700, cloth=(112, 122, 134), back=False)
    S.child(im, d, 940, 1340, h=470, cloth=(186, 146, 118))
    # 拱手：孩子双手抱在胸前
    d.arc([880, 1130, 1010, 1210], 180, 360, fill=(196, 158, 132), width=18)
    S.caption(d, "谨 · 八", "二十二", ["人问谁　对以名　吾与我　不分明",
                                     "用人物　须明求　倘不问　即为偷"], "站直，手抱圆，话说全")
    S.seal(im); out(im, "022")


def s023():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1100)
    S.door(im, d, 120, 220, w=520, h=880)
    S.threshold(im, d, 80, 640, 1100)
    S.child(im, d, 900, 1420, h=460, cloth=(150, 166, 176))
    # 抬起的一只脚，跨过门槛
    S.ink(d, [(980, 1360), (1060, 1260), (1100, 1160)], 16, (72, 66, 56), seed=101)
    S.caption(d, "谨 · 九", "二十三", ["借人物　及时还　后有急　借不难"],
              "门槛不踩，欠的必还——一章收在这两步")
    S.seal(im); out(im, "023")



# ---------------------------------------------------------------- 信章新物
def letter(im, d, cx, cy, w=170, h=110, col=(240, 234, 218)):
    """一封已封好的信：信封＋封口折线＋一枚小印。"""
    S.shadow_blob(im, cx, cy + h * 0.55, w * 0.6, a=26)
    pts = [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2),
           (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)]
    S.poly(im, d, pts, col, S.INK, 3, seed=401)
    S.ink(d, [(cx - w / 2 + 6, cy - h / 2 + 6), (cx, cy + 4), (cx + w / 2 - 6, cy - h / 2 + 6)],
          3, (120, 108, 92), seed=402)
    d.rectangle([cx + w * 0.18, cy - h * 0.04, cx + w * 0.34, cy + h * 0.12], fill=(176, 92, 72))
    S.ink(d, [(cx + w * 0.18, cy - h * 0.04), (cx + w * 0.34, cy + h * 0.12)], 2, S.INK, seed=403)


def inkstone(im, d, cx, y, r=44):
    """砚台＋一支搁着的笔。"""
    S.shadow_blob(im, cx, y + 8, r * 1.2, a=22)
    d.ellipse([cx - r, y - r * 0.42, cx + r, y + r * 0.42], fill=(74, 78, 80))
    d.ellipse([cx - r * 0.72, y - r * 0.28, cx + r * 0.72, y + r * 0.26], fill=(52, 54, 56))
    S.ink(d, [(cx - r, y - r * 0.42), (cx + r, y + r * 0.42)], 3, S.INK, seed=411)
    # 笔：杆＋笔头
    d.line([(cx + r * 0.2, y - 6), (cx + r * 1.6, y - 40)], fill=(146, 110, 74), width=6)
    d.polygon([(cx + r * 1.6, y - 40), (cx + r * 1.9, y - 52), (cx + r * 1.72, y - 30)], fill=(58, 50, 44))


def book_open(im, d, cx, y, w=300, h=86):
    """摊开的书：两页带弧，压一道书脊。"""
    S.shadow_blob(im, cx, y + h * 0.6, w * 0.62, a=22)
    left = [(cx - w / 2, y - h * 0.5), (cx - 8, y - h * 0.5 - 6), (cx - 8, y + h * 0.5), (cx - w / 2, y + h * 0.5 - 4)]
    right = [(cx + 8, y - h * 0.5 - 6), (cx + w / 2, y - h * 0.5), (cx + w / 2, y + h * 0.5 - 4), (cx + 8, y + h * 0.5)]
    S.poly(im, d, left, (244, 238, 222), S.INK, 3, seed=421)
    S.poly(im, d, right, (246, 240, 226), S.INK, 3, seed=422)
    for i in range(6):
        yy = y - h * 0.3 + i * h * 0.12
        S.ink(d, [(cx - w * 0.28, yy), (cx - w * 0.12, yy - 2)], 2, (150, 138, 120), seed=423 + i, amp=1)
        S.ink(d, [(cx + w * 0.10, yy), (cx + w * 0.30, yy - 2)], 2, (150, 138, 120), seed=431 + i, amp=1)


def scroll_on_wall(im, d, cx, cy, w=320, h=400):
    """墙上一幅立轴：天头、地头、画心（假字，不写正文）。"""
    d.rectangle([cx - w / 2 - 12, cy - h / 2, cx + w / 2 + 12, cy + h / 2], fill=(214, 200, 172))
    S.ink(d, [(cx - w / 2 - 12, cy - h / 2), (cx + w / 2 + 12, cy - h / 2)], 4, S.INK, seed=441)
    d.rectangle([cx - w / 2, cy - h / 2 + 26, cx + w / 2, cy + h / 2 - 26], fill=(240, 233, 214))
    rr = random.Random(443)
    for col in range(3):
        for row in range(7):
            x = cx - w * 0.28 + col * w * 0.28
            y = cy - h * 0.30 + row * h * 0.10
            d.line([(x, y - 8), (x + rr.uniform(-1, 1), y + 8)], fill=(58, 50, 44), width=4)
            d.line([(x - 5, y + 3), (x + 5, y + 6)], fill=(58, 50, 44), width=2)
    # 轴头
    for yy in (cy - h / 2 - 6, cy + h / 2 + 6):
        d.rectangle([cx - w / 2 - 22, yy - 10, cx + w / 2 + 22, yy + 10], fill=(140, 104, 70))


def broom(im, d, x, feet_y, h=300):
    """扫帚：杆、扎绳、鬃。"""
    top = (x + 22, feet_y - h)
    bot = (x - 10, feet_y - 40)
    d.line([top, bot], fill=(150, 116, 78), width=8)
    S.ink(d, [(x - 8, feet_y - 60), (x - 30, feet_y - 6), (x + 18, feet_y - 4), (x + 6, feet_y - 58)],
          5, (168, 140, 96), close=True, seed=451)
    rr = random.Random(452)
    for i in range(9):
        xx = x - 26 + i * 5
        d.line([(xx, feet_y - 12), (xx + rr.uniform(-4, 4), feet_y + 14)], fill=(176, 148, 104), width=2)
    S.ink(d, [(x - 4, feet_y - 74), (x + 8, feet_y - 74)], 4, (110, 84, 56), seed=453)


def shards(im, d, cx, cy, n=9, seed=461):
    """碎瓷：一片一片的弧角，带釉光。"""
    rr = random.Random(seed)
    for i in range(n):
        x = cx + rr.uniform(-150, 150); y = cy + rr.uniform(-46, 46)
        w = rr.uniform(16, 40); h = rr.uniform(10, 26)
        pts = [(x, y), (x + w, y - h * 0.4), (x + w * 0.8, y + h), (x - w * 0.3, y + h * 0.8)]
        S.poly(im, d, pts, (238, 232, 216), (120, 108, 96), 2, seed=462 + i)
        d.line([(x + 3, y + 2), (x + w * 0.6, y + h * 0.4)], fill=(250, 246, 234), width=2)


def s024():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    S.table(im, d, 760, 1010, w=520, h=150)
    letter(im, d, 690, 918, w=140, h=80)
    inkstone(im, d, 900, 962, r=40)
    S.child(im, d, 300, 1490, h=500, cloth=(150, 160, 138))
    S.caption(d, "信 · 一", "二十四", ["凡出言　信为先　诈与妄　奚可焉",
                                     "话说多　不如少　惟其是　勿佞巧"], "一封写好的信，压在砚台边")
    S.seal(im); out(im, "024")


def s025():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1100)
    S.table(im, d, 700, 1150, w=470, h=120)
    S.cup(im, d, 640, 1128, r=22)
    S.cup(im, d, 760, 1132, r=22)
    S.child(im, d, 460, 1470, h=410, cloth=(176, 132, 104))
    S.child(im, d, 960, 1470, h=410, cloth=(120, 136, 156))
    S.ink(d, [(560, 1240), (620, 1236), (640, 1218)], 3, (120, 106, 90), seed=471)
    S.caption(d, "信 · 二", "二十五", ["奸巧语　秽污词　市井气　切戒之",
                                     "见未真　勿轻言　知未的　勿轻传"], "两只杯，话说到点子上")
    S.seal(im); out(im, "025")


def s026():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1110)
    S.window(d, 780, 300, 360, 400)
    S.child(im, d, 820, 1470, h=430, cloth=(150, 166, 176), seed=73)
    S.ink(d, [(748, 1268), (716, 1206)], 13, (150, 166, 176), seed=481)
    d.ellipse([700, 1196, 730, 1218], fill=(198, 162, 136))
    paper_slip(im, d, 664, 1116, w=86, h=116)
    S.child(im, d, 380, 1460, h=380, cloth=(170, 160, 140), seed=74)
    S.caption(d, "信 · 三", "二十六", ["事非宜　勿轻诺　苟轻诺　进退错",
                                     "凡道字　重且舒　勿急疾　勿模糊"], "一张没核实的纸，先别递出去")
    S.seal(im); out(im, "026")


def s027():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    S.person(im, d, 1010, 1460, h=650, cloth=(112, 122, 134), back=False)
    S.chest_small(im, d, 1040, 1030, w=150, h=110)
    S.child(im, d, 420, 1470, h=430, cloth=(176, 132, 104))
    S.ink(d, [(500, 1230), (560, 1180), (600, 1140)], 13, (176, 132, 104), seed=482)
    d.ellipse([590, 1126, 626, 1156], fill=(198, 162, 136))
    S.caption(d, "信 · 四", "二十七", ["彼说长　此说短　不关己　莫闲管",
                                     "见人善　即思齐　纵去远　以渐跻"], "递来的东西，先看清是什么")
    S.seal(im); out(im, "027")


def s028():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1100)
    S.table(im, d, 760, 1050, w=500, h=140)
    book_open(im, d, 730, 966, w=330, h=90)
    S.child(im, d, 430, 1460, h=430, cloth=(150, 160, 138))
    S.person(im, d, 1090, 1460, h=620, cloth=(92, 108, 124), back=True, arm="side")
    S.caption(d, "信 · 五", "二十八", ["见人恶　即内省　有则改　无加警",
                                     "唯德学　唯才艺　不如人　当自砺"], "一册摊开的书，两个人")
    S.seal(im); out(im, "028")


def s029():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1090)
    S.person(im, d, 250, 1450, h=610, cloth=(104, 96, 84), back=True)
    S.person(im, d, 520, 1450, h=590, cloth=(124, 112, 96), back=True)
    S.child(im, d, 1010, 1470, h=450, cloth=(150, 166, 176), seed=76)
    S.caption(d, "信 · 六", "二十九", ["若衣服　若饮食　不如人　勿生戚",
                                     "闻过怒　闻誉乐　损友来　益友却"], "两个说闲话的，一个走开的")
    S.seal(im); out(im, "029")


def s030():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    scroll_on_wall(im, d, 780, 480, w=300, h=400)
    S.child(im, d, 560, 1480, h=440, cloth=(176, 132, 104))
    S.caption(d, "信 · 七", "三十", ["闻誉恐　闻过欣　直谅士　渐相亲",
                                   "无心非　名为错　有心非　名为恶"], "墙上一幅字，孩子仰头看")
    S.seal(im); out(im, "030")


def s031():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1100)
    S.stool(im, d, 1000, 1290, w=150, h=110)
    shards(im, d, 760, 1300)
    S.child(im, d, 470, 1470, h=440, cloth=(150, 160, 138))
    broom(im, d, 600, 1470, h=300)
    S.caption(d, "信 · 八", "三十一", ["过能改　归于无　倘掩饰　增一辜"],
              "碎了一只碗，扫干净就过去了——信章收在这里")
    S.seal(im); out(im, "031")



# ---------------------------------------------------------------- 泛爱众新物
def umbrella(im, d, cx, cy, r=260, col=(150, 166, 176)):
    """一把撑开的伞：伞面、伞骨、伞柄。"""
    d.pieslice([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], 180, 360, fill=col)
    S.ink(d, [(cx - r, cy), (cx, cy - r * 0.55), (cx + r, cy)], 5, S.INK, seed=501)
    for i in range(-3, 4):
        S.ink(d, [(cx, cy - r * 0.55), (cx + i * r / 3.2, cy)], 2, (110, 124, 136), seed=502 + i, amp=1)
    d.line([(cx, cy), (cx, cy + r * 0.62)], fill=(120, 92, 62), width=8)
    d.arc([cx - 26, cy + r * 0.52, cx - 2, cy + r * 0.72], 0, 180, fill=(120, 92, 62), width=6)


def qin(im, d, cx, y, w=420):
    """琴：一块长板、七弦、两个岳山。"""
    S.shadow_blob(im, cx, y + 14, w * 0.5, a=22)
    pts = [(cx - w / 2, y - 26), (cx + w / 2, y - 30), (cx + w / 2 + 10, y + 10), (cx - w / 2 + 10, y + 10)]
    S.poly(im, d, pts, (120, 88, 56), S.INK, 4, seed=511)
    for i in range(7):
        yy = y - 22 + i * 4
        d.line([(cx - w / 2 + 14, yy), (cx + w / 2 - 6, yy - 2)], fill=(222, 206, 178), width=2)
    for xx in (cx - w * 0.34, cx + w * 0.30):
        d.line([(xx, y - 30), (xx, y - 8)], fill=(88, 62, 40), width=5)


def basket(im, d, cx, y, w=180, h=120):
    """一只提篮：篮身、提梁、编纹。"""
    S.shadow_blob(im, cx, y + h * 0.5, w * 0.6, a=24)
    body = [(cx - w / 2, y - h / 2), (cx + w / 2, y - h / 2),
            (cx + w / 2 - 18, y + h / 2), (cx - w / 2 + 18, y + h / 2)]
    S.poly(im, d, body, (196, 158, 106), S.INK, 4, seed=521)
    for i in range(5):
        yy = y - h / 2 + (i + 1) * h / 6
        S.ink(d, [(cx - w / 2 + 8, yy), (cx + w / 2 - 8, yy - 2)], 2, (150, 116, 78), seed=522 + i, amp=1)
    d.arc([cx - w / 2, y - h / 2 - 70, cx + w / 2, y - h / 2 + 40], 180, 360, fill=(150, 116, 78), width=7)


def palm(im, d, cx, cy, r=18):
    d.ellipse([cx - r, cy - r * 0.8, cx + r, cy + r * 0.8], fill=(198, 162, 136))


def s032():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1140)
    umbrella(im, d, 660, 740, r=310, col=(150, 170, 154))
    d.line([(660, 1000), (660, 1215)], fill=(120, 92, 62), width=8)
    palm(im, d, 668, 1212, 15)
    S.child(im, d, 540, 1480, h=470, cloth=(176, 132, 104), seed=81)
    S.child(im, d, 790, 1480, h=470, cloth=(120, 136, 156), seed=82)
    S.caption(d, "泛爱众 · 一", "三十二", ["凡是人　皆须爱　天同覆　地同载",
                                       "行高者　名自高　人所重　非貌高"], "一把伞，两个孩子")
    S.seal(im); out(im, "032")


def s033():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1110)
    S.table(im, d, 720, 1040, w=540, h=150)
    qin(im, d, 720, 960, w=430)
    S.child(im, d, 420, 1470, h=450, cloth=(150, 160, 138))
    S.ink(d, [(520, 1210), (620, 1160), (660, 1020)], 12, (150, 160, 138), seed=541)
    palm(im, d, 668, 1012, 17)
    S.caption(d, "泛爱众 · 二", "三十三", ["才大者　望自大　人所服　非言大",
                                       "己有能　勿自私　人所能　勿轻訾"], "琴在桌上，手在弦上")
    S.seal(im); out(im, "033")


def s034():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    S.door(im, d, 90, 260, w=420, h=820)
    S.table(im, d, 880, 1020, w=380, h=140)
    S.cup(im, d, 830, 962, r=24)
    S.cup(im, d, 930, 962, r=24)
    S.child(im, d, 640, 1470, h=450, cloth=(176, 132, 104))
    S.ink(d, [(660, 1150), (760, 1080)], 12, (176, 132, 104), seed=551)
    palm(im, d, 772, 1072, 16)
    S.caption(d, "泛爱众 · 三", "三十四", ["勿谄富　勿骄贫　勿厌故　勿喜新",
                                       "人不闲　勿事搅　人不安　勿话扰"], "门口来客，两只杯一个手势")
    S.seal(im); out(im, "034")


def s035():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    S.table(im, d, 760, 1060, w=440, h=140)
    paper_slip(im, d, 700, 940, w=170, h=120)
    S.child(im, d, 460, 1470, h=450, cloth=(150, 166, 176))
    S.child(im, d, 1000, 1470, h=450, cloth=(176, 132, 104), seed=84)
    S.ink(d, [(560, 1180), (650, 1090)], 11, (150, 166, 176), seed=561)
    palm(im, d, 660, 1082, 16)
    S.caption(d, "泛爱众 · 四", "三十五", ["人有短　切莫揭　人有私　切莫说",
                                       "道人善　即是善　人知之　愈思勉"], "一张纸，两个人的手都没伸过去")
    S.seal(im); out(im, "035")


def s036():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1110)
    S.person(im, d, 560, 1470, h=600, cloth=(104, 96, 84), back=False)
    S.person(im, d, 900, 1470, h=580, cloth=(124, 112, 96), back=True)
    S.caption(d, "泛爱众 · 五", "三十六", ["扬人恶　即是恶　疾之甚　祸且作",
                                       "善相劝　德皆建　过不规　道两亏"], "两把凳子，说话要私下说")
    S.seal(im); out(im, "036")


def s037():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    S.table(im, d, 760, 1050, w=520, h=150)
    plate(im, d, 640, 962, r=80)
    plate(im, d, 880, 962, r=80)
    veg(im, d, 640, 946, n=5, col=(176, 118, 72))
    veg(im, d, 880, 950, n=7, col=(186, 132, 84))
    S.child(im, d, 430, 1470, h=450, cloth=(150, 160, 138))
    S.caption(d, "泛爱众 · 六", "三十七", ["凡取与　贵分晓　与宜多　取宜少",
                                       "将加人　先问己　己不欲　即速已"], "两盘果子，多的一盘推给客人")
    S.seal(im); out(im, "037")


def s038():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    S.person(im, d, 900, 1460, h=620, cloth=(112, 122, 134), back=False)
    basket(im, d, 720, 1120, w=180, h=110)
    S.child(im, d, 480, 1470, h=450, cloth=(176, 132, 104))
    S.ink(d, [(560, 1180), (660, 1140)], 12, (176, 132, 104), seed=571)
    palm(im, d, 672, 1136, 16)
    S.caption(d, "泛爱众 · 七", "三十八", ["恩欲报　怨欲忘　报怨短　报恩长",
                                       "待婢仆　身贵端　虽贵端　慈而宽"], "一篮东西，双手接过来")
    S.seal(im); out(im, "038")


def s039():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1110)
    S.table(im, d, 760, 1180, w=460, h=110)
    S.cup(im, d, 700, 1150, r=20)
    S.cup(im, d, 820, 1150, r=20)
    S.person(im, d, 500, 1460, h=600, cloth=(104, 96, 84), back=False)
    S.person(im, d, 1000, 1460, h=600, cloth=(124, 112, 96), back=True)
    S.caption(d, "泛爱众 · 八", "三十九", ["势服人　心不然　理服人　方无言"],
              "两个人平坐，一杯水各自喝完——势章收在理上")
    S.seal(im); out(im, "039")



# ---------------------------------------------------------------- 末章新物
def book_stack(im, d, cx, y, n=5, w=210):
    """一摞书：错落叠起，脊上两道线。"""
    S.shadow_blob(im, cx, y + 10, w * 0.6, a=24)
    yy = y
    rr = random.Random(601)
    for i in range(n):
        ww = w - i * 14
        hh = 22
        pts = [(cx - ww / 2, yy - hh), (cx + ww / 2, yy - hh),
               (cx + ww / 2, yy), (cx - ww / 2, yy)]
        S.poly(im, d, pts, (206, 190, 160) if i % 2 else (188, 168, 138), S.INK, 3, seed=602 + i)
        S.ink(d, [(cx - ww / 2 + 6, yy - hh / 2), (cx + ww / 2 - 6, yy - hh / 2)], 2, (140, 120, 96), seed=611 + i, amp=1)
        yy -= hh + 2


def shelf(im, d, cx, y, w=520, h=620, rows=4):
    """书架：两立柱、四层板，每层立几册书。"""
    x0, x1 = cx - w // 2, cx + w // 2
    S.shadow_blob(im, cx, y + 10, w * 0.55, a=26)
    for xx in (x0, x1):
        d.rectangle([xx - 12, y - h, xx + 12, y], fill=(146, 110, 74))
        S.ink(d, [(xx - 12, y - h), (xx - 12, y)], 3, S.INK, seed=621)
    rr = random.Random(622)
    for r in range(rows):
        yy = y - h + (r + 1) * h / rows
        d.rectangle([x0, yy - 14, x1, yy], fill=(176, 137, 96))
        S.ink(d, [(x0, yy), (x1, yy)], 3, S.INK, seed=623 + r)
        xx = x0 + 26
        while xx < x1 - 40:
            bw = rr.uniform(22, 44)
            bh = rr.uniform(80, 110)
            col = (rr.choice([(176, 132, 104), (150, 160, 138), (120, 136, 156), (206, 190, 160)]))
            d.rectangle([xx, yy - 14 - bh, xx + bw, yy - 14], fill=col)
            S.ink(d, [(xx, yy - 14 - bh), (xx + bw, yy - 14 - bh), (xx + bw, yy - 14), (xx, yy - 14)], 2, S.INK, seed=631 + int(xx), close=True)
            xx += bw + 6


def notebook(im, d, cx, y, w=180, h=120):
    """摊开的小札记本。"""
    S.shadow_blob(im, cx, y + h * 0.55, w * 0.55, a=20)
    left = [(cx - w / 2, y - h / 2), (cx - 4, y - h / 2 - 5), (cx - 4, y + h / 2), (cx - w / 2, y + h / 2 - 4)]
    right = [(cx + 4, y - h / 2 - 5), (cx + w / 2, y - h / 2), (cx + w / 2, y + h / 2 - 4), (cx + 4, y + h / 2)]
    S.poly(im, d, left, (242, 236, 218), S.INK, 3, seed=641)
    S.poly(im, d, right, (246, 240, 224), S.INK, 3, seed=642)
    for i in range(4):
        yy = y - h * 0.28 + i * h * 0.16
        S.ink(d, [(cx - w * 0.36, yy), (cx - w * 0.12, yy - 2)], 2, (146, 132, 112), seed=643 + i, amp=1)


def s040():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    S.child(im, d, 520, 1470, h=450, cloth=(176, 132, 104), seed=91)
    S.child(im, d, 700, 1470, h=450, cloth=(120, 136, 156), seed=92)
    S.child(im, d, 1030, 1470, h=450, cloth=(150, 160, 138), seed=93)
    S.caption(d, "亲仁 · 一", "四十", ["同是人　类不齐　流俗众　仁者希",
                                   "果仁者　人多畏　言不讳　色不媚"], "三个人，一个站得远些")
    S.seal(im); out(im, "040")


def s041():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    S.child(im, d, 600, 1470, h=460, cloth=(176, 132, 104), seed=94)
    S.child(im, d, 780, 1470, h=460, cloth=(150, 166, 176), seed=95)
    S.ink(d, [(660, 1330), (720, 1330)], 8, (150, 160, 138), seed=651)
    S.caption(d, "亲仁 · 二", "四十一", ["能亲仁　无限好　德日进　过日少",
                                     "不亲仁　无限害　小人进　百事坏"], "并肩站一会儿，胜过十句劝")
    S.seal(im); out(im, "041")


def s042():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    S.table(im, d, 780, 1040, w=520, h=150)
    book_stack(im, d, 840, 962, n=5, w=210)
    S.child(im, d, 420, 1470, h=450, cloth=(150, 160, 138))
    broom(im, d, 1010, 1460, h=280)
    S.caption(d, "余力学文 · 一", "四十二", ["不力行　但学文　长浮华　成何人",
                                       "但力行　不学文　任己见　昧理真"], "一摞书，一把扫帚")
    S.seal(im); out(im, "042")


def s043():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1110)
    S.table(im, d, 740, 1080, w=520, h=150)
    book_open(im, d, 740, 985, w=340, h=96)
    S.child(im, d, 430, 1470, h=450, cloth=(176, 132, 104))
    S.caption(d, "余力学文 · 二", "四十三", ["读书法　有三到　心眼口　信皆要",
                                       "方读此　勿慕彼　此未终　彼勿起"], "桌上只有一本书")
    S.seal(im); out(im, "043")


def s044():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1110)
    S.table(im, d, 760, 1050, w=520, h=150)
    book_open(im, d, 700, 955, w=300, h=90)
    notebook(im, d, 920, 985, w=150, h=100)
    inkstone(im, d, 760, 1000, r=30)
    S.child(im, d, 440, 1470, h=450, cloth=(150, 166, 176))
    S.caption(d, "余力学文 · 三", "四十四", ["宽为限　紧用功　工夫到　滞塞通",
                                       "心有疑　随札记　就人问　求确义"], "一本书，一本札记，一个问题")
    S.seal(im); out(im, "044")


def s045():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    S.table(im, d, 760, 1060, w=560, h=150)
    book_stack(im, d, 640, 995, n=3, w=170)
    inkstone(im, d, 860, 992, r=32)
    S.child(im, d, 430, 1470, h=450, cloth=(176, 132, 104))
    S.caption(d, "余力学文 · 四", "四十五", ["房室清　墙壁净　几案洁　笔砚正",
                                       "墨磨偏　心不端　字不敬　心先病"], "案上三样，各在其位")
    S.seal(im); out(im, "045")


def s046():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1140)
    shelf(im, d, 700, 1140, w=560, h=640, rows=4)
    S.child(im, d, 300, 1490, h=440, cloth=(120, 136, 156))
    S.caption(d, "余力学文 · 五", "四十六", ["列典籍　有定处　读看毕　还原处",
                                       "虽有急　卷束齐　有缺坏　就补之"], "书有定处，人有定心")
    S.seal(im); out(im, "046")


def s047():
    im = S.canvas(); d = ImageDraw.Draw(im); S.room(im, d, floor_y=1120)
    scroll_on_wall(im, d, 780, 470, w=300, h=400)
    S.table(im, d, 780, 1080, w=460, h=140)
    book_open(im, d, 760, 980, w=280, h=86)
    S.child(im, d, 480, 1490, h=450, cloth=(150, 160, 138))
    S.caption(d, "余力学文 · 六", "四十七", ["非圣书　屏勿视　蔽聪明　坏心志",
                                       "勿自暴　勿自弃　圣与贤　可驯致"], "全卷收在「可驯致」三字上")
    S.seal(im); out(im, "047")


if __name__ == "__main__":
    no = sys.argv[1]
    {"015": s015, "016": s016, "017": s017, "018": s018, "019": s019,
     "020": s020, "021": s021, "022": s022, "023": s023,
     "024": s024, "025": s025, "026": s026, "027": s027,
     "028": s028, "029": s029, "030": s030, "031": s031,
     "032": s032, "033": s033, "034": s034, "035": s035,
     "036": s036, "037": s037, "038": s038, "039": s039,
     "040": s040, "041": s041, "042": s042, "043": s043,
     "044": s044, "045": s045, "046": s046, "047": s047}[no]()
    print("ok", no)
