# -*- coding: utf-8 -*-
"""弟子规 书法栏：一課一条 SVG，样式轮换，笔记改本卷名。"""
import os, sys, glob, importlib.util

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calligraphy_svg as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = ["kai_shu", "xing_yan", "wenkai_shuang", "longcang_hang", "xing_mild",
         "mashan_ge", "zhimang_shu", "li_kai", "xiaowei_ge", "wenkai_hang"]


def lessons():
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "scripts", "data_*.py"))):
        spec = importlib.util.spec_from_file_location("m", f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        out.extend(m.LESSONS)
    return sorted(out, key=lambda d: d["no"])


for d in lessons():
    st = dict(C.STYLES[ORDER[(d["no"] - 1) % len(ORDER)]])
    st["note"] = "润泽 书 · 弟子规 · " + d["title"].replace(" · ", "")
    out = os.path.join(ROOT, "docs", "img", f"shufa{d['no']:03d}.svg")
    C.build(d["title"], d["lines"], out, st)
    print("ok", d["no"], os.path.basename(out))
