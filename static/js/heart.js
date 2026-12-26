document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('predictForm');
  const resultBox = document.getElementById('resultBox');
  const predictBtn = document.getElementById('predictBtn');
  const historyWrapper = document.getElementById('historyWrapper');
  const historyCount = document.getElementById('historyCount');
  if (!form) return;

  const SAMPLES = {
    disease: {
      Age: 55, Sex: 'M', ChestPainType: 'ASY', RestingBP: 140, Cholesterol: 250,
      FastingBS: 1, RestingECG: 'LVH', MaxHR: 120, ExerciseAngina: 'Y',
      Oldpeak: 2.5, ST_Slope: 'Flat',
    },
    healthy: {
      Age: 40, Sex: 'F', ChestPainType: 'ATA', RestingBP: 110, Cholesterol: 180,
      FastingBS: 0, RestingECG: 'Normal', MaxHR: 170, ExerciseAngina: 'N',
      Oldpeak: 0.0, ST_Slope: 'Up',
    },
  };

  function fillForm(sample) {
    for (const [name, value] of Object.entries(sample)) {
      const el = form.querySelector(`[name="${name}"]`);
      if (el) el.value = value;
    }
  }
  const bDisease = document.getElementById('loadDiseaseBtn');
  const bHealthy = document.getElementById('loadHealthyBtn');
  if (bDisease) bDisease.addEventListener('click', () => fillForm(SAMPLES.disease));
  if (bHealthy) bHealthy.addEventListener('click', () => fillForm(SAMPLES.healthy));

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const fd = new FormData(form);
    const payload = { model: fd.get('model') || 'lr' };
    for (const [key, value] of fd.entries()) {
      if (key === 'csrfmiddlewaretoken' || key === 'model') continue;
      payload[key] = value;
    }

    predictBtn.disabled = true;
    predictBtn.querySelector('.btn-label').textContent = 'Running...';
    resultBox.innerHTML = `<div class="result-empty"><p>Running model...</p></div>`;

    try {
      const res = await fetch('/heart/api/predict/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'X-CSRFToken': getCSRFToken() },
        body: JSON.stringify(payload),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || 'Error');

      renderResult(data, payload.model);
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

  function renderResult(data, modelName) {
    const isDisease = data.class_index === 1;
    const label = data.label.toUpperCase();
    const pDisease = data.probability_disease != null ? (data.probability_disease * 100).toFixed(1) : null;
    const pHealthy = data.probability_healthy != null ? (data.probability_healthy * 100).toFixed(1) : null;

    let html = `<div class="result-content">`;

    html += `
      <div class="result-class ${isDisease ? 'danger-result' : 'ok-result'}">
        <div class="icon"><svg width="46" height="46"><use href="#icon-activity"/></svg></div>
        <div class="label">PREDICTED RESULT</div>
        <div class="name">${label}</div>
      </div>`;

    if (pDisease !== null) {
      html += '<h3 style="margin-top:20px;">Confidence</h3>';
      html += `
        <div class="prob-bar">
          <div class="prob-bar-header"><span>healthy</span><b>${pHealthy}%</b></div>
          <div class="prob-track"><div class="prob-fill prob-ok" style="width:${pHealthy}%"></div></div>
        </div>
        <div class="prob-bar">
          <div class="prob-bar-header"><span>disease</span><b>${pDisease}%</b></div>
          <div class="prob-track"><div class="prob-fill prob-danger" style="width:${pDisease}%"></div></div>
        </div>`;
    }

    html += `<p class="muted" style="margin-top:8px;font-size:11px">Model: ${modelName}</p>`;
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
            <th>Model</th>
            <th>Age / Sex / BP / Chol / MaxHR / Oldpeak</th>
            <th>Result</th><th>Prob.</th><th>Time</th>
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

    const prob = data.probability_disease != null
      ? (data.probability_disease * 100).toFixed(1) + '%'
      : '—';

    const sexDisplay = (payload.Sex === 'M' || payload.Sex === 1 || payload.Sex === '1') ? 'M' : 'F';

    const tr = document.createElement('tr');
    tr.className = 'row-new';
    tr.innerHTML = `
      <td><span class="model-chip">${payload.model}</span></td>
      <td class="mono">${payload.Age} / ${sexDisplay} / ${payload.RestingBP} / ${payload.Cholesterol} / ${payload.MaxHR} / ${payload.Oldpeak}</td>
      <td><span class="class-pill ${data.class_index === 1 ? 'danger-pill' : 'ok-pill'}">${data.label}</span></td>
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