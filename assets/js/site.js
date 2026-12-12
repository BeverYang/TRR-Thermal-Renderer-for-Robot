(() => {
  'use strict';
  let lang = 'zh';
  try { lang = localStorage.getItem('trr-language') === 'en' ? 'en' : 'zh'; } catch (_) {}
  const languageButton = document.querySelector('#language');
  const text = (zh, en) => lang === 'zh' ? zh : en;
  const labelVideo = document.querySelector('#label-video');
  const config = window.TRR_LABEL_DEMO || {};
  if (config.video && config.video !== labelVideo.getAttribute('src')) labelVideo.src = config.video;
  if (config.poster) labelVideo.poster = config.poster;
  labelVideo.addEventListener('error', () => { document.querySelector('#demo-error').hidden = false; });

  const split = document.querySelector('.split');
  const slider = split.querySelector('input');
  function updateSplit() {
    split.style.setProperty('--split', slider.value + '%');
    slider.setAttribute('aria-valuetext', text('可见光占 ', 'RGB ') + slider.value + '%');
  }
  slider.addEventListener('input', updateSplit);

  const menu = document.querySelector('.menu');
  const closeMenu = () => menu.setAttribute('aria-expanded', 'false');
  menu.addEventListener('click', () => {
    menu.setAttribute('aria-expanded', String(menu.getAttribute('aria-expanded') !== 'true'));
  });
  document.addEventListener('click', e => { if (!menu.contains(e.target)) closeMenu(); });
  document.addEventListener('focusin', e => { if (!e.target.closest('.nav')) closeMenu(); });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
      closeMenu();
      menu.focus();
    }
  });

  function applyLanguage() {
    document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
    document.querySelectorAll('[data-zh][data-en]').forEach(el => { el.textContent = el.dataset[lang]; });
    document.querySelectorAll('[data-alt-zh]').forEach(el => { el.alt = el.getAttribute(`data-alt-${lang}`); });
    document.querySelectorAll('[data-aria-zh]').forEach(el => { el.setAttribute('aria-label', el.getAttribute(`data-aria-${lang}`)); });
    languageButton.textContent = lang === 'zh' ? 'EN' : '中文';
    languageButton.setAttribute('aria-label', lang === 'zh' ? 'Switch to English' : '切换为中文');
    document.title = text('TRR · 进入热世界', 'TRR · Enter the thermal world');
    document.querySelector('meta[name="description"]').content = text('TRR：面向机器人操作的温度仿真器。模拟操作中的温度变化，生成同步的可见光与热红外观测。', 'TRR: a temperature simulator for robot manipulation, with synchronized RGB and thermal observations.');
    if (config.title?.[lang]) document.querySelector('.daily-name').textContent = config.title[lang];
    updateSplit();
  }
  languageButton.addEventListener('click', () => {
    lang = lang === 'zh' ? 'en' : 'zh';
    try { localStorage.setItem('trr-language', lang); } catch (_) {}
    applyLanguage();
  });
  // Keep the subtitles in the poster visible until the visitor starts playback.
  document.querySelectorAll('.daily video, .scene-panel video').forEach(video => {
    const film = document.createElement('div');
    film.className = 'film';
    const play = document.createElement('button');
    play.type = 'button';
    play.dataset.ariaZh = '播放' + video.dataset.ariaZh;
    play.dataset.ariaEn = 'Play ' + video.dataset.ariaEn;
    video.before(film);
    film.append(video, play);
    video.controls = false;
    play.addEventListener('click', () => {
      play.remove();
      video.controls = true;
      video.focus();
      video.play().catch(() => video.pause());
    });
  });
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

  const historyVideo = document.querySelector('#interaction video');
  let targetFrame;
  function seekToFrame() {
    if (targetFrame === undefined) return;
    // Seek inside the target frame, avoiding rounding to the previous one.
    historyVideo.currentTime = (targetFrame + 0.5) / 24;
    targetFrame = undefined;
  }
  historyVideo.addEventListener('loadedmetadata', seekToFrame);
  document.querySelectorAll('[data-frame]').forEach(button => {
    button.addEventListener('click', () => {
      historyVideo.pause();
      targetFrame = Number(button.dataset.frame);
      if (historyVideo.readyState >= 1) seekToFrame();
      else historyVideo.preload = 'auto';
    });
  });
})();
