from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
ROOT.mkdir(exist_ok=True)
(ROOT/'assets/css').mkdir(parents=True, exist_ok=True)
(ROOT/'assets/js').mkdir(parents=True, exist_ok=True)
(ROOT/'assets/demos').mkdir(parents=True, exist_ok=True)

def t(zh, en, tag='span', cls=''):
    class_attr = f' class="{cls}"' if cls else ''
    return f'<{tag}{class_attr} data-zh="{escape(zh, quote=True)}" data-en="{escape(en, quote=True)}">{escape(zh)}</{tag}>'

scenes = [
    ('pcb-rework', 'PCB 返修', 'PCB rework',
     '多品种 PCB 混线返修', 'High-mix PCB rework',
     '返修线上，板子按送修顺序到达。换了板型，周围元件的布局和散热条件也变了。照上一块板的程序加热，焊点可能还没到拆卸温度。片中的机器人按温度判断何时取下芯片。我们希望它还能根据每块板的布局和升温情况，调整加热位置和时长。',
     'Boards can arrive in any order. A heating profile that works for one layout may leave the solder too cool on the next. In this simulation a temperature threshold determines when to lift the chip. Our goal is to adapt where and how long to heat each board using its layout and temperature feedback.'),
    ('moon', '月面装配', 'Lunar assembly',
     '局部降温后的装配', 'Fitting a part after local cooling',
     '零件受热膨胀，原本能装进去的地方可能就卡住了。看机器人给零件局部降温后，怎样再次尝试装配。',
     'A part that expands as it warms can get stuck. Watch the robot cool it locally before trying the fit again.'),
    ('weld', '复杂焊接', 'Welding',
     '焊缝各处的散热差异', 'Heat loss along a weld',
     '沿着焊缝走，工件各处的散热速度并不一样。对照右侧热像，可以看到焊枪的功率、角度和移动速度怎样影响受热范围。',
     'Heat dissipates at different rates along the joint. The thermal view shows how torch power, angle and travel speed affect the heated area.'),
    ('tunnel', '隧道救援', 'Tunnel rescue',
     '事故车辆的破拆选点', 'Choosing where to cut',
     '车身外观很难透露哪里还在发热。把热像和车身结构对照起来，机器人就多了一条判断破拆位置的依据。',
     'Hot spots can be hard to spot on the vehicle body. The simulation pairs a thermal view with visible structural details to inform the choice of a cutting location.'),
    ('orbital', '轨道维修', 'Orbital repair',
     '局部加热后重新展开冻结机构', 'Deploying a frozen mechanism after local heating', '', '')
]

links = [('label-demo','揭海报','Poster removal'), ('scenarios','任务演示','Simulations'),
         ('platform','仿真原理','How it works'), ('resources','论文与团队','Paper & team')]
nav = ''.join(f'<a href="#{anchor}">{t(zh,en)}</a>' for anchor,zh,en in links)
tabs = ''.join(f'<button class="scene-tab" id="tab-{s[0]}" role="tab" aria-controls="panel-{s[0]}" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}" data-scene="{s[0]}">{t(s[1],s[2])}</button>' for i,s in enumerate(scenes))
panels = ''.join(f'''<article id="panel-{s[0]}" class="scene-panel" role="tabpanel" aria-labelledby="tab-{s[0]}" {"hidden" if i else ""}>
 <video controls playsinline preload="none" poster="assets/demos/{s[0]}.jpg" src="assets/demos/{s[0]}.mp4" aria-label="{s[1]}" data-aria-zh="{s[1]}" data-aria-en="{s[2]}"></video>
 <div class="scene-caption">{t(s[3],s[4],'h3')}{t(s[5],s[6],'p') if s[5] else ''}</div>
</article>''' for i,s in enumerate(scenes))

# Simulation time is accelerated between moves. These frame numbers refer to the 24 fps video.
moments = [(276, '171.8', '夹住工件', 'Grasp the part'),
           (449, '179.0', '放在第二块板上', 'Set it down'),
           (654, '215.0', '再次夹住工件', 'Grasp it again'),
           (828, '279.8', '查看两处余热', 'Compare heat traces')]
jumps = ''.join(f'<button type="button" data-frame="{frame}"><span>{time} s</span>{t(zh,en)}</button>' for frame,time,zh,en in moments)

html = f'''<!doctype html>
<html lang="zh-CN">
<head>
 <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
 <title>TRR · 进入热世界</title>
 <meta name="description" content="TRR：面向机器人操作的温度仿真器。模拟操作中的温度变化，生成同步的可见光与热红外观测。">
 <meta name="theme-color" content="#101113">
 <link rel="canonical" href="https://beveryang.github.io/TRR-Thermal-Renderer-for-Robot/">
 <meta property="og:title" content="TRR · 进入热世界">
 <meta property="og:description" content="TRR 模拟机器人操作中的温度变化，同步输出可见光图像、热红外图像和温度数据。">
 <meta property="og:type" content="website"><meta property="og:image" content="https://beveryang.github.io/TRR-Thermal-Renderer-for-Robot/assets/trr-overview.png">
 <meta name="twitter:card" content="summary_large_image">
 <link rel="icon" href="assets/trr-logo.png">
 <link rel="stylesheet" href="assets/css/site.css?v=20261212">
 <script src="assets/js/demo-config.js?v=20261212" defer></script>
 <script src="assets/js/site.js?v=20261212" defer></script>
</head>
<body>
 <a class="skip-link" href="#main">{t('跳到正文','Skip to content')}</a>
 <header class="nav"><div class="nav-inner">
  <a class="brand" href="#overview" aria-label="TRR"><img src="assets/thermal-mark.svg" alt="" width="28" height="28">{t('北京理工大学 · 炽智实验室','BIT · Chizhi Lab')}</a>
  <button type="button" class="menu" aria-expanded="false" aria-controls="sections">{t('目录','Menu')}</button>
  <nav id="sections" aria-label="页面导航" data-aria-zh="页面导航" data-aria-en="Page navigation">{nav}</nav>
  <div class="nav-actions"><a href="https://github.com/BeverYang/TRR-Thermal-Renderer-for-Robot" target="_blank" rel="noopener">GitHub <span aria-hidden="true">↗</span></a><button id="language" type="button" aria-label="Switch to English">EN</button></div>
 </div></header>
 <main id="main">
  <section class="hero wrap" id="overview">
   <div class="hero-copy">
    <div class="hero-lockup"><div class="wordmark" aria-hidden="true">TRR<span>.</span></div><span class="hero-fullname" lang="en">THERMAL RENDERER FOR ROBOT</span></div>
    {t('进入热世界。','Enter the thermal world.','h1')}
    {t('TRR 是面向机器人操作的温度仿真器。机器人移动热风枪时，TRR 会计算工件各处的温度变化，同步生成可见光图像和热红外图像。','TRR simulates temperature during robot manipulation. As the robot moves a hot-air nozzle, TRR computes how the part heats up and renders synchronized RGB and thermal images.','p','hero-description')}
   </div>
   <figure class="comparison">
    <div class="split">
     <img class="infrared" src="assets/demos/pcb-rework.jpg" alt="" fetchpriority="high">
     <div class="visible"><img src="assets/demos/pcb-rework.jpg" alt=""></div>
     <span class="handle" aria-hidden="true"><svg width="40" height="40" viewBox="0 0 40 40"><path d="m16 15-5 5 5 5m8-10 5 5-5 5" stroke="currentColor" stroke-width="2" fill="none"/></svg></span>
     <input type="range" min="0" max="100" value="46" aria-label="调整 PCB 可见光与热红外分界线" data-aria-zh="调整 PCB 可见光与热红外分界线" data-aria-en="Compare RGB and thermal views of the chip">
    </div>
    <figcaption>{t('可见光','RGB')}{t('拖动分界线，对照芯片受热区域','Drag to compare the heated area')}{t('热红外','Thermal')}</figcaption>
   </figure>
  </section>
  <section class="wrap demo-grid" id="label-demo">
   <div class="demo-title">
    {t('一个日常任务','An everyday task','p','kicker')}
    <h2>{t('机器人需要学会温度，','Robots need to understand temperature, ')}<br>{t('利用温度','and use it.')}</h2>
   </div>
   <div class="demo-copy">
    {t('温度既是动作的条件，也是动作的结果和历史','Temperature shapes an action and holds a record of what that action changed.','p','demo-subtitle')}
    {t('热风枪扫过一遍，海报看起来没什么变化。右边的热像却显示，有些地方还不够热。机器人对着这些地方再吹一遍，等胶软了再把海报揭下来。','After one pass of hot air the poster looks unchanged. The thermal view on the right shows where the adhesive is still too cool. The robot makes a second pass to warm those spots before peeling the poster off.','p','demo-description')}
   </div>
   <figure class="daily">
    <video id="label-video" controls playsinline preload="none" src="assets/demos/sticky-lesson-r13.mp4" poster="assets/demos/sticky-lesson-r13.jpg" aria-label="热风揭海报仿真" data-aria-zh="热风揭海报仿真" data-aria-en="Poster removal simulation"></video>
    <figcaption>{t('热风揭海报','Hot-air poster removal','span','daily-name')}{t('仿真视频 · 24 秒','Simulation · 24 s')}</figcaption>
    <p hidden id="demo-error">{t('视频暂不可用，请稍后重试。','Video unavailable. Please try again later.')}</p>
   </figure>
  </section>

  <div class="paper">
   <section class="wrap tasks" id="scenarios">
    {t('把温度带进任务，从工作台，到更远的地方。','Temperature in robot tasks, from the workbench to orbit','h2')}
    <div class="scene-tabs" role="tablist" aria-label="选择任务场景" data-aria-zh="选择任务场景" data-aria-en="Choose a scenario">{tabs}</div>
    {panels}
   </section>
   <section class="wrap method" id="platform">
    <div class="method-text">
     {t('TRR 如何模拟接触传热？','How does TRR simulate heat transfer?','h2')}
     {t('机器人把发热的工件从一块板搬到另一块板上。工件拿走后，两块板看起来几乎一样，热像里却能看到两处印迹。先接触的那一处，已经多冷却了一会儿。','A robot moves a hot part between two plates. After the part is removed, the plates look almost identical in RGB. The thermal view reveals two traces. The first has had longer to cool.','p')}
     {t('设置好材料和初始温度后，TRR 计算工件接触板面时传了多少热，移开后板面又如何冷却。图像、温度数据和机器人动作共用一条时间轴。','Starting with material properties and initial temperatures, TRR updates heat transfer and cooling as the part makes and breaks contact. Each image is synchronized with temperature data and robot actions.','p')}
    </div>
    <figure id="interaction">
     <video controls playsinline preload="metadata" src="assets/thermal-history-demo.mp4" poster="assets/thermal-history-poster.jpg" aria-label="搬运与接触传热" data-aria-zh="搬运与接触传热" data-aria-en="Heat transfer during pick and place"></video>
     <figcaption>{t('按仿真时间跳转','Jump to simulation time')}<div class="moments">{jumps}</div></figcaption>
    </figure>
    <div id="product">{t('要训练机器人决定何时夹取，可以改变工件的初温和放置时间，再比较不同策略下夹取时的温度。','To train a robot to decide when to pick up a part, vary its starting temperature and resting time, then compare the temperature at pickup across policies.','p')}</div>
   </section>
  </div>
  <section id="resources" class="wrap">
   <div id="evidence">
    {t('论文与项目','Paper and project','h2')}
    <a href="https://arxiv.org/html/2611.20792v1" target="_blank" rel="noopener">arXiv · 2611.20792 <span aria-hidden="true">↗</span></a>
    <a href="https://github.com/BeverYang/TRR-Thermal-Renderer-for-Robot" target="_blank" rel="noopener">GitHub · BeverYang / TRR <span aria-hidden="true">↗</span></a>
   </div>
   <div class="team"><div class="team-logos"><img src="assets/bit-logo-mono.png" alt="北京理工大学" data-alt-zh="北京理工大学" data-alt-en="Beijing Institute of Technology" loading="lazy"><img src="assets/chizhi-brand.png" alt="炽智实验室" data-alt-zh="炽智实验室" data-alt-en="CHIZHI LAB" loading="lazy"></div><div>{t('北京理工大学 · 炽智实验室','Beijing Institute of Technology · CHIZHI LAB','h3')}<p>Biwen Yang, Zhe Cao, Jin Zhang, Haoyang Sun, Zonglu Hu, Jintao Zhao, Zhehao Zhang, Kaizheng Chen, Chengyi Liu, Chengyu Wei, Siyuan Wu, Ruiheng Zhang</p>{t('通讯作者　Ruiheng Zhang','Corresponding author · Ruiheng Zhang','p','corresponding')}<div class="team-contact"><a href="mailto:biwen.yang@bit.edu.cn"><span>Biwen Yang</span>biwen.yang@bit.edu.cn</a><a href="mailto:ruiheng.zhang@bit.edu.cn"><span>Ruiheng Zhang</span>ruiheng.zhang@bit.edu.cn</a></div></div></div>
  </section>
 </main>
 <footer class="wrap footer"><a class="footer-logo" href="#overview">TRR<span>.</span></a><span>Thermal Renderer for Robot</span><a href="#overview">{t('回到顶部','Back to top')}</a></footer>
 <noscript><style>.scene-panel[hidden]{{display:block!important;margin-top:2rem}}.scene-tabs,.moments,#interaction figcaption,.menu,#language,.split input,.handle,.comparison figcaption span:nth-child(2){{display:none}}</style></noscript>
</body></html>'''
(ROOT/'index.html').write_text(html,encoding='utf-8')
print(ROOT)
