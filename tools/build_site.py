from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]
ROOT.mkdir(exist_ok=True)
(ROOT/'assets/css').mkdir(parents=True, exist_ok=True)
(ROOT/'assets/js').mkdir(parents=True, exist_ok=True)
(ROOT/'assets/demos').mkdir(parents=True, exist_ok=True)

def t(zh, en, tag='span', cls=''):
    class_attr = f' class="{cls}"' if cls else ''
    return f'<{tag}{class_attr} data-zh="{escape(zh, quote=True)}" data-en="{escape(en, quote=True)}">{zh}</{tag}>'

scenes = [
 ('pcb-rework','PCB 返修','PCB rework','多品种 PCB 混线返修','High-mix PCB rework','板型、元件布局与散热条件随任务变化，固定流程和加热曲线难以通用。温度具身智能的目标，是让机器人根据现场 PCB 结构与温度反馈动态调整加热策略，适应板型切换与随机到达的返修任务。','Board designs, component layouts and heat dissipation vary between jobs, so a fixed procedure and heating profile cannot serve every board. Temperature-aware embodied intelligence aims to adapt heating to the current PCB structure and temperature feedback, accommodating different boards and jobs arriving in any order.'),
 ('moon','月面装配','Lunar assembly','先降温，再装配。','Cool first. Then assemble.','温度改变零件的配合条件。观察局部降温后，装配过程如何变化。','Temperature changes how parts fit. Observe assembly after local cooling.'),
 ('weld','复杂焊接','Complex welding','沿着焊缝，调整热输入。','Adapt heat along the seam.','结构与散热条件不同，观察功率、角度和进给速度对温度的影响。','Explore how power, angle and feed rate affect temperature across different structures.'),
 ('tunnel','隧道救援','Tunnel rescue','动手之前，多看一层。','Look deeper before acting.','结合可见光与热观测，分析事故车辆中可行的破拆区域。','Use visible and thermal observations to examine possible cutting regions in a damaged vehicle.'),
 ('orbital','轨道维修','Orbital repair','先处理冻结，再尝试展开。','Warm the mechanism. Try again.','观察局部加热后的冻结机构，以及限力条件下的再次操作。','Observe a frozen mechanism after local heating and another force-limited attempt.')
]

nav = ''.join(f'<a href="#{id}">{t(zh,en)}</a>' for id,zh,en in [('label-demo','温度与动作','Temperature & action'),('scenarios','任务场景','Scenarios'),('platform','工作流程','Workflow')])
tabs = ''.join(f'<button class="scene-tab" id="tab-{s[0]}" role="tab" aria-controls="panel-{s[0]}" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}" data-scene="{s[0]}"><img src="assets/demos/{s[0]}.jpg" alt="" loading="lazy">{t(s[1],s[2])}</button>' for i,s in enumerate(scenes))
panels = ''.join(f'''<article id="panel-{s[0]}" class="scene-panel" role="tabpanel" aria-labelledby="tab-{s[0]}" {"hidden" if i else ""}>
 <div class="scene-player"><video controls playsinline preload="none" poster="assets/demos/{s[0]}.jpg" data-src="assets/demos/{s[0]}.mp4" aria-label="{s[1]}" data-aria-zh="{s[1]}" data-aria-en="{s[2]}"></video></div>
 <div class="scene-caption">{t(s[3],s[4],'h3')}{t(s[5],s[6],'p') if s[0] != 'orbital' else ''}</div></article>''' for i,s in enumerate(scenes))

html = f'''<!doctype html>
<html lang="zh-CN">
<head>
 <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
 <title>TRR · 进入热世界</title>
 <meta name="description" content="TRR：面向机器人操作的温度仿真器。模拟操作中的温度变化，生成同步的可见光与热红外观测。">
 <meta name="theme-color" content="#101113">
 <link rel="canonical" href="https://beveryang.github.io/TRR-Thermal-Renderer-for-Robot/">
 <meta property="og:title" content="TRR · 进入热世界">
 <meta property="og:description" content="机器人需要学会温度，利用温度。探索 TRR 的温度仿真与机器人操作场景。">
 <meta property="og:type" content="website"><meta property="og:image" content="https://beveryang.github.io/TRR-Thermal-Renderer-for-Robot/assets/trr-overview.png">
 <meta name="twitter:card" content="summary_large_image">
 <link rel="icon" href="assets/trr-logo.png">
 <link rel="stylesheet" href="assets/css/site.css?v=20261130-2">
 <script src="assets/js/demo-config.js?v=20261130-1" defer></script>
 <script src="assets/js/site.js?v=20261130-1" defer></script>
</head>
<body>
 <a class="skip-link" href="#main">{t('跳到正文','Skip to content')}</a>
 <header class="nav"><div class="nav-inner">
  <a class="brand" href="#overview" aria-label="TRR"><img src="assets/thermal-mark.svg" alt="" width="28" height="28"><strong>TRR<span class="brand-period">.</span></strong></a>
  <nav aria-label="页面导航" data-aria-zh="页面导航" data-aria-en="Page navigation">{nav}</nav>
  <div class="nav-actions"><button id="language" type="button" aria-label="Switch to English">EN</button><a class="nav-github" href="https://github.com/BeverYang/TRR-Thermal-Renderer-for-Robot" target="_blank" rel="noopener">GitHub</a></div>
 </div></header>
 <main id="main">
  <section class="hero wrap" id="overview">
   <div class="hero-topline"><span class="eyebrow-right">{t('从看见温度，到利用温度','FROM SENSING TO ACTING')}</span></div>
   <div class="hero-grid">
    <div class="hero-copy"><div class="hero-lockup"><div class="wordmark" aria-hidden="true">TRR<span>.</span></div><span class="hero-fullname">THERMAL RENDERER FOR ROBOT</span></div>
     {t('进入热世界。','Enter the thermal world.','h1')}
     {t('面向机器人操作的温度仿真器。模拟操作中的温度变化，生成同步的可见光与热红外观测。','A temperature simulator for robot manipulation. Simulate temperature changes during interaction, with synchronized RGB and thermal observations.','p','hero-description')}
    </div>
    <div class="hero-observatory">
     <div class="orbit orbit-one"></div><div class="orbit orbit-two"></div><div class="orbit orbit-three"></div>
     <div class="observation-card rgb-card"><div class="media-label"><span>RGB</span>{t('看见场景','THE VISIBLE SCENE')}</div><img src="assets/sequence/transfer-rgb-4.png" alt="工件转移后的可见光观测" data-alt-zh="工件转移后的可见光观测" data-alt-en="RGB observation after transferring the workpiece" fetchpriority="high"></div>
     <div class="observation-card thermal-card"><div class="media-label"><span>THERMAL</span>{t('看见温度','THE THERMAL VIEW')}</div><img src="assets/sequence/transfer-thermal-4.png" alt="同一时刻的热观测" data-alt-zh="同一时刻的热观测" data-alt-en="Thermal observation at the same instant" fetchpriority="high"></div>
    </div>
   </div>
  </section>

  <section class="demo-section" id="label-demo"><div class="wrap demo-grid">
   <div class="demo-copy"><p class="eyebrow accent">{t('一个日常任务','A SIMPLE EVERYDAY TASK')}</p>
    <h2>{t('机器人需要学会温度，','Robots need to understand temperature,')}<br>{t('利用温度','and use it.','span','accent')}</h2>
    {t('温度既是动作的条件，也是动作的结果和历史','Temperature shapes an action, changes with it, and records what happened.','p','demo-subtitle')}
    {t('揭下一张海报，需要先把胶层加热。机器人用热风来回扫过海报，根据温度分布补热冷区；复查加热状态后，再逐步揭下海报。','To remove a poster, first warm the adhesive. The robot sweeps hot air over the poster and reheats cooler areas according to the temperature distribution. After checking the heating state, it gradually peels the poster away.','p','demo-description')}
   </div>
   <figure class="label-demo-frame">
    <div class="demo-toolbar"><span>{t('热风揭海报','HOT-AIR POSTER REMOVAL')}</span><span class="demo-status" id="demo-status">{t('仿真演示','SIMULATION DEMO')}</span></div>
    <div class="label-stage" id="label-stage"><img class="label-placeholder" id="label-placeholder" src="assets/demos/sticky-lesson-r13.jpg" alt="热风加热海报的同步可见光与红外画面" data-alt-zh="热风加热海报的同步可见光与红外画面" data-alt-en="Synchronized RGB and infrared views of hot-air poster heating">
     <video id="label-video" controls playsinline preload="none" hidden aria-label="热风揭海报仿真演示" data-aria-zh="热风揭海报仿真演示" data-aria-en="Hot-air poster removal simulation"></video>
     <div class="placeholder-caption" id="placeholder-caption" hidden>{t('演示封面','DEMO POSTER','span')}{t('视频暂不可用，请稍后重试','Video unavailable. Please try again later.','strong')}</div>
    </div>
   </figure>
  </div></section>

  <section class="section wrap" id="scenarios">
   <header class="section-heading"><div>{t('把温度带进任务，从工作台，到更远的地方。','Temperature in action, from the workbench to worlds beyond.','h2')}</div></header>
   <div class="scenario-browser"><div class="scenario-panels">{panels}</div><div class="scene-tabs" role="tablist" aria-label="选择任务场景" data-aria-zh="选择任务场景" data-aria-en="Choose a scenario">{tabs}</div></div>
  </section>

  <section class="history-section" id="interaction"><div class="wrap">
   <header class="section-heading"><div><p class="eyebrow">{t('再看一次接触','A CLOSER LOOK AT CONTACT')}</p>{t('物体移开了，温度还在变化。','The object moves. The temperature keeps changing.','h2')}</div></header>
   <div class="history-layout">
    <div class="history-view"><div class="media-label"><span>RGB / THERMAL</span><output id="frame-time">171.8 s</output></div>
     <div class="paired-observations"><figure><img id="compare-rgb" src="assets/sequence/transfer-rgb-1.png" alt="可见光观测" data-alt-zh="可见光观测" data-alt-en="RGB observation" loading="lazy"><figcaption>RGB</figcaption></figure><figure><img id="compare-thermal" src="assets/sequence/transfer-thermal-1.png" alt="热红外观测" data-alt-zh="热红外观测" data-alt-en="Thermal observation" loading="lazy"><figcaption>THERMAL</figcaption></figure></div>
     {t('选择右侧时刻，查看对应的两种观测。','Choose an instant to inspect both observations.','p','paired-note')}
    </div>
    <div class="history-controls"><p class="eyebrow">{t('选择一个时刻','CHOOSE AN INSTANT')}</p>
     {''.join(f'<button type="button" class="frame-button" data-frame="{i}" aria-pressed="{str(i==1).lower()}">{t(zh,en)}<span>{time} s</span></button>' for i,zh,en,time in [(1,'抓取 A','Grasp A','171.8'),(2,'放置 B','Place at B','179.0'),(3,'再次抓持','Grasp again','215.0'),(4,'观察余热','Residual heat','279.8')])}
     <details class="full-demo"><summary>{t('观看完整热交互视频','Watch the thermal interaction')}</summary><video controls playsinline preload="none" poster="assets/thermal-history-poster.jpg" data-src="assets/thermal-history-demo.mp4" aria-label="热交互视频" data-aria-zh="热交互视频" data-aria-en="Thermal interaction video"></video></details>
    </div>
   </div>
  </div></section>

  <section class="section wrap" id="platform">
   <header class="section-heading"><div><p class="eyebrow">{t('TRR 如何工作','HOW TRR WORKS')}</p>{t('把操作过程，变成可观察的数据。','Turn interactions into observations.','h2')}</div></header>
   <div class="workflow">
    <article><div class="workflow-icon"><svg viewBox="0 0 80 64" aria-hidden="true"><path d="m12 24 28-15 28 15-28 16zM12 24v24l28 15 28-15V24M40 40v23"/></svg></div>{t('配置场景','Configure','h3')}{t('机器人、工件、材料、相机与初始温度。','Robots, objects, materials, cameras and initial temperatures.','p')}</article>
    <article><div class="workflow-icon"><svg viewBox="0 0 80 64" aria-hidden="true"><path d="M16 56h32M26 56V40l24-17-9-15M50 23l13 8 4 14M60 45h14M60 45v9m14-9v9"/><circle cx="26" cy="40" r="5"/><circle cx="50" cy="23" r="5"/></svg></div>{t('执行操作','Interact','h3')}{t('抓取、接触、移动，或对目标区域加热。','Grasp, make contact, move or heat a target region.','p')}</article>
    <article><div class="workflow-icon"><svg viewBox="0 0 80 64" aria-hidden="true"><path d="M14 48c8-25 15 14 23-11s14 14 28-21M14 36c8-25 15 14 23-11s14 14 28-21M14 60c8-25 15 14 23-11s14 14 28-21"/></svg></div>{t('计算热状态','Simulate','h3')}{t('跟随操作，模拟升温、传热与冷却。','Simulate heating, heat transfer and cooling as the robot acts.','p')}</article>
    <article><div class="workflow-icon"><svg viewBox="0 0 80 64" aria-hidden="true"><rect x="8" y="8" width="46" height="32" rx="3"/><path d="M26 40v15m-10 0h28"/><rect x="34" y="23" width="38" height="30" rx="3"/></svg></div>{t('获取同步观测','Observe','h3')}{t('记录可见光、热红外与对应操作信息。','Record RGB, thermal views and corresponding action information.','p')}</article>
   </div>
   <div class="product-note" id="product">{t('围绕具体任务组织仿真数据，分析不同操作条件下的过程，为策略训练与评估提供观测。','Organize simulation data around a task, study different operating conditions, and provide observations for policy training and evaluation.','p')}</div>
  </section>

  <section class="resources-section" id="resources"><div class="wrap">
   <div class="resource-heading" id="evidence"><p class="eyebrow">{t('继续探索','EXPLORE FURTHER')}</p>{t('从这里，深入 TRR。','Take a closer look at TRR.','h2')}</div>
   <div class="resource-grid"><a href="https://arxiv.org/html/2611.20792v1" target="_blank" rel="noopener"><span class="resource-type">RESEARCH</span>{t('阅读论文','Read the paper','h3')}{t('研究方法、实验设置与验证结果。','Methods, experimental setup and validation results.','p')}<span class="resource-bottom">arXiv · 2611.20792</span></a><a href="https://github.com/BeverYang/TRR-Thermal-Renderer-for-Robot" target="_blank" rel="noopener"><span class="resource-type">PROJECT</span>{t('项目与公开资料','Project & resources','h3')}{t('访问 GitHub 项目，查看公开资料与更新。','Visit the GitHub project for public resources and updates.','p')}<span class="resource-bottom">GitHub · BeverYang / TRR</span></a></div>
   <div class="team"><div class="team-logos"><img src="assets/bit-logo-mono.png" alt="北京理工大学" data-alt-zh="北京理工大学" data-alt-en="Beijing Institute of Technology" loading="lazy"><img src="assets/chizhi-brand.png" alt="炽智实验室" data-alt-zh="炽智实验室" data-alt-en="CHIZHI LAB" loading="lazy"></div><div>{t('北京理工大学 · 炽智实验室','Beijing Institute of Technology · CHIZHI LAB','h3')}<p>Biwen Yang, Zhe Cao, Jin Zhang, Haoyang Sun, Zonglu Hu, Jintao Zhao, Zhehao Zhang, Kaizheng Chen, Chengyi Liu, Chengyu Wei, Siyuan Wu, Ruiheng Zhang</p>{t('通讯作者：Ruiheng Zhang','Corresponding author: Ruiheng Zhang','p','corresponding')}<div class="team-contact"><a href="mailto:biwen.yang@bit.edu.cn"><span>Biwen Yang</span>biwen.yang@bit.edu.cn</a><a href="mailto:ruiheng.zhang@bit.edu.cn"><span>Ruiheng Zhang</span>ruiheng.zhang@bit.edu.cn</a></div></div></div>
  </div></section>
 </main>
 <footer class="wrap footer"><a class="footer-logo" href="#overview">TRR<span>.</span></a><span>Thermal Renderer for Robot</span><a href="#overview">{t('回到顶部','Back to top')}</a></footer>
 <noscript><style>.scene-panel[hidden]{{display:block;margin-top:2rem}}.scene-tabs,.history-controls,.range-label,#compare-range,#language{{display:none}}.comparison-overlay,.comparison-line{{display:none}}</style><p class="wrap">启用 JavaScript 可切换语言和使用交互演示。Enable JavaScript for interactive controls.</p></noscript>
</body></html>'''
(ROOT/'index.html').write_text(html,encoding='utf-8')
if not (ROOT/'assets/js/demo-config.js').exists():
    (ROOT/'assets/js/demo-config.js').write_text('''// Add a local MP4 path and poster when the Blender demo is ready.
    // Example: video: "assets/demos/label-removal.mp4"
    window.TRR_LABEL_DEMO = {
      video: "",
      poster: "",
      title: { zh: "热风揭标签", en: "Hot-air label removal" }
    };
    ''',encoding='utf-8')
print(ROOT)
