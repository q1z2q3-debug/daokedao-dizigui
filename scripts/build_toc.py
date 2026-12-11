# -*- coding: utf-8 -*-
"""生成 docs/mulu.html：弟子规蒙学 · 七卷四十七课目录。可重复运行。"""
import glob, importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "docs", "mulu.html")

CN = {c: i + 1 for i, c in enumerate("一二三四五六七八九")}


def cn2int(s):
    s = s.strip()
    if s == "十":
        return 10
    if s.startswith("十"):
        return 10 + CN.get(s[1:], 0)
    if "十" in s:
        return CN.get(s[0], 0) * 10 + CN.get(s[-1], 0)
    return CN.get(s, 99)


def load():
    L = []
    for f in sorted(glob.glob(os.path.join(HERE, "data_*.py"))):
        spec = importlib.util.spec_from_file_location("m_" + os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        L += m.LESSONS
    return sorted(L, key=lambda x: x["no"])


def vol_key(sec):
    m = re.search(r"卷([一二三四五六七八九十]+)", sec)
    return cn2int(m.group(1)) if m else 99


def has_audio(no):
    return bool(glob.glob(os.path.join(ROOT, "docs", "audio", f"lesson{no:03d}.mp3")))


L = load()
groups = {}
for x in L:
    groups.setdefault(x["sec"], []).append(x)

order = sorted(groups.items(), key=lambda kv: vol_key(kv[0]))

blocks = []
for sec, items in order:
    rows = "".join(
        f'<tr><td class="no">{x["no"]:03d}</td>'
        f'<td class="ti"><a href="lesson{x["no"]:03d}.html">{x["title"].replace(" · ", "·")}</a></td>'
        f'<td class="au">{x.get("pian", "")}</td>'
        f'<td class="band">{"♪" if has_audio(x["no"]) else ""}</td></tr>'
        for x in items)
    blocks.append(f'''<div class="sec-h"><b>{sec}</b><span>{len(items)} 课</span></div>
<table>{rows}</table>''')

vrows = "".join(
    f'<tr><th>{sec}</th><td>{len(items)} 课</td>'
    f'<td class="num">{items[0]["no"]:03d}–{items[-1]["no"]:03d}</td></tr>'
    for sec, items in order)

n_audio = sum(1 for x in L if has_audio(x["no"]))

html = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>目录 · 润泽说 道可道之弟子规</title>
<link rel="stylesheet" href="base.css">
<link rel="icon" href="seal.svg" type="image/svg+xml">
<style>
.toc{{max-width:820px;margin:0 auto;padding:32px 22px 90px}}
.toc h1{{font-family:"RunzeKai",serif;font-size:clamp(22px,4.4vw,29px);letter-spacing:.2em;margin:16px 0 4px;text-align:center;font-weight:400}}
.subt{{text-align:center;color:#6b6358;font-size:12.5px;letter-spacing:.16em}}
.rule{{width:70px;height:2px;background:#9b2d20;margin:16px auto 26px}}
.sec-h{{display:flex;align-items:baseline;gap:12px;margin:34px 0 10px;color:#8a8277;font-size:12px;letter-spacing:.18em;border-bottom:1px solid #e2dbcb;padding-bottom:8px}}
.sec-h b{{font-weight:400;color:#2a2b28;font-size:15px;letter-spacing:.16em}}
table{{width:100%;border-collapse:collapse}}
th,td{{padding:7px 6px;border-bottom:1px dotted #e4ddcd;text-align:left;font-size:13.5px;color:#4a453c}}
tr:hover td{{background:#fbf7ee}}
.no{{width:46px;white-space:nowrap;color:#a29889;font-family:"RunzePinyin",serif;font-size:12px;letter-spacing:.06em}}
.ti{{font-family:"RunzeKai",serif;font-size:16.5px;letter-spacing:.04em;color:#22231f}}
.ti a{{color:inherit;text-decoration:none}}
.ti a:hover{{color:#9b2d20}}
.au{{width:86px;color:#7a7268;font-size:12.5px}}
.band{{width:30px;color:#9b2d20;font-size:12px;text-align:right}}
.num{{color:#7a7268;font-size:12.5px;line-height:1.9}}
.jix th{{font-family:"RunzeKai",serif;font-weight:400;color:#2a2b28;width:190px;white-space:nowrap}}
.foot{{margin-top:44px;text-align:center;font-size:12px;color:#8a8277;letter-spacing:.1em}}
.foot a{{color:#7a7268}}
@media(max-width:560px){{.au{{width:62px;font-size:12px}} .no{{width:38px;font-size:11px}}}}
</style></head>
<body class="v-kid"><div class="toc">
<p class="subt">润泽说 道可道之弟子规</p>
<h1>目　录</h1>
<p class="subt">七卷 · 四十七课 · 三百六十句</p>
<div class="rule"></div>

<div class="sec-h"><b>全卷分卷</b><span>七卷</span></div>
<table class="jix">{vrows}</table>

{''.join(blocks)}

<div class="sec-h"><b>附册</b><span>一则</span></div>
<table><tr><td class="no">附01</td>
<td class="ti"><a href="fulu.html">分寸与边界 · 四则旧礼的今日读法</a></td>
<td class="au">四则</td><td class="band"></td></tr></table>

<p class="foot">跟读音频 {n_audio} / {len(L)} 课（♪ 标记）　·　<a href="index.html">回卷首</a>　·　<a href="tongdu.html">全卷连读</a>　·　<a href="fulu.html">附册</a></p>
</div></body></html>
'''

open(OUT, "w", encoding="utf-8").write(html)
print(f"ok mulu.html 七卷 {len(L)} 课，音频 {n_audio}")
