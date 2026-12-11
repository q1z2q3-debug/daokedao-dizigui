# -*- coding: utf-8 -*-
"""生成 docs/mulu.html：全卷八十课目录 + 分辑索引 + 附册条目。可重复运行。"""
import glob, importlib.util, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def load():
    L = []
    for f in sorted(glob.glob(os.path.join(HERE, "data_*.py"))):
        spec = importlib.util.spec_from_file_location("m_" + os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        L += m.LESSONS
    return sorted(L, key=lambda x: x["no"])

def ji_no(sec):
    m = re.search(r"辑([一二三四五六七八九十]+)", sec)
    cn = m.group(1) if m else ""
    tab = {c: i + 1 for i, c in enumerate("一二三四五六七八九")}
    if cn == "十": return 10
    if cn.startswith("十"): return 10 + tab.get(cn[1:], 0)
    if "十" in cn: return tab.get(cn[0], 0) * 10 + tab.get(cn[-1], 0)
    return tab.get(cn, 99)

L = load()
total = len(L)
rows = []
for x in L:
    rows.append(
      f'<tr><td class="no">{x["no"]:02d}</td>'
      f'<td class="ti"><a href="lesson{x["no"]:03d}.html">{x["title"]}</a></td>'
      f'<td class="au">{x["author"]}</td><td class="pai">{x["ci_pai"]}</td>'
      f'<td class="band">{x["band"].split(" ")[0]}</td></tr>')

# 分辑索引
from collections import OrderedDict
g = OrderedDict()
for x in L: g.setdefault(x["sec"], []).append(x["no"])
ji = sorted(g.items(), key=lambda kv: ji_no(kv[0]))
jrows = []
for sec, nos in ji:
    span = "、".join(str(n) for n in nos)
    jrows.append(f'<tr><th>{sec}</th><td>{len(nos)} 课</td><td class="num">{span}</td></tr>')

# 附册（元曲卷 · 套数四支，链到 fulu.html）
FULU = [("双调·夜行船", "秋思", "马致远", "双调", 7, "fu01"),
        ("南吕·一枝花", "不伏老", "关汉卿", "南吕", 4, "fu02"),
        ("般涉调·哨遍", "高祖还乡", "睢景臣", "般涉调", 8, "fu03"),
        ("般涉调·耍孩儿", "庄家不识勾阑", "杜仁杰", "般涉调", 10, "fu04")]
frows = "".join(
    f'<tr><td class="no">附{i:02d}</td>'
    f'<td class="ti"><a href="fulu.html#{h}">{p} · {t}</a></td>'
    f'<td class="au">{a}</td><td class="pai">{d}</td>'
    f'<td class="band">{n}支</td></tr>'
    for i, (p, t, a, d, n, h) in enumerate(FULU, 1))

html = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>目录 · 润泽说 道可道之宋词</title>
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
.no{{width:44px;white-space:nowrap;color:#a29889;font-family:"RunzePinyin",serif;font-size:12px;letter-spacing:.06em}}
.ti{{font-family:"RunzeKai",serif;font-size:16.5px;letter-spacing:.04em;color:#22231f}}
.ti a{{color:inherit;text-decoration:none}}
.ti a:hover{{color:#9b2d20}}
.au{{width:96px;color:#7a7268}}
.pai{{width:104px;color:#7a7268;font-family:"RunzeKai",serif}}
.band{{width:40px;color:#a29889;font-size:12px}}
.num{{color:#7a7268;font-size:12.5px;line-height:1.9}}
.jix th{{font-family:"RunzeKai",serif;font-weight:400;color:#2a2b28;width:132px;white-space:nowrap}}
.jix td:nth-child(2){{white-space:nowrap;width:56px}}
.foot{{margin-top:38px;padding-top:14px;border-top:1px solid #e2dbcb;display:flex;justify-content:space-between;
 color:#8a8277;font-size:12px;letter-spacing:.1em}}
.foot img{{width:22px;height:22px;opacity:.5}}
@media(max-width:560px){{.pai{{display:none}} .au{{width:62px;font-size:12.5px}} .no{{width:38px;font-size:11px}}}}
</style></head><body>
<div class="toc">
<p class="subt">润泽说 道可道之宋词</p>
<h1>目　录</h1>
<p class="subt">正编八十课 · 宋词</p>
<div class="rule"></div>

<div class="sec-h"><b>正编 · 依课次</b><span>八十课</span></div>
<table>
<thead><tr><th class="no">课</th><th class="ti">篇名</th><th class="au">作者</th><th class="pai">词牌</th><th class="band">段</th></tr></thead>
<tbody>
{''.join(rows)}
</tbody></table>

<div class="sec-h"><b>分辑索引</b><span>十五辑</span></div>
<table class="jix"><tbody>
{''.join(jrows)}
</tbody></table>

<div class="sec-h"><b>附册 · 套数四支</b><span>另册单行 · 支数</span></div>
<table>
<tbody>
{frows}
</tbody></table>
<p style="margin-top:12px;font-size:13px;color:#6b6358;line-height:1.95">
套数篇幅长、衬字多，不入正编；此只列宫调、支数与曲牌次第，选段见<a href="fulu.html" style="color:#9b2d20">附册页</a>。
</p>

<div class="foot"><span>正编八十课 · 十五辑 · 附册套数四支</span><img src="seal.svg" alt="润泽印"></div>
</div></body></html>'''
open(os.path.join(ROOT, "docs", "mulu.html"), "w", encoding="utf-8").write(html)
print("ok mulu.html", total, "课", len(ji), "辑")
