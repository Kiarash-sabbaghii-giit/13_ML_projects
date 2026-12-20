document.addEventListener('DOMContentLoaded', () => {
  // Sidebar toggle
  const sidebar = document.getElementById('sidebar');
  const toggle = document.getElementById('sidebarToggle');

  const setSidebar = (collapsed) => {
    if (!sidebar) return;
    sidebar.classList.toggle('collapsed', collapsed);
    document.body.classList.toggle('sidebar-collapsed', collapsed);
    try { localStorage.setItem('mlhub_sidebar', collapsed ? '1' : '0'); } catch (e) {}
  };

  try {
    if (localStorage.getItem('mlhub_sidebar') === '1') setSidebar(true);
  } catch (e) {}

  if (toggle) {
    toggle.addEventListener('click', () => {
      setSidebar(!sidebar.classList.contains('collapsed'));
    });
  }

  // Pause animation
  const animBtn = document.getElementById('toggleAnim');
  if (animBtn) {
    animBtn.addEventListener('click', () => {
      const paused = window.__toggleParticles ? window.__toggleParticles() : false;
      animBtn.textContent = paused ? 'Resume Animation' : 'Pause Animation';
    });
  }

  // Animated counters
  document.querySelectorAll('.stat-value[data-count]').forEach(el => {
    const target = parseInt(el.dataset.count, 10);
    if (isNaN(target)) return;
    let current = 0;
    const step = Math.max(1, Math.ceil(target / 40));
    const timer = setInterval(() => {
      current += step;
      if (current >= target) { current = target; clearInterval(timer); }
      el.textContent = current;
    }, 25);
  });
});