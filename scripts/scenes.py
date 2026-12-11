# -*- coding: utf-8 -*-
"""弟子规 001–008 主图。用法：python3 scripts/scenes.py 001"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dzg_scene as S
from PIL import ImageDraw


def out(im, no):
    d = ImageDraw.Draw(im)
    S.vignette(im)
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     "docs", "img", f"lesson{no}.jpg")
    im.save(p, quality=92)


def s001():
    im = S.canvas(1); d = ImageDraw.Draw(im); S.room(d)
    S.window(d, x=740, y=360)
    S.table(d, 470, 1180, w=560)
    # 六枚石子排一列，末端一枚另放（那张单子）
    for i in range(6):
        cx = 250 + i * 82
        d.ellipse([cx - 34, 1120, cx + 34, 1188], fill=(186, 166, 134),
                  outline=(104, 90, 72), width=5)
        d.arc([cx - 20, 1140, cx + 20, 1170], 200, 340, fill=(140, 120, 96), width=3)
    d.ellipse([250 + 6 * 82 - 22, 1104, 250 + 6 * 82 + 22, 1148], fill=(163, 72, 54))
    S.child(d, 1010, 1520, h=430, col=(184, 132, 108))
    d.ellipse([0, 0, 0, 0])
    S.caption(d, "总　叙", "一", ["弟子规　圣人训　首孝弟　次谨信",
                              "泛爱众　而亲仁　有余力　则学文"], "六枚石子是六件事，末一枚红的是「学文」")
    S.seal(im); out(im, "001")


def s002():
    im = S.canvas(2); d = ImageDraw.Draw(im); S.room(d)
    S.window(d, x=120, y=380, w=380, h=420)
    # 门口：母亲侧影招手
    S.person(d, 1080, 1360, h=760, col=(126, 118, 106))
    d.ellipse([1080 + 70, 830, 1080 + 140, 900], fill=(126, 118, 106))
    S.child(d, 620, 1480, h=330)
    S.caption(d, "入则孝 · 一", "二", ["父母呼　应勿缓　父母命　行勿懒",
                                  "父母教　须敬听　父母责　须顺承"], "门口一声唤，屋里先抬头")
    S.seal(im); out(im, "002")


def s003():
    im = S.canvas(3); d = ImageDraw.Draw(im); S.room(d)
    S.quilt(d, 380, 1230)
    d.rounded_rectangle([880, 880, 1110, 1230], 26, fill=(214, 206, 186),
                        outline=(58, 48, 40), width=5)   # 席
    for i in range(5):
        d.line([(900, 930 + i * 58), (1090, 922 + i * 58)], fill=(180, 172, 152), width=3)
    d.polygon([(760, 1010), (860, 960), (900, 1180), (790, 1200)], fill=(228, 196, 148))
    S.caption(d, "入则孝 · 二", "三", ["冬则温　夏则凊　晨则省　昏则定",
                                  "出必告　反必面　居有常　业无变"], "一被一席，一寒一暑")
    S.seal(im); out(im, "003")


def s004():
    im = S.canvas(4); d = ImageDraw.Draw(im); S.room(d, floor_y=1240)
    S.drawer(d, 150, 720, w=470, h=330)
    d.rounded_rectangle([760, 900, 1060, 1120], 14, fill=(200, 164, 118),
                        outline=(58, 48, 40), width=5)   # 小匣
    d.line([(906, 900), (906, 990)], fill=(58, 48, 40), width=6)
    d.ellipse([896, 982, 916, 1002], fill=(163, 72, 54))
    S.child(d, 520, 1470, h=340, col=(150, 160, 120))
    S.caption(d, "入则孝 · 三", "四", ["事虽小　勿擅为　苟擅为　子道亏",
                                  "物虽小　勿私藏　苟私藏　亲心伤"], "抽屉与匣：各有其主")
    S.seal(im); out(im, "004")


def s005():
    im = S.canvas(5); d = ImageDraw.Draw(im); S.room(d)
    S.table(d, 560, 1180, w=520)
    S.cup(d, 470, 1180)
    S.cup(d, 640, 1180, r=20, col=(212, 206, 190))
    S.stain(d, 980, 1290, w=170, h=70)                    # 泥鞋印
    S.stain(d, 1040, 1240, w=120, h=52)
    S.child(d, 300, 1470, h=330)
    S.caption(d, "入则孝 · 四", "五", ["亲所好　力为具　亲所恶　谨为去",
                                  "身有伤　贻亲忧　德有伤　贻亲羞"], "一杯温水，一双泥鞋")
    S.seal(im); out(im, "005")


def s006():
    im = S.canvas(6); d = ImageDraw.Draw(im); S.room(d, floor_y=1290)
    S.person(d, 400, 1290, h=780, col=(110, 104, 96))
    S.child(d, 860, 1290, h=340, col=(176, 140, 112))
    d.line([(470, 1170), (760, 1170)], fill=(150, 130, 110), width=3)
    S.caption(d, "入则孝 · 五", "六", ["亲爱我　孝何难　亲憎我　孝方贤",
                                  "亲有过　谏使更　怡吾色　柔吾声"], "一大一小，面对面，声要低")
    S.seal(im); out(im, "006")


def s007():
    im = S.canvas(7); d = ImageDraw.Draw(im); S.room(d, floor_y=1300)
    S.lamp(d, 1040, 900)
    S.glow(im, 1040, 800)
    S.chair(d, 430, 1290, w=190, h=250)
    S.child(d, 300, 1290, h=300)
    S.table(d, 780, 1240, w=280, h=110)
    S.bowl(d, 780, 1220, r=30, col=(206, 190, 170))
    S.caption(d, "入则孝 · 六", "七", ["谏不入　悦复谏　号泣随　挞无怨",
                                  "亲有疾　药先尝　昼夜侍　不离床"], "灯下守着，碗里是药")
    S.seal(im); out(im, "007")


def s008():
    im = S.canvas(8); d = ImageDraw.Draw(im); S.room(d, floor_y=1280)
    S.chair(d, 420, 1280, w=210, h=260)
    S.table(d, 900, 1210, w=380, h=120)
    S.cup(d, 900, 1210, r=22)
    d.line([(1010, 1130), (1010, 1210)], fill=(58, 48, 40), width=5)   # 一双箸
    d.line([(1030, 1126), (1030, 1206)], fill=(58, 48, 40), width=5)
    S.caption(d, "入则孝 · 七", "八", ["丧三年　常悲咽　居处变　酒肉绝",
                                  "丧尽礼　祭尽诚　事死者　如事生"], "空椅一杯茶，一双箸还摆着")
    S.seal(im); out(im, "008")


def s009():
    im = S.canvas(9); d = ImageDraw.Draw(im); S.room(d, floor_y=1180)
    S.window(d, x=420, y=300, w=460, h=400)
    S.child(d, 470, 1500, h=470, col=(150, 164, 176))
    S.child(d, 840, 1500, h=390, col=(190, 150, 120))
    d.ellipse([610, 1330, 700, 1418], fill=(214, 178, 116), outline=(58, 48, 40), width=4)
    d.line([(618, 1374), (692, 1374)], fill=(58, 48, 40), width=3)
    S.caption(d, "出则弟 · 一", "九", ["兄道友　弟道恭　兄弟睦　孝在中",
                                  "财物轻　怨何生　言语忍　忿自泯"], "一个球分两半，一半也是整的")
    S.seal(im); out(im, "009")


def s010():
    im = S.canvas(10); d = ImageDraw.Draw(im); S.room(d, floor_y=1200)
    S.table(d, 700, 1120, w=620)
    for i, cx in enumerate((480, 700, 920)):
        S.bowl(d, cx, 1112, r=30, col=(206, 190, 168))
        d.line([(cx + 40, 1102), (cx + 92, 1082)], fill=(58, 48, 40), width=5)
    S.person(d, 300, 1200, h=560, col=(120, 112, 100))
    S.caption(d, "出则弟 · 二", "十", ["或饮食　或坐走　长者先　幼者后",
                                  "长呼人　即代叫　人不在　己即到"], "三副碗筷，先让最年长的人动筷")
    S.seal(im); out(im, "010")


def s011():
    im = S.canvas(11); d = ImageDraw.Draw(im); S.room(d, floor_y=1240)
    d.rectangle([0, 980, 1328, 1240], fill=(206, 186, 158))
    for i in range(5):
        d.line([(60 + i * 280, 990), (60 + i * 280, 1232)], fill=(180, 160, 132), width=3)
    S.person(d, 1010, 1240, h=740, col=(112, 106, 96))
    S.child(d, 520, 1330, h=400, col=(184, 132, 108))
    d.arc([430, 1080, 610, 1120], 200, 340, fill=(58, 48, 40), width=3)
    S.caption(d, "出则弟 · 三", "十一", ["称尊长　勿呼名　对尊长　勿见能",
                                     "路遇长　疾趋揖　长无言　退恭立"], "路上遇见，快两步、停一停")
    S.seal(im); out(im, "011")


def s012():
    im = S.canvas(12); d = ImageDraw.Draw(im); S.room(d, floor_y=1200)
    S.chair(d, 860, 1200, w=210, h=260)
    S.child(d, 480, 1200, h=430, col=(172, 160, 132))
    S.caption(d, "出则弟 · 四", "十二", ["骑下马　乘下车　过犹待　百步余",
                                      "长者立　幼勿坐　长者坐　命乃坐"], "长辈坐下了，孩子还站着")
    S.seal(im); out(im, "012")


def s013():
    im = S.canvas(13); d = ImageDraw.Draw(im); S.room(d, floor_y=1180)
    S.window(d, x=120, y=300, w=380, h=380)
    S.table(d, 700, 1090, w=450)
    S.person(d, 320, 1180, h=640, col=(116, 110, 100))
    S.child(d, 1030, 1180, h=360, col=(184, 140, 112))
    d.arc([380, 940, 560, 980], 190, 350, fill=(58, 48, 40), width=3)
    S.caption(d, "出则弟 · 五", "十三", ["尊长前　声要低　低不闻　却非宜",
                                     "进必趋　退必迟　问起对　视勿移"], "一个问，一个答；声低，眼看人")
    S.seal(im); out(im, "013")


def s014():
    im = S.canvas(14); d = ImageDraw.Draw(im); S.room(d, floor_y=1230)
    S.chair(d, 380, 1230, w=190, h=250)
    S.chair(d, 980, 1230, w=190, h=250)
    S.person(d, 300, 1230, h=520, col=(120, 112, 102))
    S.child(d, 1060, 1300, h=350, col=(186, 138, 110))
    for i in range(3):
        S.bowl(d, 620 + i * 60, 1200, r=22, col=(204, 188, 164))
    S.caption(d, "出则弟 · 六", "十四", ["事诸父　如事父　事诸兄　如事兄"],
              "把自家学的那一份敬，端到别人家的桌上")
    S.seal(im); out(im, "014")


if __name__ == "__main__":
    no = sys.argv[1] if len(sys.argv) > 1 else "001"
    {"001": s001, "002": s002, "003": s003, "004": s004,
     "005": s005, "006": s006, "007": s007, "008": s008,
     "009": s009, "010": s010, "011": s011, "012": s012,
     "013": s013, "014": s014}[no]()
    print("ok", no)
