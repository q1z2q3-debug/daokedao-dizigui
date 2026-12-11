# 补录清单 · 弟子规蒙学（1.0.9）

跟读轨四十七课已齐。合成音在两处多音字上读不稳，机器重录六次、参考重录、尾字拼接均未奏效，
改由真人补录这两句。补录后按下面的门槛处理，替换掉原音轨即可，课页与播放器无需改动。

## 要补的两句

| 课 | 句 | 字 | 应为 | 现状 |
|---|---|---|---|---|
| 029 信·六 | 损友来，益友却。 | 却 | què（退开），第四声 | 合成音读成 qù |
| 042 余力学文·一 | 不力行，但学文。长浮华，成何人。 | 长 | zhǎng（增长） | 疑似读对，ASR 记「蒋」，待听辨确认 |

## 录音门槛

- 单声道，44.1 kHz 或 48 kHz，wav；安静室内，无底噪、无混响、无伴奏。
- 一段读完整句（八句一课的四段分法不用管，补录按「半联十二字」为单位即可）：
  - 029 补「损友来，益友却。」六字；
  - 042 补「长浮华，成何人。」六字（若只改一个字，也可整句重读，更稳妥）。
- 语速照本卷口径：约 0.85 秒/字，句内两个三字短语之间停半拍。
- 峰值不超过 −1.4 dBFS，均值落在 −19.6 dBFS 上下（脚本会自动补增益，不必自己压）。
- 前后各留 0.4 秒静音。

## 替换

```bash
cd 弟子规蒙学
python3 scripts/audio_replace.py 029 补录/029-却.wav --title "信·六"
python3 scripts/audio_replace.py 042 补录/042-长.wav --title "余力学文·一"
python3 scripts/build_songci.py && python3 scripts/embed_fonts.py
git add -A && git commit -m "补录 029/042 真人读音" && git push
```

脚本做三件事：highpass 70、按均值 −19.6 dBFS 补增益、alimiter(0.85, level=false)，
再以 96k mp3 覆盖 `音频/第NNN课-*-朗诵.mp3`；课页播放器带 `?v=VERSION`，重建即取新文件。

## 替换后要做的核验

1. `mediakit-cli video asr-subtitles --audio-url <文件> --language cmn-Hans-CN`，
   029 应出「益友却」，042 应出「长浮华」而不再是「蒋」。
2. `curl -s -o /dev/null -w '%{http_code}' .../docs/audio/lesson029.mp3` 等 30–45 秒冷启动，
   200 或 Range 206 为过。
3. 课页 `audnote` 那行提示在补录达标后可以撤掉（在 data 文件里删 `audio_note` 字段即可）。
