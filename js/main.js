(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- menu ---------- */
  const menu = $('#menu'), openBtn = $('#menuOpen'), closeBtn = $('#menuClose');
  const setMenu = (open) => {
    menu.classList.toggle('is-open', open);
    menu.setAttribute('aria-hidden', String(!open));
    openBtn.setAttribute('aria-expanded', String(open));
    document.body.classList.toggle('menu-open', open);
  };
  openBtn.addEventListener('click', () => setMenu(true));
  closeBtn.addEventListener('click', () => setMenu(false));
  $$('[data-close]', menu).forEach(a => a.addEventListener('click', () => setMenu(false)));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') { setMenu(false); closeZoom(); } });

  /* ---------- hero slider (fade + slow zoom) ---------- */
  const slides = $$('.hero__slide'), heroDots = $$('#heroDots i');
  let cur = 0;
  const show = (i) => {
    slides[cur].classList.remove('is-active'); heroDots[cur].classList.remove('is-active');
    cur = (i + slides.length) % slides.length;
    slides[cur].classList.add('is-active'); heroDots[cur].classList.add('is-active');
    setLink();
  };
  const heroLink = $('.hero__link'), defHref = heroLink.href, defLabel = heroLink.getAttribute('aria-label');
  function setLink() {   // slide-specific destination (RYT200 slide → LINE)
    const s = slides[cur];
    heroLink.href = s.dataset.href || defHref;
    heroLink.setAttribute('aria-label', s.dataset.label || defLabel);
  }
  if (!reduce) setInterval(() => show(cur + 1), 5500);

  /* ---------- generic scroll-snap sliders ---------- */
  $$('[data-slider]').forEach(sl => {
    const track = $('.slider__track', sl), items = [...track.children];
    const dotsWrap = $('.dots', sl), prev = $('.arw--prev', sl), next = $('.arw--next', sl);
    if (items.length < 2) { sl.classList.add('is-static'); return; }   // nav only when 2+ items
    const dots = items.map((_, i) => { const d = document.createElement('i'); dotsWrap.appendChild(d); return d; });
    const step = () => items[1].offsetLeft - items[0].offsetLeft;
    const idx = () => Math.round(track.scrollLeft / step());
    const update = () => {
      const max = track.scrollWidth - track.clientWidth - 2;
      let i = idx(); if (track.scrollLeft >= max) i = items.length - 1;
      dots.forEach((d, k) => d.classList.toggle('is-active', k === i));
      if (prev) prev.disabled = track.scrollLeft <= 2;
      if (next) next.disabled = track.scrollLeft >= max;
    };
    const go = (i) => track.scrollTo({ left: Math.max(0, i) * step(), behavior: reduce ? 'auto' : 'smooth' });
    prev && prev.addEventListener('click', () => go(idx() - 1));
    next && next.addEventListener('click', () => go(idx() + 1));
    track.addEventListener('scroll', () => requestAnimationFrame(update), { passive: true });
    window.addEventListener('resize', update);
    update();
  });

  /* ---------- accordion & faq (height animated, works in all browsers) ---------- */
  const toggle = (wrap, panel, btn, open) => {
    const from = panel.getBoundingClientRect().height;
    wrap.classList.toggle('is-open', open);
    btn.setAttribute('aria-expanded', String(open));
    if (reduce) return;
    const to = open ? panel.scrollHeight : 0;
    panel.style.height = from + 'px';
    panel.offsetHeight; // reflow
    panel.style.height = to + 'px';
    const done = () => { panel.style.height = ''; panel.removeEventListener('transitionend', done); };
    panel.addEventListener('transitionend', done);
  };
  $$('.acc').forEach(acc => {
    const b = $('.acc__btn', acc), p = $('.acc__panel', acc);
    b.addEventListener('click', () => {
      const open = !acc.classList.contains('is-open');
      toggle(acc, p, b, open);
      b.firstChild.textContent = open ? '資格・経歴を閉じる' : '資格・経歴を見る';
    });
  });
  $$('.faq__item').forEach(it => {
    const q = $('.faq__q', it), a = $('.faq__a', it);
    q.addEventListener('click', () => toggle(it, a, q, !it.classList.contains('is-open')));
  });

  /* ---------- calendar zoom ---------- */
  const zoom = $('#zoom'), zImg = $('img', zoom);
  function closeZoom() { zoom.classList.remove('is-open'); zoom.setAttribute('aria-hidden', 'true'); document.body.classList.remove('menu-open'); }
  $$('[data-zoom]').forEach(b => b.addEventListener('click', () => {
    zImg.src = b.dataset.zoom; zImg.alt = $('img', b).alt;
    zoom.classList.add('is-open'); zoom.setAttribute('aria-hidden', 'false'); document.body.classList.add('menu-open');
  }));
  $('.zoom__close', zoom).addEventListener('click', closeZoom);
  zoom.addEventListener('click', e => { if (e.target === zoom || e.target.classList.contains('zoom__scroll')) closeZoom(); });

  /* ---------- scroll reveal ---------- */
  const rev = $$('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: .08 });
    rev.forEach(el => io.observe(el));
    setTimeout(() => rev.forEach(el => { const r = el.getBoundingClientRect(); if (r.top < innerHeight) el.classList.add('is-in'); }), 1500);
  } else rev.forEach(el => el.classList.add('is-in'));

  /* ---------- fixed bar: show after hero ---------- */
  const bar = $('#fixbar'), hero = $('.hero');
  const onScroll = () => bar.classList.toggle('is-show', hero.getBoundingClientRect().bottom < 0);
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
})();
