# 润泽说 道可道之弟子规

三字韵语的蒙学读本：全卷八章、三百六十句、四十七课，一课八句。儿童版与家长版对读，一课一主图、一课一书法栏。

- 站点：https://q1z2q3-debug.github.io/daokedao-dizigui/
- 章节：总叙（001）／入则孝（002–008）／出则弟（009–014）／谨（015–023）／信（024–031）／泛爱众（032–039）／亲仁（040–041）／余力学文（042–047）
- 进度：**001–047 全卷上线**，四十七课、三百六十句、七章；目录七辑，附录四则。
- 跟读音频：**47 课全部上线**（每课原文分四段，章末课两段，段间留白 2.2 秒，课页内嵌播放器）。
- 图法：001–014 为 v1（`scripts/dzg_scene.py`）；015 起为 v2（`scripts/dzg_scene2.py`，透视＋厚度＋影子＋光＋褶）。
- 体例：见 `book/选目.md`。凡涉旧礼处，页上另立「分寸与边界」。

## 构建

```bash
python3 scripts/scenes.py 001      # 主图 v1（001–014）
python3 scripts/scenes2.py 015     # 主图 v2（015 起）
python3 scripts/do_calligraphy.py  # 书法栏（docs/img/shufaNNN.svg）
python3 scripts/build_songci.py     # 课页与首页
python3 scripts/build_toc.py        # 目录
python3 scripts/embed_fonts.py      # 字体子集
```

## 许可

正文、课页、释义、主图、书法栏：CC BY-NC-SA 4.0；`scripts/`：MIT。字体不随本库再授权（MaShanZheng、ZhiMangXing、LiuJianMaoCao、LongCang、ZCOOLXiaoWei、LXGW WenKai、Andika 各依其原许可）。

## 安卓安装包

[`docs/dl/daokedao-dizigui-v1.1.2.apk`](docs/dl/daokedao-dizigui-v1.1.2.apk)（20 MB，零权限，断网可读可听；校验见 [`docs/dl/SHA256SUMS.txt`](docs/dl/SHA256SUMS.txt)）。
