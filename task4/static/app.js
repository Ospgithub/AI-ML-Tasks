(() => {
  'use strict';

  /* ── Color palette matching CSS vars ────────────────────── */
  const COUNT_COLORS = {
    0: '#5a5a5a',
    1: '#4ade80',
    2: '#38bdf8',
    3: '#818cf8',
    4: '#e879f9',
    5: '#f97316',
  };

  const COUNT_LABELS = ['Zero','One','Two','Three','Four','Five'];

  /* ── State ───────────────────────────────────────────────── */
  let prevCount     = -1;
  let sessionTotal  = 0;
  const history     = [];   // [{count, label, color}]
  const MAX_HISTORY = 10;

  /* ── DOM refs ────────────────────────────────────────────── */
  const gestureCard    = document.getElementById('gesture-card');
  const gestureNumber  = document.getElementById('gesture-number');
  const gestureLabel   = document.getElementById('gesture-label');
  const gestureHand    = document.getElementById('gesture-hand');
  const fpsBadge       = document.getElementById('fps-badge');
  const statFps        = document.getElementById('stat-fps');
  const statHand       = document.getElementById('stat-hand');
  const statTotal      = document.getElementById('stat-total');
  const noHandOverlay  = document.getElementById('no-hand-overlay');
  const historyStrip   = document.getElementById('history-strip');
  const pips           = [...document.querySelectorAll('.finger-pip')];
  const fingerNames    = [...document.querySelectorAll('.finger-name')];
  const badgeLive      = document.getElementById('badge-live');

  /* Settings */
  const detSlider      = document.getElementById('det-conf-slider');
  const trackSlider    = document.getElementById('track-conf-slider');
  const smoothSlider   = document.getElementById('smooth-slider');
  const detVal         = document.getElementById('det-conf-val');
  const trackVal       = document.getElementById('track-conf-val');
  const smoothVal      = document.getElementById('smooth-val');
  const applyBtn       = document.getElementById('apply-settings-btn');
  const settingsStatus = document.getElementById('settings-status');
  const closeBtn       = document.getElementById('btn-close');

  /* ── Close / shutdown handler ────────────────────────────── */
  closeBtn.addEventListener('click', async () => {
    if (!confirm('Stop the server and end the session?')) return;

    closeBtn.disabled     = true;
    closeBtn.textContent  = '⏳ Closing…';

    try {
      await fetch('/shutdown', { method: 'POST' });
    } catch {
      /* Server killed itself — fetch will throw, that's expected */
    }

    /* Overlay the page */
    document.body.innerHTML = `
      <div style="
        position:fixed;inset:0;
        background:#080b11;
        display:flex;flex-direction:column;
        align-items:center;justify-content:center;
        gap:18px;font-family:'Inter',sans-serif;color:#f0f4ff;
      ">
        <div style="font-size:3.5rem;">✋</div>
        <h2 style="font-size:1.6rem;font-weight:800;letter-spacing:-0.02em;">Session Ended</h2>
        <p style="color:#8892aa;font-size:0.95rem;">The server has been shut down. You can close this tab.</p>
      </div>`;
  });

  /* ── Slider live-value binding ───────────────────────────── */
  detSlider.addEventListener('input',    () => { detVal.textContent   = (+detSlider.value).toFixed(2); });
  trackSlider.addEventListener('input',  () => { trackVal.textContent = (+trackSlider.value).toFixed(2); });
  smoothSlider.addEventListener('input', () => { smoothVal.textContent = smoothSlider.value; });

  /* ── Apply settings ──────────────────────────────────────── */
  applyBtn.addEventListener('click', async () => {
    applyBtn.disabled   = true;
    settingsStatus.textContent = 'Applying…';

    try {
      const resp = await fetch('/settings', {
        method:  'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          det_conf:   parseFloat(detSlider.value),
          track_conf: parseFloat(trackSlider.value),
          smooth_win: parseInt(smoothSlider.value, 10),
        }),
      });

      if (resp.ok) {
        settingsStatus.textContent = '✓ Applied';
        settingsStatus.style.color = '#4ade80';
      } else {
        throw new Error('Server error');
      }
    } catch {
      settingsStatus.textContent = '✗ Failed';
      settingsStatus.style.color = '#f87171';
    } finally {
      applyBtn.disabled = false;
      setTimeout(() => { settingsStatus.textContent = ''; }, 2500);
    }
  });

  /* ── History strip helpers ───────────────────────────────── */
  function addHistory(count) {
    history.unshift({ count, label: COUNT_LABELS[count], color: COUNT_COLORS[count] });
    if (history.length > MAX_HISTORY) history.pop();
    renderHistory();
  }

  function renderHistory() {
    if (!history.length) {
      historyStrip.innerHTML = '<p class="history-empty">No gestures detected yet</p>';
      return;
    }
    historyStrip.innerHTML = '';
    history.forEach((item, idx) => {
      const chip = document.createElement('div');
      chip.className = 'history-chip' + (idx >= MAX_HISTORY - 3 ? ' fading' : '');
      chip.style.color       = item.color;
      chip.style.borderColor = item.color + '44';
      chip.innerHTML = `<span>${item.count}</span><span class="chip-label">${item.label}</span>`;
      historyStrip.appendChild(chip);
    });
  }

  /* ── Update gesture display ──────────────────────────────── */
  function updateGesture(count, label, hand, hasHand) {
    noHandOverlay.style.display = hasHand ? 'none' : 'flex';

    if (!hasHand) {
      gestureNumber.textContent = '—';
      gestureLabel.textContent  = 'Waiting…';
      gestureHand.textContent   = '';
      gestureCard.removeAttribute('data-count');
      return;
    }

    gestureCard.setAttribute('data-count', count);

    const color = COUNT_COLORS[count];

    if (count !== prevCount) {
      gestureNumber.classList.remove('pop');
      void gestureNumber.offsetWidth;   // reflow to re-trigger animation
      gestureNumber.classList.add('pop');

      if (prevCount !== -1) {
        sessionTotal++;
        statTotal.textContent = sessionTotal;
        addHistory(count);
      }
      prevCount = count;
    }

    gestureNumber.textContent = count;
    gestureLabel.textContent  = label;
    gestureHand.textContent   = hand ? hand + ' Hand' : '';
  }

  /* ── Update finger pips ──────────────────────────────────── */
  function updateFingers(fingers) {
    pips.forEach((pip, i) => {
      const active = fingers && fingers[i];
      pip.classList.toggle('up', !!active);
    });
  }

  /* ── Poll /status every 100 ms ──────────────────────────── */
  let failCount = 0;

  async function poll() {
    try {
      const resp = await fetch('/status');
      if (!resp.ok) throw new Error('HTTP ' + resp.status);
      const data = await resp.json();

      failCount = 0;
      badgeLive.style.opacity = '1';

      const hasHand = data.hand && data.hand !== '—';

      fpsBadge.textContent  = `${data.fps} FPS`;
      statFps.textContent   = data.fps;
      statHand.textContent  = hasHand ? data.hand : '—';

      updateGesture(data.count, data.label, data.hand, hasHand);
      updateFingers(data.fingers);

    } catch {
      failCount++;
      if (failCount > 5) {
        badgeLive.style.opacity = '0.35';
        badgeLive.textContent   = '● OFFLINE';
      }
    }
  }

  setInterval(poll, 100);
  poll();   // immediate first call

})();
