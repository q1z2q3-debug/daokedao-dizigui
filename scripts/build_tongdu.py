# -*- coding: utf-8 -*-
"""生成 docs/tongdu.html：全卷连读页。四十七课排在一页，顺序播放、逐课跟读。

用途：家长不必一页页翻课页，一页听完全卷；点「连播」自动往下走，
点某课跳到该课页。可重复运行。
"""
import glob, importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "docs", "tongdu.html")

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


def has_audio(no):
    return bool(glob.glob(os.path.join(ROOT, "docs", "audio", f"lesson{no:03d}.mp3")))


L = load()
try:
    VER = open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()
except Exception:
    VER = "0"

groups = {}
for x in L:
    groups.setdefault(x["sec"], []).append(x)
order = sorted(groups.items(), key=lambda kv: cn2int(re.search(r"卷([一二三四五六七八九十]+)", kv[0]).group(1)))

blocks = []
n_a = 0
for idx, (sec, items) in enumerate(order):
    cards = []
    for x in items:
        lines = "".join(f'<p class="ln">{ln}</p>' for ln in x["lines"])
        if has_audio(x["no"]):
            n_a += 1
            play = (f'<button class="pb" type="button" data-no="{x["no"]:03d}" aria-label="播放">'
                    f'<svg viewBox="0 0 12 12"><path d="M2 1.2v9.6L10.4 6z"/></svg>'
                    f'<span>听</span></button>'
                    f'<audio preload="none" data-no="{x["no"]:03d}" '
                    f'src="audio/lesson{x["no"]:03d}.mp3?v={VER}"></audio>')
        else:
            play = '<span class="pb na">暂无</span>'
        cards.append(f'''<article class="card" id="k{x["no"]:03d}" data-no="{x["no"]:03d}">
<div class="hd"><span class="no">{x["no"]:03d}</span>
<a class="ti" href="lesson{x["no"]:03d}.html">{x["title"].replace(" · ", "·")}</a>{play}</div>
<div class="tx">{lines}</div></article>''')
    blocks.append(f'''<section class="chap" id="c{idx + 1}"><div class="ch"><h2>{sec}</h2>
<span>{len(items)} 课</span></div><div class="cards">{''.join(cards)}</div></section>''')

html = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>连读 · 润泽说 道可道之弟子规</title>
<link rel="stylesheet" href="base.css">
<link rel="icon" href="seal.svg" type="image/svg+xml">
<style>
.td{{max-width:820px;margin:0 auto;padding:30px 20px 96px}}
.td h1{{font-family:"RunzeKai",serif;font-size:clamp(22px,4.4vw,28px);letter-spacing:.2em;text-align:center;font-weight:400;margin:14px 0 4px}}
.subt{{text-align:center;color:#6b6358;font-size:12.5px;letter-spacing:.16em}}
.rule{{width:70px;height:2px;background:#9b2d20;margin:16px auto 22px}}
.bar{{position:sticky;top:0;z-index:9;background:rgba(253,251,245,.94);backdrop-filter:blur(6px);
 border:1px solid #e6dfcf;border-radius:10px;padding:10px 12px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}}
.bar button{{font:inherit;font-size:12.5px;letter-spacing:.1em;padding:6px 14px;border:1px solid #d9cfba;
 background:#fffdf7;color:#4a453c;border-radius:6px;cursor:pointer}}
.bar button.on{{background:#9b2d20;color:#fff;border-color:#9b2d20}}
.bar .now{{font-size:12px;color:#8a8277;margin-left:auto;letter-spacing:.08em}}
.chap{{margin-top:38px}}
.ch{{display:flex;align-items:baseline;gap:12px;border-bottom:1px solid #e2dbcb;padding-bottom:8px}}
.ch h2{{font-family:"RunzeKai",serif;font-weight:400;font-size:15px;letter-spacing:.16em;margin:0;color:#2a2b28}}
.ch span{{font-size:12px;color:#8a8277;letter-spacing:.14em}}
.cards{{display:grid;gap:12px;margin-top:14px}}
@media(min-width:640px){{.cards{{grid-template-columns:1fr 1fr}}}}
.card{{border:1px solid #eee6d6;background:#fdfbf5;padding:12px 14px 13px;border-radius:8px}}
.card.act{{border-color:#9b2d20;box-shadow:0 0 0 2px rgba(155,45,32,.12)}}
.hd{{display:flex;align-items:center;gap:9px;margin-bottom:7px}}
.no{{font-family:"RunzePinyin",serif;font-size:11.5px;color:#a29889;letter-spacing:.06em}}
.ti{{font-family:"RunzeKai",serif;font-size:16px;letter-spacing:.05em;color:#22231f;text-decoration:none}}
.ti:hover{{color:#9b2d20}}
.pb{{margin-left:auto;display:inline-flex;align-items:center;gap:5px;border:1px solid #d9cfba;
 background:#fffdf7;color:#8f2a1e;border-radius:20px;padding:3px 10px 3px 8px;cursor:pointer;font:inherit;font-size:11.5px}}
.pb svg{{width:9px;height:9px;fill:currentColor}}
.pb.on{{background:#9b2d20;color:#fff;border-color:#9b2d20}}
.pb.na{{color:#b6ae9f;cursor:default}}
.card audio{{display:none}}
.ln{{margin:0;font-family:"RunzeKai",serif;font-size:15.5px;line-height:1.95;letter-spacing:.05em;color:#3b372f}}
.card.act .ln{{color:#22231f}}
.foot{{margin-top:46px;text-align:center;font-size:12px;color:#8a8277;letter-spacing:.1em}}
.foot a{{color:#7a7268}}
</style></head>
<body class="v-kid"><div class="td">
<p class="subt">润泽说 道可道之弟子规</p>
<h1>全卷连读</h1>
<p class="subt">七卷 · 四十七课 · 三百六十句 · 跟读音频 {n_a} 课</p>
<div class="rule"></div>

<div class="bar">
<button id="btn-all" type="button">连播全卷</button>
<button id="btn-stop" type="button">停</button>
<span class="now" id="now">未开始</span>
</div>

{''.join(blocks)}

<p class="foot"><a href="index.html">回卷首</a>　·　<a href="mulu.html">目录</a>　·　<a href="tongdu.html">连读</a>　·　<a href="fulu.html">附册</a></p>
</div>
<script>
(function(){{
  var cards=[].slice.call(document.querySelectorAll('.card[data-no]'));
  var audios=cards.map(function(c){{return c.querySelector('audio');}});
  var playing=false, cur=-1;
  function mark(i){{
    cards.forEach(function(c){{c.classList.remove('act');}});
    cards.forEach(function(c){{var b=c.querySelector('.pb');if(b)b.classList.remove('on');}});
    if(i>=0){{cards[i].classList.add('act');
      var b=cards[i].querySelector('.pb');if(b)b.classList.add('on');}}
    var now=document.getElementById('now');
    now.textContent = i<0 ? '未开始' : ('第'+cards[i].dataset.no+'课');
  }}
  function playAt(i){{
    if(i>=cards.length){{playing=false;document.getElementById('btn-all').classList.remove('on');mark(-1);return;}}
    var a=audios[i];
    if(!a){{playAt(i+1);return;}}
    cur=i;mark(i);
    document.querySelectorAll('audio').forEach(function(x){{if(x!==a)x.pause();}});
    a.currentTime=0;a.play();
  }}
  audios.forEach(function(a,i){{
    if(!a)return;
    a.addEventListener('ended',function(){{if(playing)playAt(i+1);else mark(-1);}});
    var b=cards[i].querySelector('.pb');
    if(b)b.addEventListener('click',function(){{playing=false;
      document.getElementById('btn-all').classList.remove('on');
      playAt(i);}});
  }});
  document.getElementById('btn-all').addEventListener('click',function(){{
    playing=true;this.classList.add('on');
    var start=0;
    if(cur>=0 && audios[cur] && !audios[cur].ended) start=cur;
    playAt(start);
  }});
  document.getElementById('btn-stop').addEventListener('click',function(){{
    playing=false;document.getElementById('btn-all').classList.remove('on');
    document.querySelectorAll('audio').forEach(function(x){{x.pause();}});
    mark(-1);
  }});
  var h=location.hash;
  if(h && h.indexOf('#k')===0){{
    var el=document.getElementById(h.slice(1));
    if(el)el.scrollIntoView({{block:'center'}});
  }}
}})();
</script>
</body></html>
'''

open(OUT, "w", encoding="utf-8").write(html)
print(f"ok tongdu.html 七卷 {len(L)} 课，音频 {n_a}")
