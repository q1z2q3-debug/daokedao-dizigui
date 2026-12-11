# -*- coding: utf-8 -*-
"""生成 docs/fulu.html：附册 · 分寸与边界（四则旧礼的今日读法）。可重复运行。

体例：不删原文，不复述旧礼，只把「当时的处境」「今日不可再用处」「可取的用心」
三层摆明白；凡涉体罚、居丧、主仆、强服，页上直说今日怎么读。
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "docs", "fulu.html")

ITEMS = [
    dict(
        h="jiao", no="01", lesson="007", link="入则孝·六",
        src="号泣随，挞无怨。", title="挞无怨",
        then="古代家法里，孩子劝父母劝到父母动怒、挨了打，仍不许有怨言。这是当时「孝」的极处，写在书上是要立一个「劝到极处」的样子。",
        now="今日不可再用。「挞」是体罚，体罚不是管教；孩子挨了打还要「无怨」，等于教他把委屈咽回去。这一条在今天的家里不能照做，也不该拿来劝孩子忍。",
        keep="可取的是那份「不放弃」。劝不动，换个时候再说；说不动，把话说到流泪，也不是为了赢，是为了让对方听见。今日读法是：劝的诚意留下，挨打这一层拿掉。",
        read="孩子该知道：话说重了，妈妈会生气，但生气不等于可以打人；你可以哭，可以说「我不舒服」，不用忍着。",
    ),
    dict(
        h="sang", no="02", lesson="008", link="入则孝·七",
        src="丧三年，常悲咽。居处变，酒肉绝。", title="丧三年",
        then="古礼居丧三年：住处从简、不饮酒食肉、常怀悲戚。那是农业社会里守孝的样子，三年不是修辞，是真的三年。",
        now="今日不必照行。三年不做事、断绝饮食，今天既做不到，也不必做。孩子更不该被要求「悲伤要悲伤够久」，那会把哀伤变成表演。",
        keep="可取的是「记得」。一个人走了，家里留一个位置给他：一张照片、一顿他爱吃的饭、一句「他以前怎样」。哀伤有它自己的长短，不必按礼数计量。",
        read="孩子该知道：想念一个人，可以哭，也可以笑；不用装得很伤心，也不用装作没事。",
    ),
    dict(
        h="bi", no="03", lesson="038", link="泛爱众·七",
        src="待婢仆，身贵端。虽贵端，慈而宽。", title="待婢仆",
        then="古时家有婢仆，主人要自身端正，不可轻慢，也要慈和宽厚。这话在当时的等级里，已经算是「善待下人」的上限。",
        now="今日没有主仆。家里请的阿姨、送快递的人、打扫的人，是同事，不是下人。「端」不是端着架子，「宽」也不是施舍。",
        keep="可取的是「端正而宽厚」四个字本身：不因对方做的是伺候人的活就轻看，也不因自己付了钱就抬高声音。今日读法：把人当人，把活当活。",
        read="孩子该知道：阿姨给我们做饭打扫，是帮忙，不是应该；进门说「您好」，走时说「谢谢」。",
    ),
    dict(
        h="fu", no="04", lesson="039", link="泛爱众·八",
        src="势服人，心不然。理服人，方无言。", title="势服人",
        then="凭权势压人，人嘴上服、心里不服；凭道理服人，人才真的没话说。这一则是全卷里最不像旧礼的一则，几乎可以直接搬到今天。",
        now="孩子之间、家里头，最常见的「势」是嗓门、是身份、是「我说了算」。压住了不等于说服了，被压的人心里都记着。",
        keep="可取的是整句。今日读法：讲道理，不使力气。孩子不肯，先问为什么；讲不通，先改自己的说法，再谈规矩。",
        read="孩子该知道：你大声，他就听；你讲清楚，他才服。想让人听你的，先把自己的道理说清楚。",
    ),
]

cards = []
for it in ITEMS:
    cards.append(f'''<section class="fu" id="{it["h"]}">
<div class="fh"><span class="fno">附{it["no"]}</span><h2>{it["title"]}</h2></div>
<p class="src">「{it["src"]}」<a class="lk" href="lesson{it["lesson"]}.html">→ 第{it["lesson"]}课 {it["link"]}</a></p>
<div class="three">
<div><h3>当时的处境</h3><p>{it["then"]}</p></div>
<div><h3>今日不可再用处</h3><p>{it["now"]}</p></div>
<div><h3>可取的用心</h3><p>{it["keep"]}</p></div>
</div>
<p class="read"><b>怎么读给孩子</b>{it["read"]}</p>
</section>''')

html = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>附册 · 分寸与边界 · 润泽说 道可道之弟子规</title>
<link rel="stylesheet" href="base.css">
<link rel="icon" href="seal.svg" type="image/svg+xml">
<style>
.fu-page{{max-width:760px;margin:0 auto;padding:34px 22px 90px}}
.fu-page h1{{font-family:"RunzeKai",serif;font-size:clamp(22px,4.4vw,28px);letter-spacing:.2em;text-align:center;font-weight:400;margin:14px 0 6px}}
.subt{{text-align:center;color:#6b6358;font-size:12.5px;letter-spacing:.16em;line-height:2}}
.rule{{width:70px;height:2px;background:#9b2d20;margin:18px auto 8px}}
.intro{{margin:22px 0 8px;padding:16px 18px;background:#fbf7ee;border-left:3px solid #9b2d20;font-size:13.5px;line-height:2;color:#4a453c}}
.fu{{margin:40px 0 0;padding-top:22px;border-top:1px solid #e2dbcb}}
.fh{{display:flex;align-items:baseline;gap:12px}}
.fno{{font-family:"RunzePinyin",serif;font-size:12px;color:#a29889;letter-spacing:.08em}}
.fh h2{{font-family:"RunzeKai",serif;font-weight:400;font-size:clamp(19px,3.6vw,23px);letter-spacing:.14em;margin:0;color:#22231f}}
.src{{font-family:"RunzeKai",serif;font-size:17px;letter-spacing:.06em;color:#8f2a1e;margin:10px 0 16px}}
.lk{{font-family:system-ui,sans-serif;font-size:11.5px;color:#8a8277;letter-spacing:.06em;text-decoration:none;margin-left:8px}}
.three{{display:grid;gap:14px}}
.three>div{{background:#fdfbf5;border:1px solid #eee6d6;padding:13px 15px}}
.three h3{{font-family:"RunzeKai",serif;font-weight:400;font-size:13px;letter-spacing:.14em;color:#9b2d20;margin:0 0 6px}}
.three p{{margin:0;font-size:13.5px;line-height:2;color:#413c34}}
.read{{margin:16px 0 0;font-size:13.5px;line-height:2;color:#5a5348;padding:12px 15px;background:#f6f2e8}}
.read b{{font-family:"RunzeKai",serif;font-weight:400;color:#22231f;letter-spacing:.1em;margin-right:10px}}
@media(min-width:640px){{.three{{grid-template-columns:repeat(3,1fr)}}}}
.foot{{margin-top:52px;text-align:center;font-size:12px;color:#8a8277;letter-spacing:.1em}}
.foot a{{color:#7a7268}}
</style></head>
<body class="v-kid"><div class="fu-page">
<p class="subt">润泽说 道可道之弟子规 · 附册</p>
<h1>分寸与边界</h1>
<p class="subt">四则旧礼的今日读法 · 不删原文 · 不照旧礼硬讲</p>
<div class="rule"></div>
<p class="intro">《弟子规》成书于清初，写的是三百多年前的家里事。其中有几处，当时读来是规矩，今日读来会伤人：体罚、久丧、主仆、以势压人。本卷不删原文，也不绕开，只在这四则上把话说明白：<b>当时的处境是什么，今日哪一层不可再用，哪一层用心仍可取</b>。孩子读到这几句，家长照着本页讲。</p>

{''.join(cards)}

<p class="foot"><a href="mulu.html">回目录</a>　·　<a href="tongdu.html">全卷连读</a>　·　<a href="index.html">回卷首</a></p>
</div></body></html>
'''

open(OUT, "w", encoding="utf-8").write(html)
print("ok fulu.html", len(ITEMS), "则")
