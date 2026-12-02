# TRR — Thermal Renderer for Robot

[项目网站](https://beveryang.github.io/TRR-Thermal-Renderer-for-Robot/)

TRR 模拟机器人操作中的温度变化，生成同步可见光、热红外与数值温度观测。

## 当前演示

- 热风揭海报：24秒 RGB-T 并排演示。
- 多品种 PCB 混线返修、月面装配、复杂焊接、隧道救援、轨道维修。

页面支持中文与英文，场景视频由用户主动播放。

## 本地预览与维护

运行 `python -m http.server 8765 --bind 127.0.0.1`，打开 `http://127.0.0.1:8765/`。

首页生成源为 `tools/build_site.py`，样式为 `assets/css/site.css`，交互为 `assets/js/site.js`。日常任务配置为 `assets/js/demo-config.js`，生成器保留已有配置。场景视频与来源见 `assets/demos/manifest.json`。

## 联系

Biwen Yang：biwen.yang@bit.edu.cn  
Ruiheng Zhang：ruiheng.zhang@bit.edu.cn

Beijing Institute of Technology · Chizhi Lab
