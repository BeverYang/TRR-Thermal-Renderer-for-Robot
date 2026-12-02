(() => {
  'use strict';
  let lang = 'zh';
  try { lang = localStorage.getItem('trr-language') === 'en' ? 'en' : 'zh'; } catch (_) {}
  const languageButton = document.querySelector('#language');
  const text = (zh, en) => lang === 'zh' ? zh : en;
  const labelVideo = document.querySelector('#label-video');
  const config = window.TRR_LABEL_DEMO || {};
  let demoFailed = false;
  function setDemoStatus() {
    const status = document.querySelector('#demo-status');
    status.textContent = config.video && !demoFailed
      ? text('仿真演示', 'SIMULATION DEMO')
      : demoFailed ? text('视频暂不可用', 'VIDEO UNAVAILABLE') : text('演示制作中', 'IN PRODUCTION');
  }
  function applyLanguage() {
    document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
    document.querySelectorAll('[data-zh][data-en]').forEach(el => { el.textContent = el.dataset[lang]; });
    document.querySelectorAll('[data-alt-zh]').forEach(el => { el.alt = el.getAttribute(`data-alt-${lang}`); });
    document.querySelectorAll('[data-aria-zh]').forEach(el => { el.setAttribute('aria-label', el.getAttribute(`data-aria-${lang}`)); });
    languageButton.textContent = lang === 'zh' ? 'EN' : '中文';
    languageButton.setAttribute('aria-label', lang === 'zh' ? 'Switch to English' : '切换为中文');
    document.title = text('TRR · 进入热世界', 'TRR · Enter the thermal world');
    document.querySelector('meta[name="description"]').content = text('TRR：面向机器人操作的温度仿真器。模拟操作中的温度变化，生成同步的可见光与热红外观测。', 'TRR: a temperature simulator for robot manipulation, with synchronized RGB and thermal observations.');
    setDemoStatus();
  }
  languageButton.addEventListener('click', () => {
    lang = lang === 'zh' ? 'en' : 'zh';
    try { localStorage.setItem('trr-language', lang); } catch (_) {}
    applyLanguage();
  });
  if (config.video) {
    document.querySelector('#label-stage').classList.add('has-video');
    labelVideo.src = config.video;
    if (config.poster) labelVideo.poster = config.poster;
    labelVideo.hidden = false;
    document.querySelector('#label-placeholder').hidden = true;
    document.querySelector('#placeholder-caption').hidden = true;
    labelVideo.addEventListener('error', () => {
      demoFailed = true;
      labelVideo.hidden = true;
      document.querySelector('#label-placeholder').hidden = false;
      document.querySelector('#placeholder-caption').hidden = false;
      document.querySelector('#placeholder-caption strong').dataset.zh = '视频暂不可用，请稍后重试';
      document.querySelector('#placeholder-caption strong').dataset.en = 'Video unavailable. Please try again later.';
      applyLanguage();
    });
  }
  applyLanguage();

  const tabs = Array.from(document.querySelectorAll('[data-scene]'));
  function activateScene(tab, focus = false) {
    document.querySelectorAll('.scene-panel video').forEach(video => video.pause());
    tabs.forEach(item => {
      const active = item === tab;
      item.setAttribute('aria-selected', String(active));
      item.tabIndex = active ? 0 : -1;
      document.getElementById(item.getAttribute('aria-controls')).hidden = !active;
    });
    const panel = document.getElementById(tab.getAttribute('aria-controls'));
    const video = panel.querySelector('video');
    if (!video.getAttribute('src')) video.src = video.dataset.src;
    if (focus) tab.focus();
  }
  tabs.forEach((tab, index) => {
    tab.addEventListener('click', () => activateScene(tab));
    tab.addEventListener('keydown', event => {
      let next;
      if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
      if (event.key === 'ArrowLeft') next = (index - 1 + tabs.length) % tabs.length;
      if (event.key === 'Home') next = 0;
      if (event.key === 'End') next = tabs.length - 1;
      if (next !== undefined) { event.preventDefault(); activateScene(tabs[next], true); }
    });
  });
  activateScene(tabs[0]);
  document.querySelector('.full-demo').addEventListener('toggle', event => {
    const video = event.currentTarget.querySelector('video');
    if (event.currentTarget.open) { if (!video.getAttribute('src')) video.src = video.dataset.src; }
    else video.pause();
  });
  // Only user-started videos play. Pause media when it leaves the viewport.
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => entries.forEach(entry => {
      if (!entry.isIntersecting) entry.target.pause();
    }), { threshold: 0 });
    document.querySelectorAll('video').forEach(video => observer.observe(video));
  }
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) document.querySelectorAll('video').forEach(video => video.pause());
  });
  document.querySelectorAll('video').forEach(video => video.addEventListener('play', () => {
    document.querySelectorAll('video').forEach(other => { if (other !== video) other.pause(); });
  }));
  const times = ['171.8', '179.0', '215.0', '279.8'];
  document.querySelectorAll('[data-frame]').forEach(button => button.addEventListener('click', () => {
    const index = Number(button.dataset.frame);
    document.querySelectorAll('[data-frame]').forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    document.querySelector('#compare-rgb').src = `assets/sequence/transfer-rgb-${index}.png`;
    document.querySelector('#compare-thermal').src = `assets/sequence/transfer-thermal-${index}.png`;
    document.querySelector('#frame-time').textContent = `${times[index - 1]} s`;
  }));
})();
