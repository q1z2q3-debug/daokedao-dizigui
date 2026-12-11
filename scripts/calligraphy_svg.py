# -*- coding: utf-8 -*-
"""元曲卷 · 书法栏（矢量 SVG）：一课一体，不作复写。

一要：**一章一书法**，同一课不再出第二份。
二要：**课与课不复写** —— 书体、墨色、界格、题头、落款、印位，逐课换；
      尤其同曲牌（天净沙·秋思／秋／春）三课，题头三种排法，不许撞版。
三要：**以毛笔状态为主** —— 笔画用开源毛笔字体（志莽行书／马善政毛笔楷）
      取轮廓，再加墨边（涨墨）、飞白（干笔断处）、行气（整列微倾），
      不做宋体式的干净排版。所出仍是矢量，字是字体笔画，不冒充名家手迹。

输出：图/书法-第NNN课.svg、docs/img/shufaNNN.svg
"""
import os, re, sys, importlib.util, random
from sealkit import Face, F_XING, F_KAI, seal_svg, FACES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER = "#f4ecda"
GRID = "#cbbca1"

# 一课一体：face 书体，ink 墨色，grid 界格，size 字径，gap 行距，colw 列宽
# slant 行气（整列倾角），stretch 字形横展（隶意），dry 飞白强度，title 题头排法
STYLES = {
    "xing_yan": dict(face="xing", ink="#241f1b", grid=True, size=92, gap=106,
                     colw=128, slant=-3.2, stretch=1.0, dry=0.30, title="left_top",
                     note="润泽 书 · 元曲 · 秋思", seal=94, seal_at="left_below"),
    "kai_shu": dict(face="kai", ink="#2b231b", grid=False, size=104, gap=118,
                    colw=146, slant=-1.0, stretch=1.06, dry=0.18, title="right_col",
                    note="润泽 书 · 元曲 · 秋", seal=84, seal_at="left_below"),
    "xing_mild": dict(face="xing", ink="#2f3a34", grid=False, size=86, gap=100,
                      colw=120, slant=-1.8, stretch=1.0, dry=0.42, title="center_top",
                      note="润泽 书 · 元曲 · 春", seal=112, seal_at="right_top"),
    # 004 冬：冷墨、隶意横展、题头压右下、落款起右上
    "li_kai": dict(face="kai", ink="#1d2a33", grid=False, size=96, gap=112,
                   colw=150, slant=-0.4, stretch=1.18, dry=0.38, title="bottom_right",
                   note="润泽 书 · 元曲 · 冬", seal=78, seal_at="right_top"),
    # 008 大德歌·春：长撇行书（龙藏），竖排密行、题头压右上、落款起左
    "longcang_hang": dict(face_set="longcang_kai", ink="#2c2a24", grid=False, size=84, gap=98,
                          colw=116, slant=-2.6, stretch=1.02, dry=0.24, title="top_right",
                          note="润泽 书 · 元曲 · 大德歌春", seal=80, seal_at="left_below"),
    # 023 四块玉·闲适：小薇清楷压方格，句短行疏，题竖列起左腰偏下
    "xiaowei_ge": dict(cols_per_row=9, per_line=True, face_set="xiaowei", ink="#3b3230",
                       grid="ge", size=88, gap=124, colw=132, slant=-1.0, stretch=1.0,
                       dry=0.14, title="left_top", note="润泽 书 · 元曲 · 闲适",
                       seal=84, seal_at="left_below"),
    # 024 清江引·野兴：文楷压双线竖格，句各一列、纵长，题横压右腰，款起左腰
    "wenkai_shuang": dict(cols_per_row=5, per_line=True, face_set="wenkai", ink="#33302c",
                          grid="shuang", size=92, gap=118, colw=142, slant=-1.2,
                          stretch=1.10, dry=0.18, title="right_center",
                          note="润泽 书 · 元曲 · 野兴", seal=86, seal_at="left_below"),
    # 025 水仙子·田家：马善政毛笔楷压方格，字方正，题横压底中央，款起右腰
    "mashan_ge": dict(cols_per_row=8, per_line=True, face_set="mashan", ink="#332a22",
                      grid="ge", size=80, gap=110, colw=122, slant=-0.6, stretch=1.0,
                      dry=0.20, title="bottom_center", note="润泽 书 · 元曲 · 田家",
                      seal=88, seal_at="right_top"),
    # 026 醉中天·咏大蝴蝶：小薇清楷压双线竖格，句各一列，题竖列起左上角
    "xiaowei_shuang": dict(cols_per_row=7, per_line=True, face_set="xiaowei", ink="#2f2a28",
                           grid="shuang", size=88, gap=118, colw=134, slant=-0.8,
                           stretch=1.02, dry=0.12, title="top_left_col",
                           note="润泽 书 · 元曲 · 大蝴蝶", seal=86, seal_at="left_below"),
    # 027 一半儿·题情：志莽行书无格，句各一列，末句长而拖，题横压左下
    "zhimang_shu": dict(cols_per_row=5, per_line=True, face_set="zhimang", ink="#40332c",
                        grid=False, size=96, gap=126, colw=150, slant=-3.6,
                        stretch=1.04, dry=0.36, title="bottom_left",
                        note="润泽 书 · 元曲 · 题情", seal=84, seal_at="right_top"),
    # 028 醉太平·讥贪小利者：文楷压横竹简，八句八列短排，题压右上横排
    "wenkai_hang": dict(cols_per_row=8, per_line=True, face_set="wenkai", ink="#2c2824",
                        grid="heng", size=84, gap=112, colw=128, slant=-1.4,
                        stretch=1.0, dry=0.20, title="top_right",
                        note="润泽 书 · 元曲 · 贪小利", seal=86, seal_at="left_below"),
    # 029 水仙子·讥时：龙藏行书无格，字大行宽，末三句连着排，题压右腰
    "longcang_da": dict(cols_per_row=8, per_line=True, face_set="longcang_kai", ink="#2a2622",
                        grid=False, size=102, gap=134, colw=158, slant=-3.4,
                        stretch=1.02, dry=0.30, title="right_center",
                        note="润泽 书 · 元曲 · 讥时", seal=88, seal_at="left_below"),
    # 030 拨不断·大鱼：马善政楷压横竹简，字大，六句六列，题压左下
    "mashan_heng": dict(cols_per_row=6, per_line=True, face_set="mashan", ink="#332a24",
                        grid="heng", size=116, gap=148, colw=176, slant=-2.0,
                        stretch=1.0, dry=0.22, title="bottom_left",
                        note="润泽 书 · 元曲 · 大鱼", seal=82, seal_at="left_below"),
    # 031 寄生草·饮：小薇清楷压横竹简，字清而紧，七句七列，题起右栏
    "xiaowei_hang": dict(cols_per_row=7, per_line=True, face_set="xiaowei", ink="#2e2822",
                         grid="heng", size=98, gap=126, colw=146, slant=-1.2,
                         stretch=1.0, dry=0.16, title="right_col",
                         note="润泽 书 · 元曲 · 饮", seal=80, seal_at="left_below"),
    # 032 蟾宫曲·叹世：文楷大字无格，句短气长，题压右腰偏下
    "wenkai_da": dict(cols_per_row=6, face_set="wenkai", ink="#2c2620",
                      grid=False, size=110, gap=142, colw=182, slant=-1.8,
                      stretch=1.0, dry=0.14, title="right_low",
                      note="润泽 书 · 元曲 · 叹世", seal=84, seal_at="left_below"),
    # 033 庆东原·叹世：志莽行书无格，八句八列，笔势右倾，题起左腰
    "zhimang_da": dict(cols_per_row=8, per_line=True, face_set="zhimang", ink="#2b2520",
                       grid=False, size=104, gap=138, colw=162, slant=-4.0,
                       stretch=1.02, dry=0.34, title="top_right",
                       note="润泽 书 · 元曲 · 叹世", seal=86, seal_at="left_below"),
    # 034 阳春曲·知几：龙藏行书压方格，字大格宽，五句五列，题压中底
    "longcang_dage": dict(cols_per_row=5, per_line=True, face_set="longcang_kai", ink="#28231f",
                        grid="ge", size=150, gap=182, colw=204, slant=-3.0,
                        stretch=1.0, dry=0.28, title="bottom_center",
                        note="润泽 书 · 元曲 · 知几", seal=82, seal_at="left_below"),
    # 035 醉太平·警世：小薇清楷无格大字，八句八列，题横压顶中
    "xiaowei_da": dict(cols_per_row=8, per_line=True, face_set="xiaowei", ink="#2a241f",
                       grid=False, size=104, gap=140, colw=164, slant=-0.8,
                       stretch=1.0, dry=0.12, title="top_center",
                       note="润泽 书 · 元曲 · 警世", seal=86, seal_at="left_below"),
    # 036 寿阳曲·潇湘夜雨：志莽行书压方格，五句五列，题起左腰，款在右列
    "zhimang_ge": dict(cols_per_row=5, per_line=True, face_set="zhimang", ink="#2a2520",
                       grid="ge", size=148, gap=180, colw=202, slant=-4.2,
                       stretch=1.02, dry=0.36, title="left_mid_col",
                       note="润泽 书 · 元曲 · 夜雨", seal=84, seal_at="left_below"),
    # 037 寿阳曲·远浦帆归：马善政楷无格大字，五句五列，题并起左上
    "mashan_da": dict(cols_per_row=5, per_line=True, face_set="mashan", ink="#302821",
                      grid=False, size=146, gap=176, colw=198, slant=-1.6,
                      stretch=1.0, dry=0.20, title="top_right",
                      note="润泽 书 · 元曲 · 帆归", seal=84, seal_at="left_below"),
    # 071 柳营曲·金陵故址：龙藏宽排无格，六列（十二句），题压上左竖排，印左上
    "wenkai_ge71": dict(cols_per_row=12, per_line=True, face_set="wenkai",
                        ink="#2B2823", grid="ge", size=88, gap=100, colw=104,
                        slant=-1.2, stretch=1.0, dry=0.12, title="right_top_col",
                        note="润泽 书 · 元曲 · 黍离离", seal=60, seal_at="bottom_left"),
    # 072 叨叨令·道情：马善政无格宽排，七列，题压右中，印左下
    "mashan_kuan72": dict(cols_per_row=7, per_line=True, face_set="mashan",
                          ink="#2A2721", grid="none", size=120, gap=148, colw=168,
                          slant=-1.0, stretch=1.04, dry=0.20, title="right_mid_col",
                          note="润泽 书 · 元曲 · 一枕葫芦", seal=64, seal_at="bottom_left"),
    # 073 雁儿落带过得胜令·闲适：志莽双线竖格，十二列一横排，题压左上双行，印右下
    "zhimang_shu73": dict(cols_per_row=12, per_line=True, face_set="zhimang",
                         ink="#2C2822", grid="shuang", size=96, gap=112, colw=112,
                         slant=-1.6, stretch=1.0, dry=0.14, title="left_top_col",
                         note="润泽 书 · 元曲 · 星星两鬓", seal=58, seal_at="bottom_right"),
    # 074 殿前欢·省悟：文楷双线竖格，九列，题压右上竖排，印左下
    "wenkai_shuang74": dict(cols_per_row=9, per_line=True, face_set="wenkai",
                           ink="#2B2822", grid="shuang", size=96, gap=116, colw=116,
                           slant=-1.2, stretch=1.02, dry=0.10, title="top_right_col",
                           note="润泽 书 · 元曲 · 灯花稚子", seal=62, seal_at="left_bottom"),
    # 075 殿前欢·闲居：马善政竖格，九列，题压左中竖排，印右下
    "mashan_shu75": dict(cols_per_row=9, per_line=True, face_set="mashan",
                        ink="#2A2620", grid="shu", size=124, gap=146, colw=126,
                        slant=-1.0, stretch=1.05, dry=0.22, title="left_mid_col",
                        note="润泽 书 · 元曲 · 茶药琴棋", seal=58, seal_at="right_low"),
    # 076 水仙子·寻梅：龙藏双线竖格，八列，题压左上竖排，印右上
    "longcang_shuang76": dict(cols_per_row=8, per_line=True, face_set="longcang_kai",
                             ink="#2C2822", grid="shuang", size=112, gap=132, colw=118,
                             slant=-1.8, stretch=1.04, dry=0.20, title="top_left_col",
                             note="润泽 书 · 元曲 · 淡月昏黄", seal=60, seal_at="right_top"),
    # 078 天净沙·春闺：文楷无格，五列大字，题压左下竖排，印右下
    "wenkai_none78": dict(cols_per_row=5, per_line=True, face_set="wenkai",
                          ink="#2B2620", grid="none", size=152, gap=170, colw=196,
                          slant=-1.0, stretch=1.03, dry=0.12, title="bottom_center",
                          note="润泽 书 · 元曲 · 罗衣春寒", seal=66, seal_at="left_top"),
    # 079 折桂令·九日：马善政双线竖格，十一列一横排，题压右上竖排，印左下
    "mashan_shuang79": dict(cols_per_row=11, per_line=True, face_set="mashan",
                            ink="#2C2820", grid="shuang", size=92, gap=108, colw=110,
                            slant=-1.4, stretch=1.02, dry=0.24, title="top_right_col",
                            note="润泽 书 · 元曲 · 明日黄花", seal=60, seal_at="bottom_left"),
    # 080 太常引·饯齐参议回山东：马善政方格，九列，题压右中竖排，印右下
    "mashan_ge80": dict(cols_per_row=9, per_line=True, face_set="mashan",
                        ink="#2B2721", grid="ge", size=118, gap=134, colw=136,
                        slant=-1.6, stretch=1.02, dry=0.22, title="right_center",
                        note="润泽 书 · 元曲 · 相思泪弹", seal=62, seal_at="right_below"),
    # 077 小桃红·江岸水灯：志莽方格，八列，题压右下，印右上
    "zhimang_ge77": dict(cols_per_row=8, per_line=True, face_set="zhimang",
                         ink="#2A251F", grid="ge", size=114, gap=136, colw=126,
                         slant=-2.8, stretch=1.02, dry=0.28, title="bottom_right",
                         note="润泽 书 · 元曲 · 水灯", seal=64, seal_at="right_top"),
    # 070 人月圆·会稽怀古：马善政无格，十一列一横排，题压左下竖排，印右上
    "mashan_none70": dict(cols_per_row=11, per_line=True, face_set="mashan",
                          ink="#2A2723", grid="none", size=104, gap=122, colw=126,
                          slant=-2.6, stretch=1.05, dry=0.20, title="left_mid_col",
                          note="润泽 书 · 元曲 · 明月天衣", seal=66, seal_at="right_top"),
    # 069 折桂令·题金山寺：小薇无格，六列，题压中上，印右下
    "wenkai_ge69": dict(cols_per_row=12, per_line=True, face_set="wenkai",
                        ink="#2B2823", grid="ge", size=94, gap=106, colw=110,
                        slant=-1.4, stretch=1.0, dry=0.14, title="bottom_center",
                        note="润泽 书 · 元曲 · 一半云埋", seal=64, seal_at="left_below"),
    # 068 山坡羊·燕城述怀：马善政压双线竖格，六列（十一句短句），题压右上，印右下
    "longcang_ge68": dict(cols_per_row=11, per_line=True, face_set="longcang_kai",
                           ink="#302C26", grid="ge", size=96, gap=110, colw=112,
                           slant=-1.6, stretch=1.0, dry=0.16, title="left_top_col",
                           note="润泽 书 · 元曲 · 得失皆物理", seal=70, seal_at="right_top"),
    # 067 塞鸿秋·凌歊台怀古：龙藏无格，六列，题压右中竖排，印左下
    "longcang_none67": dict(cols_per_row=6, per_line=True, face_set="longcang_kai",
                            ink="#33302A", grid="none", size=118, gap=140, colw=154,
                            slant=1.6, stretch=1.03, dry=0.20, title="right_col",
                            note="润泽 书 · 元曲 · 坟如故", seal=72, seal_at="left_below"),
    # 066 朝天子·归隐：文楷压双线竖格，十列，题压左下，印右上
    "wenkai_shuang66": dict(cols_per_row=10, per_line=True, face_set="wenkai",
                            ink="#2B2823", grid="shuang", size=100, gap=120, colw=134,
                            slant=-1.4, stretch=1.04, dry=0.16, title="bottom_left",
                            note="润泽 书 · 元曲 · 三竿日", seal=74, seal_at="right_top"),
    # 065 雁儿落带得胜令·归隐：马善政压横格，十列，题压左上，印左下
    "mashan_heng65": dict(cols_per_row=10, per_line=True, face_set="mashan",
                          ink="#2B2721", grid="heng", size=104, gap=124, colw=140,
                          slant=-2.2, stretch=1.0, dry=0.18, title="top_left",
                          note="润泽 书 · 元曲 · 桂子香", seal=76, seal_at="left_below"),
    # 064 殿前欢·懒云窝：志莽行书无格，九列宽排，题压左上竖排双行，印右下
    "zhimang_none64": dict(cols_per_row=9, per_line=True, face_set="zhimang",
                           ink="#26231E", grid="none", size=106, gap=130, colw=142,
                           slant=-3.4, stretch=1.06, dry=0.24, title="left_top_col",
                           note="润泽 书 · 元曲 · 懒云", seal=74, seal_at="bottom_right"),
    # 063 四块玉·叹世：文楷无格，七列宽排，题压右下角，印左下
    "wenkai_none63": dict(cols_per_row=7, per_line=True, face_set="wenkai",
                          ink="#2A2724", grid="none", size=120, gap=142, colw=156,
                          slant=-1.2, stretch=1.0, dry=0.12, title="right_low",
                          note="润泽 书 · 元曲 · 饱后休", seal=72, seal_at="left_below"),
    # 062 沉醉东风·渔夫：小薇清楷压方格，七列，题压右中，印右下
    "xiaowei_ge62": dict(cols_per_row=7, per_line=True, face_set="xiaowei",
                         ink="#282520", grid="ge", size=104, gap=126, colw=148,
                         slant=-2.0, stretch=1.0, dry=0.16, title="right_center",
                         note="润泽 书 · 元曲 · 忘机", seal=74, seal_at="right_below"),
    # 061 蟾宫曲·梦中作：文楷压竖格，九列（长句合一列），题压右上，印右上
    "wenkai_shu61": dict(cols_per_row=9, per_line=True, face_set="wenkai",
                         ink="#2B2926", grid="shu", size=98, gap=118, colw=132,
                         slant=-1.6, stretch=1.02, dry=0.14, title="top_right",
                         note="润泽 书 · 元曲 · 半窗", seal=76, seal_at="right_top"),
    # 060 醉中天·佳人脸上黑痣：龙藏行书压横格，七列，题压中上横排
    "longcang_heng60": dict(cols_per_row=7, per_line=True, face_set="longcang_kai",
                            ink="#2A2620", grid="heng", size=112, gap=128, colw=150,
                            slant=-3.0, stretch=0.98, dry=0.22, title="top_center",
                            note="润泽 书 · 元曲 · 黑痣", seal=78, seal_at="bottom_right"),
    # 059 朝天子·小娃琵琶：志莽行书压竖格，十一列细排，题压中下
    "zhimang_shu59": dict(cols_per_row=11, per_line=True, face_set="zhimang",
                          ink="#292520", grid="shu", size=94, gap=112, colw=124,
                          slant=-2.4, stretch=1.04, dry=0.18, title="bottom_center",
                          note="润泽 书 · 元曲 · 琵琶", seal=80, seal_at="left_top"),
    # 058 山坡羊·寓兴：马善政压竖格，十一列细排，题压右上竖，印落右下
    "mashan_shu58": dict(cols_per_row=11, per_line=True, face_set="mashan",
                         ink="#2b2721", grid="shu", size=96, gap=114, colw=126,
                         slant=-0.8, stretch=1.02, dry=0.12, title="right_top",
                         note="润泽 书 · 元曲 · 寓兴", seal=80, seal_at="right_below"),
    # 057 清江引·相思：小薇清楷压横格，五句五列，题压左上横，印落右下
    "xiaowei_heng57": dict(cols_per_row=5, per_line=True, face_set="xiaowei",
                           ink="#31302a", grid="heng", size=150, gap=178, colw=200,
                           slant=-0.8, stretch=1.02, dry=0.10, title="left_top",
                           note="润泽 书 · 元曲 · 相思", seal=84, seal_at="right_below"),
    # 056 红绣鞋·春情：文楷压横格，六句六列，题压左下，印落右上
    "wenkai_heng56": dict(cols_per_row=6, per_line=True, face_set="wenkai",
                          ink="#302c28", grid="heng", size=126, gap=152, colw=168,
                          slant=-1.6, stretch=1.02, dry=0.16, title="bottom_left",
                          note="润泽 书 · 元曲 · 春情", seal=80, seal_at="right_top"),
    # 055 凭阑人·春情：小薇清楷无格大字，四句四列，题压中上偏右，款落左下
    "xiaowei_big55": dict(cols_per_row=4, per_line=True, face_set="xiaowei",
                          ink="#2e2a24", grid=False, size=172, gap=196, colw=214,
                          slant=-1.4, stretch=1.02, dry=0.14, title="bottom_right",
                          note="润泽 书 · 元曲 · 春情", seal=92, seal_at="left_top"),
    # 054 小桃红·春闺怨：志莽行书压方格，八句八列，题压左下
    "zhimang_ge54": dict(cols_per_row=8, per_line=True, face_set="zhimang",
                         ink="#282420", grid="ge", size=118, gap=140, colw=156,
                         slant=-3.0, stretch=1.04, dry=0.26, title="bottom_left",
                         note="润泽 书 · 元曲 · 闺怨", seal=80, seal_at="left_below"),
    # 053 梧叶儿·春思：马善政楷无格，七句七列宽排，题压左下竖
    "mashan_low53": dict(cols_per_row=7, per_line=True, face_set="mashan",
                         ink="#332a22", grid=False, size=132, gap=166, colw=188,
                         slant=-1.0, stretch=1.02, dry=0.10, title="right_top",
                         note="润泽 书 · 元曲 · 春思", seal=80, seal_at="right_below"),
    # 052 山坡羊·闺思：志莽行书压双线竖格，十一列细排，题压右上竖
    "zhimang_shuang52": dict(cols_per_row=11, per_line=True, face_set="zhimang",
                             ink="#2a2620", grid="shuang", size=88, gap=104, colw=112,
                             slant=-1.6, stretch=1.04, dry=0.16, title="right_top_col",
                             note="润泽 书 · 元曲 · 闺思", seal=78, seal_at="bottom_right"),
    # 051 四块玉·马嵬坡：龙藏行书压双线竖格，七句七列，题起左上竖
    "longcang_shuang": dict(cols_per_row=7, per_line=True, face_set="longcang_kai",
                            ink="#2b2620", grid="shuang", size=150, gap=182, colw=186,
                            slant=-1.8, stretch=1.02, dry=0.22, title="left_top_col",
                            note="润泽 书 · 元曲 · 马嵬", seal=82, seal_at="right_below"),
    # 050 殿前欢·观音山眠松：文楷压方格，九列单行，题压左侧竖列
    "wenkai_fang": dict(cols_per_row=9, per_line=True, face_set="wenkai",
                        ink="#32302a", grid="ge", size=132, gap=152, colw=168,
                        slant=-0.5, stretch=1.0, dry=0.08, title="bottom_center",
                        note="润泽 书 · 元曲 · 眠松", seal=80, seal_at="right_top"),
    # 049 山坡羊·燕子：志莽行书无格，十一列瘦排，题压左列上
    "zhimang_lie": dict(cols_per_row=11, per_line=True, face_set="zhimang",
                        ink="#23211c", grid=False, size=88, gap=106, colw=114,
                        slant=-1.4, stretch=1.06, dry=0.14, title="left_top_col",
                        note="润泽 书 · 元曲 · 燕子", seal=80, seal_at="right_below"),
    # 048 鹦鹉曲·山亭逸兴：龙藏压方格，八列大字，题压左上横排
    "longcang_fang": dict(cols_per_row=8, per_line=True, face_set="longcang_kai",
                          ink="#2a2c26", grid="ge", size=146, gap=168, colw=186,
                          slant=-1.2, stretch=1.04, dry=0.20, title="top_center",
                          note="润泽 书 · 元曲 · 山亭", seal=82, seal_at="left_below"),
    # 047 满庭芳·渔父词：小薇清楷压横格，十列单行，题压右上
    "xiaowei_shu47": dict(cols_per_row=10, per_line=True, face_set="xiaowei",
                          ink="#2e3330", grid="shu", size=96, gap=112, colw=128,
                          slant=-0.3, stretch=1.0, dry=0.06, title="top_right",
                          note="润泽 书 · 元曲 · 渔父", seal=80, seal_at="left_below"),
    # 046 折桂令·丙子游越怀古：行书无格，十一列瘦排，题压右下
    "xing_lie": dict(cols_per_row=11, per_line=True, face="xing", ink="#2c2a24",
                     grid=False, size=86, gap=104, colw=112, slant=-1.1,
                     stretch=1.06, dry=0.10, title="right_low",
                     note="润泽 书 · 元曲 · 怀古", seal=82, seal_at="left_top"),
    # 045 蟾宫曲·怀古：毛草作方格，十一列细排，题压左上竖列
    "kai_shu44": dict(cols_per_row=11, per_line=True, face="kai", ink="#33291f",
                      grid="shu", size=96, gap=112, colw=122, slant=-0.4,
                      stretch=1.0, dry=0.08, title="left_top_col",
                      note="润泽 书 · 元曲 · 怀古", seal=84, seal_at="right_below"),
    # 044 卖花声·怀古：马善政压方格，六列大字，题压中下横排
    "mashan_fang": dict(cols_per_row=6, per_line=True, face_set="mashan", ink="#2b2721",
                        grid="ge", size=176, gap=196, colw=214, slant=-0.6,
                        stretch=1.04, dry=0.12, title="bottom_center",
                        note="润泽 书 · 元曲 · 怀古", seal=88, seal_at="left_below"),
    # 043 山坡羊·北邙山怀古：文楷压竖格，八列，题压左上竖
    "wenkai_shu": dict(cols_per_row=8, per_line=True, face_set="wenkai", ink="#2f2b26",
                       grid="shu", size=136, gap=164, colw=170, slant=0.4,
                       stretch=1.0, dry=0.10, title="top_left_col",
                       note="润泽 书 · 元曲 · 北邙", seal=82, seal_at="bottom_right"),
    # 042 山坡羊·骊山怀古：小薇清楷压竖格，九列（末二句短），题压左中竖
    "xiaowei_shu": dict(cols_per_row=9, per_line=True, face_set="xiaowei", ink="#33302a",
                        grid="shu", size=132, gap=158, colw=164, slant=1.2,
                        stretch=1.0, dry=0.08, title="left_mid_col",
                        note="润泽 书 · 元曲 · 骊山", seal=80, seal_at="right_below"),
    # 041 山坡羊·潼关怀古：龙藏行书压竖格，八列（末二句短），题压右上竖
    "longcang_shu": dict(cols_per_row=8, per_line=True, face_set="longcang_kai", ink="#282420",
                         grid="shu", size=134, gap=168, colw=172, slant=-2.2,
                         stretch=1.0, dry=0.20, title="right_top_col",
                         note="润泽 书 · 元曲 · 怀古", seal=82, seal_at="left_below"),
    # 040 醉高歌·感怀：隶楷压横格，四句四列，大字，题压中上横排
    "li_kai_hang": dict(cols_per_row=4, per_line=True, face_set="mashan", ink="#2e2a22",
                        grid="heng", size=210, gap=230, colw=250, slant=0.6,
                        stretch=1.06, dry=0.12, title="top_center",
                        note="润泽 书 · 元曲 · 感怀", seal=92, seal_at="left_below"),
    # 039 沉醉东风·秋夜旅思：马善政压双线竖格，七句七列，题压左下竖
    "mashan_shuang": dict(cols_per_row=7, per_line=True, face_set="mashan", ink="#2b2620",
                          grid="shuang", size=142, gap=176, colw=180, slant=-0.8,
                          stretch=1.02, dry=0.10, title="bottom_left",
                          note="润泽 书 · 元曲 · 旅思", seal=82, seal_at="right_below"),
    # 038 寿阳曲·山市晴岚：文楷压方格，五句五列，题压右中
    "wenkai_ge": dict(cols_per_row=5, per_line=True, face_set="wenkai", ink="#2c2721",
                      grid="ge", size=146, gap=178, colw=200, slant=-1.4,
                      stretch=1.0, dry=0.14, title="right_center",
                      note="润泽 书 · 元曲 · 晴岚", seal=84, seal_at="left_below"),
    # 022 人月圆·山中书事：龙藏行书压横竹简，字稍散，题压左上
    "longcang_heng": dict(cols_per_row=6, per_line=True, face_set="longcang_kai", ink="#3a322e",
                          grid="heng", size=90, gap=122, colw=134, slant=-3.2,
                          stretch=1.0, dry=0.30, title="right_col",
                          note="润泽 书 · 元曲 · 山中", seal=86, seal_at="left_below"),
    # 021 沉醉东风·闲居：文楷无格宽行，字大而疏，题压左下，款起右腰
    "wenkai_kuan": dict(cols_per_row=7, per_line=True, face_set="wenkai", ink="#40362f",
                        grid=False, size=100, gap=136, colw=150, slant=-1.0, stretch=1.08,
                        dry=0.18, title="bottom_center", note="润泽 书 · 元曲 · 闲居",
                        seal=88, seal_at="left_below"),
    # 020 凭阑人·寄征衣：小薇清楷压横竹简，题竖列起右腰中段
    "xiaowei_heng2": dict(cols_per_row=4, per_line=True, face_set="xiaowei", ink="#3a3230", grid="heng",
                          size=96, gap=132, colw=140, slant=-1.2, stretch=1.04, dry=0.16,
                          title="right_center", note="润泽 书 · 元曲 · 征衣", seal=86,
                          seal_at="left_below"),
    # 019 水仙子·夜雨：刘建毛草压双线竖格，题竖列起右上腰
    "maocao_shuang": dict(cols_per_row=10, face_set="maocao", ink="#38302e", grid="shuang",
                          size=86, gap=118, colw=126, slant=-4.0, stretch=1.02, dry=0.44,
                          title="right_top_col", note="润泽 书 · 元曲 · 夜雨", seal=84,
                          seal_at="left_below"),
    # 018 折桂令·春情：志莽行书压横竹简界格，题压中上
    "zhimang_heng": dict(cols_per_row=8, face_set="zhimang", ink="#3d3330", grid="heng",
                         size=84, gap=112, colw=124, slant=-2.4, stretch=1.0, dry=0.3,
                         title="top_center", note="润泽 书 · 元曲 · 春情", seal=84,
                         seal_at="left_below"),
    # 017 十二月过尧民歌·别情：龙藏行书压方格，题压右下
    "longcang_ge": dict(cols_per_row=12, face_set="longcang_kai", ink="#3a3230", grid="ge", size=63, gap=88,
                        colw=104, slant=-3.0, stretch=0.99, dry=0.26, title="bottom_right",
                        note="润泽 书 · 元曲 · 别情", seal=82, seal_at="left_below"),
    # 016 沉醉东风·送别：文楷无格，题竖列起左上角，款在右列，印压左下
    "wenkai_kai": dict(face_set="wenkai", ink="#3b3230", grid=False, size=92, gap=120,
                       colw=136, slant=-1.6, stretch=1.0, dry=0.22, title="top_left_col",
                       note="润泽 书 · 元曲 · 送别", seal=86, seal_at="left_below"),
    # 015 四块玉·别情：小薇清楷压横界格，题竖列起中左腰，款在右列、印压左下
    "xiaowei_heng": dict(face_set="xiaowei", ink="#252a30", grid="heng", size=96, gap=124,
                         colw=146, slant=-0.6, stretch=1.0, dry=0.12, title="left_mid_col",
                         note="润泽 书 · 元曲 · 别情", seal=88, seal_at="right_top"),
    # 014 喜春来·春晚：马善政毛笔楷压双线界格，题横排压顶中央，款在右列
    "kai_shuang": dict(face="kai", ink="#26302e", grid="shuang", size=104, gap=128,
                       colw=152, slant=-1.0, stretch=1.0, dry=0.16, title="top_center",
                       note="润泽 书 · 元曲 · 春晚", seal=92, seal_at="right_top"),
    # 013 青哥儿·十二月：志莽行书暖墨、题压右上竖列、印在左下，末句三字留空
    "zhimang_top": dict(face_set="zhimang", ink="#3a2a24", grid=False, size=100, gap=126,
                        colw=148, slant=-3.4, stretch=1.02, dry=0.34, title="right_top_col",
                        note="润泽 书 · 元曲 · 十二月", seal=82, seal_at="left_below"),
    # 012 得胜乐·夏：马善政毛笔楷大字、竖界格、题横排压底边中央、款在右上
    "mashan_shu": dict(face_set="mashan", ink="#2e241c", grid=True, size=118, gap=136,
                       colw=160, slant=-1.6, stretch=1.04, dry=0.20, title="bottom_center",
                       note="润泽 书 · 元曲 · 得胜乐", seal=100, seal_at="right_top"),
    # 011 大德歌·冬：刘建毛草（狂草）大字、强行气、题竖列起右上腰，四时收束
    "cao_kuang": dict(face_set="maocao", ink="#2a2622", grid=False, size=98, gap=118,
                      colw=140, slant=-2.6, stretch=1.0, dry=0.14, title="right_center",
                      note="润泽 书 · 元曲 · 大德歌冬", seal=104, seal_at="left_below"),
    # 010 大德歌·秋：文楷压冷墨、飞白重（雨夜），题起左下竖列，另一路题头
    "wenkai_ye": dict(face_set="wenkai", ink="#20282e", grid=False, size=96, gap=120,
                      colw=140, slant=-1.2, stretch=1.0, dry=0.24, title="left_col_low",
                      note="润泽 书 · 元曲 · 大德歌秋", seal=96, seal_at="right_top"),
    # 009 大德歌·夏：清楷（站酷小薇）压方格界格，题头居中上，墨偏黛
    "xiao_wei_ge": dict(face_set="xiaowei", ink="#20242c", grid="ge", size=90, gap=106,
                        colw=126, slant=0.7, stretch=1.0, dry=0.10, title="center_top",
                        note="润泽 书 · 元曲 · 大德歌夏", seal=90, seal_at="left_below"),
    # 007 离愁：瘦长、行距最宽、留白最多；题名起右列半腰
    "shou_jin": dict(face="kai", ink="#3a3026", grid=False, size=88, gap=132,
                     colw=112, slant=-0.8, stretch=0.88, dry=0.26, title="right_low",
                     note="润泽 书 · 元曲 · 离愁", seal=74, seal_at="left_below"),
    # 006 鲁卿庵中：篆意方笔、界格只留横线（竹简）、题头压右上横排
    "zhuan_kai": dict(face="kai", ink="#2a3640", grid="heng", size=94, gap=112,
                      colw=130, slant=-1.4, stretch=1.06, dry=0.20, title="top_right",
                      note="润泽 书 · 元曲 · 庵中", seal=92, seal_at="left_below"),
    # 005 即事：方笔、纵长、无栏、题头压左下，款改右列
    "zhuang_kai": dict(face="kai", ink="#33251c", grid=False, size=100, gap=116,
                       colw=128, slant=-2.2, stretch=0.94, dry=0.12, title="bottom_left",
                       note="润泽 书 · 元曲 · 即事", seal=86, seal_at="right_top"),
}


def seal_inner(size=100):
    """朱文印（润泽二字），取 seal_svg 的内层，按需缩放。"""
    svg = seal_svg(size)
    return svg[svg.index('>') + 1:svg.rindex('</svg>')], size


def build(title, lines, out, style):
    st = STYLES[style] if isinstance(style, str) else style
    ink, paper = st["ink"], PAPER
    SIZE, GAP, COLW = st["size"], st["gap"], st["colw"]
    TOP, ML, MR = 190, 220, 200
    ROW_GAP = 100
    COLS_PER_ROW = int(st.get("cols_per_row", 7))
    rnd = random.Random(sum(ord(c) for c in title))

    f_x, f_k = Face(F_XING), Face(F_KAI)
    face_set = st.get("face_set")
    if face_set:
        faces = tuple(Face(p) for p in FACES[face_set])
    else:
        faces = (f_x, f_k) if st["face"] == "xing" else (f_k, f_x)

    if st.get("per_line"):
        clauses = [c.strip("，。？！； ") for c in lines if c.strip("，。？！； ")]
    else:
        clauses = [c for c in re.split(r"[，。？！；]", "".join(lines)) if c.strip()]
    if st.get("per_line"):
        cols = clauses
    else:
        cols, cur = [], ""
        for c in clauses:
            if cur and len(cur) + len(c) > 12:
                cols.append(cur); cur = c
            else:
                cur += c
        if cur:
            cols.append(cur)

    rows = [cols[i:i + COLS_PER_ROW] for i in range(0, len(cols), COLS_PER_ROW)]
    ncol = max(len(r) for r in rows)
    W = ML + ncol * COLW + MR
    rowh = [max(len(c) for c in r) * GAP + TOP + 140 for r in rows]
    H = sum(rowh) + ROW_GAP * (len(rows) - 1) + 96

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
             f'viewBox="0 0 {W} {H}" role="img" aria-label="{title} 毛笔书写本">',
             f'<rect width="{W}" height="{H}" fill="{paper}"/>']
    for y in range(0, H, 24):
        parts.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" '
                     f'stroke="#eee4d0" stroke-width="1"/>')

    glyph_id = [0]

    def emit(ch, cx, cy, box, fill=None, faces_=None):
        r = None
        for ff in (faces_ or faces):
            r = ff.sk(ch)
            if r:
                break
        if not r:
            return
        d, bb, adv = r
        k = box / max(bb[2] - bb[0], bb[3] - bb[1])
        gx, gy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
        col = fill or ink
        tr = (f'translate({cx - gx * k * st["stretch"]:.2f},{cy + gy * k:.2f}) '
              f'skewX({st["slant"]}) scale({k * st["stretch"]:.4f},{-k:.4f})')
        gid = f"g{glyph_id[0]}"; glyph_id[0] += 1
        parts.append(f'<g transform="{tr}">')
        parts.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4" '
                     f'stroke-opacity="0.10"/>')
        parts.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.6" '
                     f'stroke-opacity="0.22"/>')
        parts.append(f'<path d="{d}" fill="{col}"/>')
        if st["dry"] > 0:
            parts.append(f'<clipPath id="{gid}"><path d="{d}"/></clipPath>')
            parts.append(f'<g clip-path="url(#{gid})">')
            for _ in range(3):
                x1 = bb[0] + rnd.uniform(0.1, 0.8) * (bb[2] - bb[0])
                y1 = bb[1] + rnd.uniform(0.1, 0.9) * (bb[3] - bb[1])
                parts.append(f'<path d="M{x1:.0f} {y1:.0f} l{rnd.uniform(120, 300):.0f} '
                             f'{rnd.uniform(-40, 40):.0f}" stroke="{paper}" '
                             f'stroke-width="{rnd.uniform(9, 18):.0f}" '
                             f'opacity="{st["dry"] * 0.24:.2f}"/>')
            parts.append("</g>")
        parts.append("</g>")

    ytop = 0
    for ri, r in enumerate(rows):
        maxch = max(len(c) for c in r)
        y1, y2 = ytop + TOP - 46, ytop + TOP + maxch * GAP + 42
        if st["grid"] == "heng":
            yy = y1
            while yy <= y2:
                parts.append(f'<line x1="{ML - 24}" y1="{yy}" x2="{ML + ncol * COLW + 24}" '
                             f'y2="{yy}" stroke="{GRID}" stroke-width="1"/>')
                yy += SIZE + st["gap"] * 0.22
        elif st["grid"] == "shuang":
            for i in range(ncol + 1):
                x = ML + i * COLW
                for k in range(2):
                    xx = x + k * 14
                    parts.append(f'<line x1="{xx}" y1="{y1}" x2="{xx}" y2="{y2}" '
                                 f'stroke="#b9ab92" stroke-width="1.4" opacity="0.8"/>')
        elif st["grid"] == "ge":
            y1 = ytop + TOP - 4
            y2 = ytop + TOP + maxch * GAP + 4
            for i in range(ncol + 1):
                x = ML + i * COLW
                parts.append(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" '
                             f'stroke="{GRID}" stroke-width="1"/>')
            yy = y1
            while yy <= y2:
                parts.append(f'<line x1="{ML}" y1="{yy}" x2="{ML + ncol * COLW}" '
                             f'y2="{yy}" stroke="{GRID}" stroke-width="1.2" opacity="0.9"/>')
                yy += GAP
        elif st["grid"]:
            for i in range(ncol + 1):
                x = ML + i * COLW
                parts.append(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" '
                             f'stroke="{GRID}" stroke-width="1"/>')
        for i, c in enumerate(r):
            idx = ncol - 1 - i
            cx = ML + idx * COLW + COLW / 2
            for j, ch in enumerate(c):
                emit(ch, cx, ytop + TOP + j * GAP + SIZE / 2, SIZE)

    mode = st["title"]
    kai = (Face(F_KAI),)
    xing = (Face(F_XING),)
    if mode == "left_top":
        hx, hy = 48, TOP - 110
        for ch in title.split("·")[0]:
            emit(ch, hx, hy, 44, faces_=kai)
            hx += 48
        for i, ch in enumerate(title.split("·")[1].strip()):
            emit(ch, 48, hy + 56 + i * 40, 34, faces_=xing)
    elif mode == "right_col":
        tx = W - 70
        for i, ch in enumerate(title.replace("·", "　")):
            emit(ch, tx, 100 + i * 44, 38, faces_=kai + faces)
    elif mode == "right_low":
        tx = W - 64
        y0 = int(H * 0.40)
        for i, ch in enumerate(title):
            emit(ch, tx, y0 + i * 46, 40, faces_=kai)
    elif mode == "top_left_col":
        for i, ch in enumerate(title.replace("·", "　")):
            emit(ch, 96, 86 + i * 46, 40, faces_=faces)
    elif mode == "left_mid_col":
        tx, y0 = 92, int(H * 0.20)
        for i, ch in enumerate(title.replace("·", "　")):
            emit(ch, tx, y0 + i * 48, 40, faces_=faces)
    elif mode == "top_center":
        n = len(title.replace("·", "　"))
        hx = (W - n * 58) / 2.0
        for ch in title.replace("·", "　"):
            emit(ch, hx, 86, 46, faces_=faces)
            hx += 58
    elif mode == "right_top_col":
        tx = W - 84
        for i, ch in enumerate(title.replace("·", "　")):
            emit(ch, tx, 74 + i * 50, 44, faces_=faces)
    elif mode == "bottom_center":
        n = len(title.replace("·", "　"))
        hx = (W - n * 62) / 2.0
        for ch in title.replace("·", "　"):
            emit(ch, hx, H - 96, 48, faces_=faces)
            hx += 62
    elif mode == "right_center":
        tx, y0 = W - 92, int(H * 0.26)
        for i, ch in enumerate(title.replace("·", "　")):
            emit(ch, tx, y0 + i * 54, 50, faces_=xing)
    elif mode == "left_col_low":
        tx, y0 = 66, int(H * 0.50)
        for i, ch in enumerate(title.replace("·", "　")):
            emit(ch, tx, y0 + i * 50, 44, faces_=xing)
    elif mode == "top_right":
        n = len(title)
        hx = W - 40 - n * 50
        for ch in title:
            emit(ch, hx, 92, 44, faces_=xing)
            hx += 50
    elif mode == "bottom_left":
        hx = 60
        for ch in title:
            emit(ch, hx, H - 96, 48, faces_=xing)
            hx += 54
    elif mode == "bottom_right":
        n = len(title)
        hx = W - 34 - n * 52
        for ch in title:
            emit(ch, hx, H - 86, 46, faces_=xing)
            hx += 52
    else:
        chars = list(title)
        hx = (W - len(chars) * 64) / 2 + 30
        for ch in chars:
            emit(ch, hx, 100, 54, faces_=xing)
            hx += 64

    note, nx = st["note"], st.get("note_x", 76)
    ny0 = TOP + 60
    if st["title"] in ("top_right", "left_mid_col"):
        ny0 = 174
    if st["title"] == "top_left_col":
        ny0 = 200
    if st["title"] in ("bottom_right", "bottom_left"):
        ny0 = 60
    if st["title"] == "bottom_left":
        nx = W - 92
    if st["title"] in ("left_mid_col", "top_left_col"):
        nx = W - 92
    for i, ch in enumerate(note):
        emit(ch, nx, ny0 + i * 32, 25, fill="#544a3e", faces_=kai)
    seal_w = st["seal"]
    if st["title"] in ("left_mid_col", "top_left_col"):
        sx, sy = W - 132, (174 if st["title"] == "left_mid_col" else 200) + len(note) * 32 + 14
    elif st["title"] == "bottom_left":
        sx, sy = 62, H - 238
    elif st["seal_at"] == "right_top" and st["title"] == "bottom_right":
        sx, sy = W - 128, H - 250
    elif st["seal_at"] == "right_top":
        sx, sy = W - 156, 62
    else:
        sx, sy = nx - 50 * seal_w / 100, ny0 + len(note) * 32 + 18
    inner, base = seal_inner(int(seal_w))
    parts.append(f'<g transform="translate({sx:.2f},{sy:.2f}) scale({seal_w/base:.4f})">'
                 f'{inner}</g>')

    parts.append("</svg>")
    open(out, "w", encoding="utf-8").write("\n".join(parts))
    return out, (W, H)


if __name__ == "__main__":
    spec = importlib.util.spec_from_file_location("d1", os.path.join(ROOT, "scripts", "data_001_020.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    which = sys.argv[1:] or ["001", "002", "003"]
    per = {"001": "xing_yan", "002": "kai_shu", "003": "xing_mild", "004": "li_kai",
           "005": "zhuang_kai", "006": "zhuan_kai", "007": "shou_jin",
           "008": "longcang_hang",
           "009": "xiao_wei_ge",
           "010": "wenkai_ye",
           "011": "cao_kuang",
           "012": "mashan_shu",
           "013": "zhimang_top",
           "014": "kai_shuang",
           "015": "xiaowei_heng",
           "016": "wenkai_kai",
           "017": "longcang_ge",
           "018": "zhimang_heng",
           "019": "maocao_shuang",
           "020": "xiaowei_heng2",
           "021": "wenkai_kuan",
           "022": "longcang_heng",
           "023": "xiaowei_ge",
           "024": "wenkai_shuang",
           "025": "mashan_ge",
           "026": "xiaowei_shuang",
           "027": "zhimang_shu",
           "028": "wenkai_hang",
           "029": "longcang_da",
           "030": "mashan_heng",
           "031": "xiaowei_hang",
           "032": "wenkai_da",
           "033": "zhimang_da",
           "034": "longcang_dage",
           "035": "xiaowei_da",
           "036": "zhimang_ge",
           "037": "mashan_da",
           "038": "wenkai_ge",
           "039": "mashan_shuang",
           "040": "li_kai_hang",
           "041": "longcang_shu",
           "042": "xiaowei_shu",
           "043": "wenkai_shu",
           "044": "mashan_fang",
           "045": "kai_shu44",
           "046": "xing_lie",
           "047": "xiaowei_shu47",
           "048": "longcang_fang",
           "049": "zhimang_lie",
           "050": "wenkai_fang", "051": "longcang_shuang", "052": "zhimang_shuang52", "053": "mashan_low53", "054": "zhimang_ge54", "055": "xiaowei_big55", "056": "wenkai_heng56", "057": "xiaowei_heng57", "058": "mashan_shu58", "059": "zhimang_shu59", "060": "longcang_heng60", "061": "wenkai_shu61", "062": "xiaowei_ge62", "063": "wenkai_none63", "064": "zhimang_none64", "065": "mashan_heng65", "066": "wenkai_shuang66", "067": "longcang_none67", "068": "longcang_ge68", "069": "wenkai_ge69", "070": "mashan_none70", "071": "wenkai_ge71", "072": "mashan_kuan72", "073": "zhimang_shu73", "074": "wenkai_shuang74", "075": "mashan_shu75", "076": "longcang_shuang76", "077": "zhimang_ge77", "078": "wenkai_none78", "079": "mashan_shuang79", "080": "mashan_ge80"}
    for d in m.LESSONS:
        no = f"{d['no']:03d}"
        if no not in which:
            continue
        style = per.get(no, "xing_mild")
        for dst in (os.path.join(ROOT, "图", f"书法-第{no}课.svg"),
                    os.path.join(ROOT, "docs", "img", f"shufa{no}.svg")):
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            p, wh = build(d["title"], d.get("cal_lines") or d["lines"], dst, style)
            print("ok", os.path.basename(p), style, wh, f"{os.path.getsize(p)//1024}KB")
