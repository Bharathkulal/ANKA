// ANKA UI — enhancements: preloader, theme toggle, circular progress, AI assistant
document.addEventListener('DOMContentLoaded', function () {
  const OVERLAY_MS = 2000; // show preloader for 2s
  const overlay = document.getElementById('loadingOverlay');
  const app = document.querySelector('.app');

  // Preloader behaviour
  setTimeout(() => {
    if (overlay) overlay.classList.add('hidden');
    if (app) app.classList.add('loaded');
    // animate circular progress after reveal
    requestAnimationFrame(animateCirculars);
  }, OVERLAY_MS);

  // Theme toggle (persist in localStorage)
  const themeToggle = document.getElementById('themeToggle');
  try {
    const saved = localStorage.getItem('anka-theme');
    if (saved === 'dark' || (!saved && window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
      document.documentElement.classList.add('dark');
      if (themeToggle) themeToggle.querySelector('i').className = 'ph ph-sun';
    }
  } catch (e) { /* ignore storage errors */ }

  if (themeToggle) {
    themeToggle.addEventListener('click', () => {
      const isDark = document.documentElement.classList.toggle('dark');
      try { localStorage.setItem('anka-theme', isDark ? 'dark' : 'light'); } catch (e) {}
      const icon = themeToggle.querySelector('i');
      if (icon) icon.className = isDark ? 'ph ph-sun' : 'ph ph-moon';
    });
  }

  // Animate circular SVG progress elements
  function animateCirculars() {
    document.querySelectorAll('.circular-progress').forEach(el => {
      const pct = Math.max(0, Math.min(100, parseFloat(el.dataset.pct) || 0));
      const fg = el.querySelector('svg .fg');
      if (!fg) return;
      // prepare stroke animation
      const length = fg.getTotalLength();
      fg.style.strokeDasharray = `${length} ${length}`;
      // start from hidden
      fg.style.strokeDashoffset = length;
      // trigger animation
      requestAnimationFrame(() => {
        const offset = Math.max(0, length * (1 - pct / 100));
        fg.style.strokeDashoffset = offset;
      });

      // animate numeric label
      const pctEl = el.querySelector('.pct');
      if (pctEl) {
        const duration = 900; const steps = Math.max(1, Math.round(duration / 30));
        let cur = 0; const stepVal = Math.max(1, Math.round(pct / steps));
        const iv = setInterval(() => {
          cur = Math.min(pct, cur + stepVal);
          pctEl.textContent = Math.round(cur) + '%';
          if (cur >= pct) clearInterval(iv);
        }, 30);
      }
    });
  }

  // Floating AI assistant toggle and actions
  const robotBtn = document.getElementById('robotBtn');
  const floatingAI = document.getElementById('floatingAI');
  const robotBubble = document.getElementById('robotBubble');
  if (robotBtn && floatingAI) {
    robotBtn.addEventListener('click', () => {
      floatingAI.classList.toggle('open');
      const open = floatingAI.classList.contains('open');
      if (robotBubble) robotBubble.setAttribute('aria-hidden', (!open).toString());
    });
  }

  const viewAssignments = document.getElementById('viewAssignments');
  if (viewAssignments) {
    viewAssignments.addEventListener('click', (e) => {
      e.preventDefault();
      // try to find an assignments area
      const target = document.querySelector('.assignment-item') || document.querySelector('.dash-box');
      if (target) target.scrollIntoView({ behavior: 'smooth', block: 'center' });
      else alert('Open assignments panel (demo).');
    });
  }

  // Accessibility: close AI bubble on outside click
  document.addEventListener('click', (ev) => {
    if (!floatingAI) return;
    if (!floatingAI.contains(ev.target) && floatingAI.classList.contains('open')) {
      floatingAI.classList.remove('open');
      if (robotBubble) robotBubble.setAttribute('aria-hidden', 'true');
    }
  });

});
