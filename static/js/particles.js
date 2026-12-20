(function () {
  const canvas = document.getElementById('bg-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');

  let w = canvas.width = window.innerWidth;
  let h = canvas.height = window.innerHeight;
  let particles = [];
  let paused = false;
  let lastFrame = performance.now();
  let frameCount = 0;
  let fps = 60;

  const CONFIG = {
    count: Math.floor((w * h) / 14000),
    maxDist: 160,
    speed: 0.35,
    radius: 1.6,
  };

  class Particle {
    constructor() {
      this.x = Math.random() * w;
      this.y = Math.random() * h;
      this.vx = (Math.random() - 0.5) * CONFIG.speed;
      this.vy = (Math.random() - 0.5) * CONFIG.speed;
    }
    update() {
      this.x += this.vx;
      this.y += this.vy;
      if (this.x < 0 || this.x > w) this.vx *= -1;
      if (this.y < 0 || this.y > h) this.vy *= -1;
    }
    draw() {
      ctx.beginPath();
      ctx.arc(this.x, this.y, CONFIG.radius, 0, Math.PI * 2);
      ctx.fillStyle = 'rgba(120, 190, 255, 0.85)';
      ctx.fill();
    }
  }

  function init() {
    particles = [];
    for (let i = 0; i < CONFIG.count; i++) particles.push(new Particle());
  }

  function drawConnections() {
    for (let i = 0; i < particles.length; i++) {
      for (let j = i + 1; j < particles.length; j++) {
        const dx = particles[i].x - particles[j].x;
        const dy = particles[i].y - particles[j].y;
        const d = Math.sqrt(dx * dx + dy * dy);
        if (d < CONFIG.maxDist) {
          const alpha = (1 - d / CONFIG.maxDist) * 0.35;
          ctx.strokeStyle = `rgba(80, 160, 255, ${alpha})`;
          ctx.lineWidth = 0.7;
          ctx.beginPath();
          ctx.moveTo(particles[i].x, particles[i].y);
          ctx.lineTo(particles[j].x, particles[j].y);
          ctx.stroke();
        }
      }
    }
  }

  function loop(now) {
    requestAnimationFrame(loop);
    if (paused) return;

    const dt = now - lastFrame;
    lastFrame = now;
    frameCount++;

    if (dt > 0) {
      const instantFps = 1000 / dt;
      fps = fps * 0.9 + instantFps * 0.1;
    }
    if (frameCount % 30 === 0) {
      const fpsEl = document.getElementById('statFps');
      const msEl = document.getElementById('statMs');
      if (fpsEl) fpsEl.textContent = Math.round(fps);
      if (msEl) msEl.textContent = (1000 / fps).toFixed(1);
    }

    ctx.clearRect(0, 0, w, h);

    // slight radial glow
    const grad = ctx.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, Math.max(w, h) * 0.6);
    grad.addColorStop(0, 'rgba(20, 40, 80, 0.25)');
    grad.addColorStop(1, 'rgba(5, 7, 13, 0.1)');
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, w, h);

    particles.forEach(p => { p.update(); p.draw(); });
    drawConnections();
  }

  window.addEventListener('resize', () => {
    w = canvas.width = window.innerWidth;
    h = canvas.height = window.innerHeight;
    CONFIG.count = Math.floor((w * h) / 14000);
    init();
  });

  window.__toggleParticles = () => {
    paused = !paused;
    return paused;
  };

  init();
  requestAnimationFrame(loop);
})();