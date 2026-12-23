// Shared by the games: whose graph to load, saved scores, sound, sharing.
const Arcade = (() => {
  'use strict';

  const DEFAULT_USER = 'krishna-1230';
  const params = new URLSearchParams(location.search);
  const clean = name => name.trim().replace(/^@/, '').replace(/[^A-Za-z0-9-]/g, '').slice(0, 39);
  const USER = clean(params.get('user') || '') || DEFAULT_USER;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch {} },
  };

  // ─── sound ──────────────────────────────────────────────────────────
  let actx = null;
  const sound = {
    muted: store.get('cb-muted') === '1',
    toggle() {
      sound.muted = !sound.muted;
      store.set('cb-muted', sound.muted ? '1' : '0');
    },
    beep(freq, dur = 0.06, type = 'square', vol = 0.035) {
      if (sound.muted) return;
      try {
        actx = actx || new (window.AudioContext || window.webkitAudioContext)();
        const o = actx.createOscillator();
        const g = actx.createGain();
        o.type = type;
        o.frequency.value = freq;
        g.gain.setValueAtTime(vol, actx.currentTime);
        g.gain.exponentialRampToValueAtTime(0.0001, actx.currentTime + dur);
        o.connect(g).connect(actx.destination);
        o.start();
        o.stop(actx.currentTime + dur);
      } catch {}
    },
    jingle(notes, step = 0.09) {
      notes.forEach((f, i) => setTimeout(() => sound.beep(f, step * 1.4, 'square', 0.04), i * step * 1000));
    },
  };

  // ─── data ───────────────────────────────────────────────────────────
  async function getDays(url) {
    const res = await fetch(url, { signal: AbortSignal.timeout(7000) });
    if (!res.ok) throw new Error(res.status);
    const data = await res.json();
    if (!Array.isArray(data.contributions) || !data.contributions.length) throw new Error('empty');
    return { days: data.contributions, total: data.total && data.total.lastYear || 0, live: true };
  }

  // the public API first, then (for Krishna) the copy this repo saves twice a day, then a made-up year
  async function loadGraph() {
    const urls = [`https://github-contributions-api.jogruber.de/v4/${encodeURIComponent(USER)}?y=last`];
    if (USER === DEFAULT_USER) urls.push('https://raw.githubusercontent.com/krishna-1230/krishna-1230/output/contributions.json');
    for (const url of urls) {
      try { return await getDays(url); } catch {}
    }
    const days = fakeYear();
    return { days, total: days.reduce((s, d) => s + d.count, 0), live: false };
  }

  function fakeYear() {
    // UTC throughout: mixing local dates with toISOString() shifted the weekdays east of Greenwich
    const start = new Date();
    start.setUTCDate(start.getUTCDate() - 364 - start.getUTCDay());
    const count = 365 + new Date().getUTCDay();
    return Array.from({ length: count }, (_, i) => {
      const d = new Date(start);
      d.setUTCDate(start.getUTCDate() + i);
      const level = Math.random() < 0.35 ? 1 + Math.floor(Math.random() * 4) : 0;
      return { date: d.toISOString().slice(0, 10), count: level * 2, level };
    });
  }

  // ─── page furniture ─────────────────────────────────────────────────
  function describe({ total, live }, tail) {
    document.getElementById('sub').textContent = live
      ? `@${USER} · ${total} contributions in the last year · ${tail}`
      : `couldn't load @${USER}'s graph, so here's a random one`;
  }

  function userForm() {
    const input = document.getElementById('userInput');
    input.value = USER === DEFAULT_USER ? '' : USER;
    document.getElementById('userForm').addEventListener('submit', e => {
      e.preventDefault();
      const u = clean(input.value);
      location.search = u ? `?user=${u}` : '';
    });
    // bring the chosen graph along to the other game
    if (USER !== DEFAULT_USER) {
      document.querySelectorAll('nav a:not([href^="http"])').forEach(a => { a.search = `?user=${USER}`; });
    }
  }

  function shareButton(message) {
    const button = document.getElementById('share');
    const label = button.textContent;
    button.addEventListener('click', async () => {
      const url = location.origin + location.pathname + (USER === DEFAULT_USER ? '' : `?user=${USER}`);
      try {
        await navigator.clipboard.writeText(`${message()}\n${url}`);
        button.textContent = 'copied!';
      } catch {
        button.textContent = "couldn't copy";
      }
      setTimeout(() => { button.textContent = label; }, 1600);
    });
    return visible => { button.hidden = !visible; };
  }

  return { USER, DEFAULT_USER, calm, debug: params.has('debug'), store, sound, loadGraph, describe, userForm, shareButton };
})();
