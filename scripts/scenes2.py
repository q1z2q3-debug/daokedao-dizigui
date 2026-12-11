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


if __name__ == "__main__":
    no = sys.argv[1]
    {"015": s015, "016": s016, "017": s017, "018": s018, "019": s019,
     "020": s020, "021": s021, "022": s022, "023": s023}[no]()
    print("ok", no)
