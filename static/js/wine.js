document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('predictForm');
  const resultBox = document.getElementById('resultBox');
  const predictBtn = document.getElementById('predictBtn');
  const historyWrapper = document.getElementById('historyWrapper');
  const historyCount = document.getElementById('historyCount');
  if (!form) return;

  // ===== Samples =====
  const SAMPLES = {
    class1: {
      alcohol: 13.2, malic_acid: 1.78, ash: 2.14, alcalinity_of_ash: 11.2, magnesium: 100,
      total_phenols: 2.65, flavanoids: 2.76, nonflavanoid_phenols: 0.26, proanthocyanins: 1.28,
      color_intensity: 4.38, hue: 1.05, 'od280/od315_of_diluted_wines': 3.4, proline: 1050,
    },
    class2: {
      alcohol: 12.37, malic_acid: 0.94, ash: 1.36, alcalinity_of_ash: 10.6, magnesium: 88,
      total_phenols: 1.98, flavanoids: 0.57, nonflavanoid_phenols: 0.28, proanthocyanins: 0.42,
      color_intensity: 1.95, hue: 1.05, 'od280/od315_of_diluted_wines': 1.82, proline: 520,
    },
    class3: {
      alcohol: 13.16, malic_acid: 2.36, ash: 2.67, alcalinity_of_ash: 18.6, magnesium: 101,
      total_phenols: 2.8, flavanoids: 3.24, nonflavanoid_phenols: 0.3, proanthocyanins: 2.81,
      color_intensity: 5.68, hue: 1.03, 'od280/od315_of_diluted_wines': 3.17, proline: 1185,
    },
  };

  function fillForm(sample) {
    for (const [name, value] of Object.entries(sample)) {
      const el = form.querySelector(`[name="${name}"]`);
      if (el) el.value = value;
    }
  }
  const b1 = document.getElementById('loadClass1Btn');
  const b2 = document.getElementById('loadClass2Btn');
  const b3 = document.getElementById('loadClass3Btn');
  if (b1) b1.addEventListener('click', () => fillForm(SAMPLES.class1));
  if (b2) b2.addEventListener('click', () => fillForm(SAMPLES.class2));
  if (b3) b3.addEventListener('click', () => fillForm(SAMPLES.class3));

  // ===== Submit =====
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const fd = new FormData(form);
    const payload = {};
    for (const [key, value] of fd.entries()) {
      if (key === 'csrfmiddlewaretoken' || key === 'model') continue;
      payload[key] = parseFloat(value);
    }

    predictBtn.disabled = true;
    predictBtn.querySelector('.btn-label').textContent = 'Running...';
    resultBox.innerHTML = `<div class="result-empty"><p>Running model...</p></div>`;

    try {
      const res = await fetch('/wine/api/predict/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'X-CSRFToken': getCSRFToken() },
        body: JSON.stringify(payload),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || 'Error');

      renderResult(data);
      prependHistory(payload, data);
      if (historyCount && data.history_count !== undefined) {
        historyCount.textContent = data.history_count + ' total';
      }
    } catch (err) {
      resultBox.innerHTML = `<div class="result-empty error-text"><p>${err.message}</p></div>`;
    } finally {
      predictBtn.disabled = false;
      predictBtn.querySelector('.btn-label').textContent = 'Run Prediction';
    }
  });

  function renderResult(data) {
    const idx = data.class_index;
    const label = data.label;
    const proba = data.probabilities;

    const colorClass = idx === 0 ? 'ok-result' : (idx === 1 ? '' : 'danger-result');
    const emojiClass = idx === 0 ? 'ok-result' : (idx === 1 ? 'ok-result' : 'ok-result');

    let html = `<div class="result-content">`;

    html += `
      <div class="result-class ${idx === 2 ? 'danger-result' : 'ok-result'}" style="background:linear-gradient(135deg, rgba(180, 100, 255, 0.15), rgba(255, 130, 90, 0.1)); border-color: rgba(180,100,255,0.3);">
        <div class="icon"><svg width="46" height="46"><use href="#icon-wine"/></svg></div>
        <div class="label">PREDICTED CLASS</div>
        <div class="name">${label}</div>
      </div>`;

    if (proba && proba.length) {
      html += '<h3 style="margin-top:20px;">Confidence</h3>';
      const labels = ['Class 1 (low)', 'Class 2 (medium)', 'Class 3 (high)'];
      const colors = ['prob-ok', 'prob-ok', 'prob-ok'];
      proba.forEach((p, i) => {
        const pct = (p * 100).toFixed(1);
        html += `
          <div class="prob-bar">
            <div class="prob-bar-header"><span>${labels[i] || ('class_' + i)}</span><b>${pct}%</b></div>
            <div class="prob-track"><div class="prob-fill ${colors[i]}" style="width:${pct}%"></div></div>
          </div>`;
      });
    }

    html += `<p class="muted" style="margin-top:8px;font-size:11px">Model: logistic regression</p>`;
    html += `</div>`;
    resultBox.innerHTML = html;
  }

  function prependHistory(payload, data) {
    const empty = document.getElementById('emptyHistory');
    if (empty) empty.remove();

    let tbody = document.getElementById('historyBody');
    if (!tbody) {
      historyWrapper.innerHTML = `
        <table class="history-table">
          <thead><tr>
            <th>Features (Alcohol, Malic, Ash, Alcalinity, Mg, ...)</th>
            <th>Class</th><th>Prob.</th><th>Time</th>
          </tr></thead>
          <tbody id="historyBody"></tbody>
        </table>`;
      tbody = document.getElementById('historyBody');
    }

    const now = new Date();
    const time = now.getFullYear() + '-' +
      String(now.getMonth() + 1).padStart(2, '0') + '-' +
      String(now.getDate()).padStart(2, '0') + ' ' +
      String(now.getHours()).padStart(2, '0') + ':' +
      String(now.getMinutes()).padStart(2, '0');

    const prob = data.probabilities && data.probabilities[data.class_index] != null
      ? (data.probabilities[data.class_index] * 100).toFixed(1) + '%'
      : '—';

    const featuresStr = [
      payload.alcohol, payload.malic_acid, payload.ash,
      payload.alcalinity_of_ash, payload.magnesium, '...',
    ].join(', ');

    const tr = document.createElement('tr');
    tr.className = 'row-new';
    tr.innerHTML = `
      <td class="mono">${featuresStr}</td>
      <td><span class="class-pill class-${data.class_index}">${data.label}</span></td>
      <td class="mono">${prob}</td>
      <td class="muted-cell">${time}</td>`;
    tbody.prepend(tr);

    while (tbody.children.length > 10) tbody.removeChild(tbody.lastChild);
  }

  function getCSRFToken() {
    const el = document.querySelector('[name=csrfmiddlewaretoken]');
    if (el) return el.value;
    const m = document.cookie.match(/csrftoken=([^;]+)/);
    return m ? m[1] : '';
  }
});