(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* mega menu + drawer */
  const has = $('.has'), hb = has && $('button', has);
  const closeMega = () => { if (!has) return; has.classList.remove('open'); hb.setAttribute('aria-expanded', 'false'); };
  if (hb) {
    hb.addEventListener('click', () => { const o = has.classList.toggle('open'); hb.setAttribute('aria-expanded', o); });
    let mt;
    has.addEventListener('mouseenter', () => { clearTimeout(mt); if (matchMedia('(hover:hover)').matches) { has.classList.add('open'); hb.setAttribute('aria-expanded', 'true'); } });
    has.addEventListener('mouseleave', () => { mt = setTimeout(closeMega, 250); });
    document.addEventListener('click', e => { if (!has.contains(e.target)) closeMega(); });
  }
  const bg = $('.burger'), dr = $('.drawer');
  if (bg) bg.addEventListener('click', () => { const o = dr.classList.toggle('open'); bg.setAttribute('aria-expanded', o); document.body.style.overflow = o ? 'hidden' : ''; });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    closeMega();
    if (dr && dr.classList.contains('open')) { dr.classList.remove('open'); bg.setAttribute('aria-expanded', 'false'); document.body.style.overflow = ''; bg.focus(); }
  });

  /* reveals */
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .15 });
  $$('.rv,.wipe').forEach(el => io.observe(el));
  requestAnimationFrame(() => setTimeout(() => $$('.reg').forEach(el => el.classList.add('on')), 250));

  /* hero video */
  const v = $('.banner video'), vb = $('.vbtn');
  if (v) {
    if (reduce) { v.pause(); v.removeAttribute('autoplay'); }
    if (vb) {
      const sync = () => { vb.setAttribute('aria-label', v.paused ? 'Play video' : 'Pause video'); vb.innerHTML = v.paused ? '<svg width="16" height="16" viewBox="0 0 16 16"><path d="M3 1.5v13l11-6.5z" fill="currentColor"/></svg>' : '<svg width="16" height="16" viewBox="0 0 16 16"><path d="M3 2h4v12H3zM9 2h4v12H9z" fill="currentColor"/></svg>'; };
      vb.addEventListener('click', () => { v.paused ? v.play() : v.pause(); });
      v.addEventListener('play', sync); v.addEventListener('pause', sync); sync();
    }
  }

  /* scroll-scrubbed scenes */
  const plot = $('.plot'), press = $$('.press'), reel = $('.reel');
  let cutPath, cutLen = 0;
  if (plot) {
    cutPath = $('#cut'); cutLen = cutPath.getTotalLength();
    cutPath.style.strokeDasharray = cutLen;
  }
  const setPlot = (p) => {
    const cut = clamp(p / .7), peel = clamp((p - .74) / .26);
    cutPath.style.strokeDashoffset = cutLen * (1 - cut);
    const pt = cutPath.getPointAtLength(cutLen * cut);
    $('#head').setAttribute('transform', `translate(${pt.x},${pt.y})`);
    $('#rail').setAttribute('transform', `translate(0,${pt.y})`);
    $('#head').style.opacity = $('#rail').style.opacity = peel > 0 ? 1 - peel : 1;
    $('#hole').style.opacity = peel;
    const e = peel * peel * (3 - 2 * peel);
    $('#badge').setAttribute('transform', `translate(${e * 46},${-e * 54}) rotate(${e * 9} 300 220)`);
    $('#badge').style.filter = `drop-shadow(${e * 10}px ${e * 16}px ${e * 14}px rgba(0,0,0,.45))`;
    $('#pc').textContent = String(Math.round(cut * 100)).padStart(3, '0');
    $('#pl').textContent = String(Math.round(peel * 100)).padStart(3, '0');
  };
  const tick = () => {
    const vh = innerHeight;
    if (plot) {
      const r = plot.getBoundingClientRect();
      setPlot(reduce ? 1 : clamp(-r.top / (r.height - vh)));
    }
    press.forEach(el => {
      const r = el.getBoundingClientRect();
      el.style.setProperty('--p', reduce ? 1 : clamp((vh * .92 - r.top) / (r.height * 1.05)).toFixed(4));
    });
    if (reel) {
      const r = reel.getBoundingClientRect(), p = reduce ? .4 : clamp((vh - r.top) / (vh + r.height));
      reel.style.setProperty('--p', p.toFixed(4));
      const f = Math.round(p * 250), tc = $('.tc');
      if (tc) tc.textContent = `00:${String(Math.floor(f / 25)).padStart(2, '0')}:${String(f % 25).padStart(2, '0')}`;
    }
    const up = $('.fab .up'); if (up) up.classList.toggle('show', scrollY > 700);
  };
  let raf = 0;
  addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; tick(); }); }, { passive: true });
  addEventListener('resize', tick); tick();
  const up = $('.fab .up'); if (up) up.addEventListener('click', () => scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }));


  /* review carousel */
  const car = $('.car');
  if (car) {
    const tr = $('.track', car), sl = $$('.slide', car), cnt = $('.cnt', car), pv = $('.prev', car), nx = $('.next', car);
    const idx = () => { let b = 0, m = 1e9; sl.forEach((s, i) => { const d = Math.abs(s.offsetLeft - tr.offsetLeft - tr.scrollLeft); if (d < m) { m = d; b = i; } }); return b; };
    const upd = () => { const i = idx(); cnt.textContent = `${i + 1} / ${sl.length}`; pv.disabled = tr.scrollLeft < 4; nx.disabled = tr.scrollLeft + tr.clientWidth >= tr.scrollWidth - 4; };
    const go = d => { const i = Math.max(0, Math.min(sl.length - 1, idx() + d)); tr.scrollTo({ left: sl[i].offsetLeft - tr.offsetLeft, behavior: reduce ? 'auto' : 'smooth' }); };
    pv.addEventListener('click', () => go(-1)); nx.addEventListener('click', () => go(1));
    tr.addEventListener('scroll', () => requestAnimationFrame(upd), { passive: true });
    tr.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { e.preventDefault(); go(1); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); } });
    addEventListener('resize', upd); upd();
  }

  /* ship checklist */
  const ship = $('.ship');
  if (ship) new IntersectionObserver((es, o) => es.forEach(e => {
    if (!e.isIntersecting) return; o.disconnect();
    $$('div', ship).forEach((d, i) => setTimeout(() => d.classList.add('on'), reduce ? 0 : 500 * (i + 1)));
  }), { threshold: .6 }).observe(ship);

  /* portfolio filter */
  const fb = $$('.filters button');
  fb.forEach(b => b.addEventListener('click', () => {
    fb.forEach(x => x.setAttribute('aria-pressed', x === b));
    $$('.pi').forEach(p => { p.hidden = !(b.dataset.f === 'all' || p.dataset.c === b.dataset.f); if (!p.hidden) p.classList.add('in'); });
  }));

  /* enquiry form → WhatsApp (no server, so we say so) */
  const form = $('form.enq');
  if (form) {
    const set = (el, msg) => { const e = $('.err', el.closest('label')); e.textContent = msg; el.setAttribute('aria-invalid', !!msg); return !msg; };
    form.addEventListener('submit', ev => {
      ev.preventDefault();
      const f = form.elements;
      if (f.website.value) return;
      let ok = true;
      ok = set(f.name, f.name.value.trim() ? '' : 'Enter your name.') && ok;
      ok = set(f.phone, /^[+()\d\s-]{10,16}$/.test(f.phone.value.trim()) ? '' : 'Enter a phone number with at least 10 digits.') && ok;
      ok = set(f.email, !f.email.value.trim() || /^\S+@\S+\.\S+$/.test(f.email.value.trim()) ? '' : 'Check the email address, or leave it blank.') && ok;
      ok = set(f.service, f.service.value ? '' : 'Choose a service.') && ok;
      ok = set(f.brief, f.brief.value.trim().length > 9 ? '' : 'Describe the job in a few words.') && ok;
      const st = $('.status', form);
      if (!ok) { st.textContent = 'Fix the highlighted fields.'; const bad = $('[aria-invalid=true]', form); bad && bad.focus(); return; }
      const lines = ['Hello CMD Designers & Printers, I would like to enquire about your services.', '', `Name: ${f.name.value.trim()}`, `Phone: ${f.phone.value.trim()}`];
      if (f.email.value.trim()) lines.push(`Email: ${f.email.value.trim()}`);
      lines.push(`Service: ${f.service.value}`, `Reply by: ${f.reply.value}`);
      if (f.title.value.trim()) lines.push(`Project: ${f.title.value.trim()}`);
      lines.push('', f.brief.value.trim());
      st.textContent = 'Opening WhatsApp with your message ready. Press send there to submit it.';
      open('https://wa.me/917411865586?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    });
    form.addEventListener('input', e => { if (e.target.getAttribute('aria-invalid') === 'true') set(e.target, ''); });
  }
})();
