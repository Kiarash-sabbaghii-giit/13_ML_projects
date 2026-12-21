document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('predictForm');
  const resultBox = document.getElementById('resultBox');
  const predictBtn = document.getElementById('predictBtn');
  const historyWrapper = document.getElementById('historyWrapper');
  const historyCount = document.getElementById('historyCount');
  if (!form) return;

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const fd = new FormData(form);
    const payload = {
      pregnancies: parseFloat(fd.get('pregnancies')),
      glucose: parseFloat(fd.get('glucose')),
      blood_pressure: parseFloat(fd.get('blood_pressure')),
      skin_thickness: parseFloat(fd.get('skin_thickness')),
      insulin: parseFloat(fd.get('insulin')),
      bmi: parseFloat(fd.get('bmi')),
      diabetes_pedigree_function: parseFloat(fd.get('diabetes_pedigree_function')),
      age: parseFloat(fd.get('age')),
      model: fd.get('model'),
    };

    predictBtn.disabled = true;
    predictBtn.querySelector('.btn-label').textContent = 'Running...';
    resultBox.innerHTML = `<div class="result-empty"><p>Running model...</p></div>`;

    try {
      const res = await fetch('/diabetes/api/predict/', {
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
    const isDiabetic = data.class_index === 1;
    const label = data.label;
    const probDiabetic = data.probability_diabetic != null ? (data.probability_diabetic * 100).toFixed(1) : null;
    const probHealthy = data.probability_healthy != null ? (data.probability_healthy * 100).toFixed(1) : null;

    let html = `<div class="result-content">`;

    // Result block
    html += `
      <div class="result-class ${isDiabetic ? 'danger-result' : 'ok-result'}">
        <div class="icon"><svg width="46" height="46"><use href="#icon-heart"/></svg></div>
        <div class="label">PREDICTED RESULT</div>
        <div class="name">${label}</div>
      </div>`;

    // Probabilities
    if (probDiabetic !== null) {
      html += '<h3 style="margin-top:20px;">Confidence</h3>';
      html += `
        <div class="prob-bar">
          <div class="prob-bar-header"><span>Healthy</span><b>${probHealthy}%</b></div>
          <div class="prob-track"><div class="prob-fill prob-ok" style="width:${probHealthy}%"></div></div>
        </div>
        <div class="prob-bar">
          <div class="prob-bar-header"><span>Diabetic</span><b>${probDiabetic}%</b></div>
          <div class="prob-track"><div class="prob-fill prob-danger" style="width:${probDiabetic}%"></div></div>
        </div>`;
    }

    // Scaled features preview (transparency for user)
    if (data.scaled_features && data.scaled_features.length) {
      html += `<p class="muted" style="margin-top:16px;font-size:11px">
        Scaled internally: ${data.scaled_features.slice(0, 3).join(', ')}...</p>`;
    }

    html += `<p class="muted" style="margin-top:8px;font-size:11px">Model: xgb</p>`;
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
            <th>Features (Preg, Glu, BP, Skin, Ins, BMI, DPF, Age)</th>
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

    const probStr = data.probability_diabetic != null
      ? (data.probability_diabetic * 100).toFixed(1) + '%'
      : '—';

    const tr = document.createElement('tr');
    tr.className = 'row-new';
    tr.innerHTML = `
      <td class="mono">${payload.pregnancies}, ${payload.glucose}, ${payload.blood_pressure},
        ${payload.skin_thickness}, ${payload.insulin}, ${payload.bmi},
        ${payload.diabetes_pedigree_function}, ${payload.age}</td>
      <td><span class="class-pill ${data.class_index === 1 ? 'danger-pill' : 'ok-pill'}">${data.label}</span></td>
      <td class="mono">${probStr}</td>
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