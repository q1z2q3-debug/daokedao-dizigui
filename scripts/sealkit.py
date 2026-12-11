# -*- coding: utf-8 -*-
"""宋词卷 · 标识（朱文方印）与书法 SVG 的共用笔画工具。

一个印样，处处复用：站点 favicon、书法栏角印、页脚小标，都用同一份 seal.svg。
"""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F_XING = os.path.join(ROOT, "assets", "ZhiMangXing-Regular.ttf")
F_KAI = os.path.join(ROOT, "assets", "MaShanZheng-Regular.ttf")  # 毛笔楷书，作回退
# 印样字体：一份可换。中山行书（百年纪念版／方圆孙中山）非开源授权，
# 公开库暂不外嵌；用开源毛笔行楷代，得正版文件后改这一行即可。
F_SEAL = os.path.join(ROOT, "assets", "MaShanZheng-Regular.ttf")

# 开源毛笔字库（全数 OFL；已逐字核过本卷 135 字，无缺）
F_CAO = os.path.join(ROOT, "assets", "LiuJianMaoCao-Regular.ttf")   # 刘建毛草：狂草
F_LONG = os.path.join(ROOT, "assets", "LongCang-Regular.ttf")       # 龙藏：长撇行书
F_MASHAN = F_KAI                                                            # 马善政：毛笔楷
F_ZHIMANG = F_XING                                                          # 志莽：行书
F_XIAOWEI = os.path.join(ROOT, "assets", "ZCOOLXiaoWei-Regular.ttf")  # 站酷小薇：清楷
F_WENKAI = os.path.join(ROOT, "assets", "LXGWWenKai-Regular.ttf")     # 霞鹜文楷：书体楷

# 一书一体：字体名 → (主字体, 回退)
FACES = {
    "zhimang": (F_ZHIMANG, F_MASHAN),
    "mashan": (F_MASHAN, F_ZHIMANG),
    "maocao": (F_CAO, F_MASHAN),
    "longcang": (F_LONG, F_MASHAN),
    "xiaowei": (F_XIAOWEI, F_MASHAN),
    "wenkai": (F_WENKAI, F_MASHAN),
    # 生僻字（如「歊」）龙藏缺字，落回文楷
    "longcang_kai": (F_LONG, F_WENKAI, F_MASHAN),
}

SEAL_RED = "#9e3b28"


class Face:
    def __init__(self, path, index=0):
        self.font = TTFont(path, fontNumber=index)
        self.gs = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.upem = self.font["head"].unitsPerEm
        self.asc = self.font["hhea"].ascent

    def sk(self, ch, k=None):
        """返回 (path d, bbox, advance)。k 为缩放比，默认按 upem=1000 归一化。

        用 TransformPen 在绘制时缩放，路径命令由 fontTools 自行生成（含 H/V 等），
        不在字符串层面改坐标，避免命令被漏读。
        """
        k = 1000 / self.upem if k is None else k
        name = self.cmap.get(ord(ch))
        if not name:
            return None
        glyph = self.gs[name]
        pen = SVGPathPen(self.gs)
        glyph.draw(TransformPen(pen, (k, 0, 0, k, 0, 0)))
        d = pen.getCommands()
        if not d:
            return None
        bp = BoundsPen(self.gs)
        glyph.draw(TransformPen(bp, (k, 0, 0, k, 0, 0)))
        if not bp.bounds:
            return None
        return d, bp.bounds, glyph.width * k


def _scale_path(d, k):
    """把绝对坐标按 k 缩放（路径命令均为 M/L/Q/C 带绝对点）。"""
    import re
    out, i = [], 0
    for m in re.finditer(r"([MLQCZ])([^MLQCZ]*)", d):
        cmd, nums = m.group(1), m.group(2)
        vals = [float(v) * k for v in re.findall(r"-?\d*\.?\d+(?:e-?\d+)?", nums)]
        out.append(cmd + " ".join(f"{v:.1f}" for v in vals))
    return "".join(out)


def seal_svg(size=120, chars=("润", "泽")):
    """朱文方印：外方、内细白边、两字竖排，笔画与字距对称统一。"""
    face = Face(F_SEAL)
    inner, stroke = size * 0.72, max(2, size * 0.035)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
             f'viewBox="0 0 {size} {size}" role="img" aria-label="润泽印">',
             f'<rect x="0" y="0" width="{size}" height="{size}" fill="{SEAL_RED}"/>',
             f'<rect x="{stroke*1.4:.1f}" y="{stroke*1.4:.1f}" width="{size-stroke*2.8:.1f}" '
             f'height="{size-stroke*2.8:.1f}" fill="none" stroke="#f3ecdc" stroke-width="{stroke*0.55:.1f}"/>']

    n = len(chars)
    cell = inner / n
    for i, ch in enumerate(chars):
        r = face.sk(ch)
        if not r:
            continue
        d, bb, adv = r
        gsize = cell * 0.86
        k = gsize / max(bb[2] - bb[0], bb[3] - bb[1])
        cx = size / 2
        cy = (size - inner) / 2 + cell * (i + 0.5)
        gx, gy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
        # 字体坐标 y 向上，SVG y 向下：纵向取负，字才不倒
        parts.append(f'<path d="{d}" fill="#f3ecdc" transform="translate({cx - gx * k:.2f},{cy + gy * k:.2f}) '
                     f'scale({k:.4f},{-k:.4f})"/>')
    parts.append("</svg>")
    return "\n".join(parts)


def write_seal(path=None):
    path = path or os.path.join(ROOT, "assets", "seal.svg")
    open(path, "w", encoding="utf-8").write(seal_svg())
    return path


if __name__ == "__main__":
    print(write_seal())
