// Derick's Boat Tours — small progressive enhancements. Every page works without this file
// except the booking form, which needs it to open Venmo.
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // --- header: transparent over the home photo, solid once you scroll ---------------------
  const header = $('[data-header]');
  if (header && document.body.classList.contains('page-home')) {
    const onScroll = () => header.classList.toggle('is-solid', scrollY > 24);
    onScroll();
    addEventListener('scroll', onScroll, { passive: true });
  }

  // --- mobile menu -----------------------------------------------------------------------
  const menuBtn = $('[data-menu]');
  if (menuBtn && header) {
    const setOpen = (open) => {
      header.classList.toggle('nav-open', open);
      menuBtn.setAttribute('aria-expanded', String(open));
      document.body.style.overflow = open ? 'hidden' : '';
    };
    menuBtn.addEventListener('click', () => setOpen(!header.classList.contains('nav-open')));
    addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && header.classList.contains('nav-open')) { setOpen(false); menuBtn.focus(); } });
    matchMedia('(min-width: 1061px)').addEventListener('change', (m) => m.matches && setOpen(false));
  }

  // --- home hero: rotating photos with progress bars -------------------------------------
  const hero = $('[data-hero]');
  if (hero) {
    const slides = $$('[data-slide]', hero);
    const dots = $$('[data-dot]', hero);
    const MS = 6500;
    hero.style.setProperty('--slide-ms', `${MS}ms`);
    let i = 0, timer = null;
    const show = (n) => {
      i = (n + slides.length) % slides.length;
      slides.forEach((s, k) => s.classList.toggle('is-active', k === i));
      dots.forEach((d, k) => { d.classList.remove('is-active'); d.setAttribute('aria-pressed', String(k === i)); });
      if (dots[i]) { void dots[i].offsetWidth; dots[i].classList.add('is-active'); }
    };
    const play = () => { clearInterval(timer); if (!reduced) timer = setInterval(() => show(i + 1), MS); };
    dots.forEach((d, k) => d.addEventListener('click', () => { show(k); play(); }));
    document.addEventListener('visibilitychange', () => document.hidden ? clearInterval(timer) : play());
    show(0); play();
  }

  // --- reveal on scroll -------------------------------------------------------------------
  const rev = $$('[data-reveal]');
  if (rev.length && 'IntersectionObserver' in window && !reduced) {
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
    rev.forEach((el) => io.observe(el));
  } else rev.forEach((el) => el.classList.add('is-in'));

  // --- contact: highlight tonight in the departures table (America/Chicago) -----------------
  const tonight = $('[data-tonight]');
  if (tonight) {
    const now = new Date(new Date().toLocaleString('en-US', { timeZone: 'America/Chicago' }));
    const mins = now.getHours() * 60 + now.getMinutes();
    tonight.textContent = mins < 17 * 60 + 30 ? 'First boat tonight leaves at 5:30 pm'
      : mins <= 21 * 60 + 30 ? 'Boats are running now, every 30 minutes until 9:30 pm'
      : 'Done for tonight. First boat tomorrow at 5:30 pm';
  }

  // --- booking ----------------------------------------------------------------------------
  const form = $('[data-book]');
  if (!form) return;
  const VENMO_USER = 'Derick-Zwerneman'; // Derick's Venmo username, without the @
  const PRICE = 500, MAX = 13;
  const times = [];
  for (let m = 17 * 60 + 30; m <= 21 * 60 + 30; m += 30) {
    const h = Math.floor(m / 60), mm = String(m % 60).padStart(2, '0');
    times.push({ v: `${h}:${mm}`, l: `${h - 12}:${mm} pm` });
  }
  const state = { date: '', time: '', guests: 2 };
  const slots = $('#slots');
  slots.innerHTML = times.map((t) => `<button type="button" class="slot" data-v="${t.v}" aria-pressed="false">${t.l}</button>`).join('');
  const g = $('#bGuests');
  g.innerHTML = Array.from({ length: MAX }, (_, k) => `<option value="${k + 1}"${k === 1 ? ' selected' : ''}>${k + 1} ${k ? 'people' : 'person'}</option>`).join('');
  const d = $('#bDate'), pad = (n) => String(n).padStart(2, '0'), now = new Date();
  d.min = `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())}`;
  const fmtDate = (s) => { const [y, m, dd] = s.split('-').map(Number); return new Date(y, m - 1, dd).toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' }); };
  const label = (v) => (times.find((t) => t.v === v) || {}).l;
  const render = () => {
    $('#tDate').textContent = state.date ? fmtDate(state.date) : 'Pick a date';
    $('#tTime').textContent = state.time ? label(state.time) : 'Pick a time';
    $('#tGuests').textContent = `${state.guests} of ${MAX}`;
    $$('.slot', slots).forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.v === state.time)));
  };
  const pre = new URLSearchParams(location.search).get('t');
  if (pre && label(pre)) state.time = pre;
  slots.addEventListener('click', (e) => { const b = e.target.closest('.slot'); if (!b) return; state.time = b.dataset.v; render(); });
  d.addEventListener('change', () => { state.date = d.value; render(); });
  g.addEventListener('change', () => { state.guests = Number(g.value); render(); });
  $('#payBtn').addEventListener('click', () => {
    const note = $('#bNote');
    const name = $('#bName').value.trim(), email = $('#bEmail').value.trim(), phone = $('#bPhone').value.trim();
    const missing = [!state.date && 'a night', !state.time && 'a time', !name && 'your name', !phone && 'a phone number', !email.includes('@') && 'an email'].filter(Boolean);
    if (missing.length) { note.textContent = `Please add ${missing.join(', ')}.`; return; }
    const memo = `Boat tour ${fmtDate(state.date)} ${label(state.time)}, ${state.guests} guests, ${name}, ${phone}`;
    note.textContent = 'Opening Venmo. Your boat is held once Derick confirms the payment.';
    location.href = `https://venmo.com/${encodeURIComponent(VENMO_USER)}?txn=pay&amount=${PRICE}&note=${encodeURIComponent(memo)}`;
  });
  render();
})();
