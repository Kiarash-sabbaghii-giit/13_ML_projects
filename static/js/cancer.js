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
    const payload = {};
    for (const [key, value] of fd.entries()) {
      if (key === 'csrfmiddlewaretoken' || key === 'model') continue;
      payload[key] = parseFloat(value);
    }

    predictBtn.disabled = true;
    predictBtn.querySelector('.btn-label').textContent = 'Running...';
    resultBox.innerHTML = `<div class="result-empty"><p>Running model...</p></div>`;

    try {
      const res = await fetch('/cancer/api/predict/', {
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
    const isMalignant = data.class_index === 0;
    const label = data.label.toUpperCase();
    const pMal = data.probability_malignant != null ? (data.probability_malignant * 100).toFixed(1) : null;
    const pBen = data.probability_benign != null ? (data.probability_benign * 100).toFixed(1) : null;

    let html = `<div class="result-content">`;

    html += `
      <div class="result-class ${isMalignant ? 'danger-result' : 'ok-result'}">
        <div class="icon"><svg width="46" height="46"><use href="#icon-shield"/></svg></div>
        <div class="label">PREDICTED RESULT</div>
        <div class="name">${label}</div>
      </div>`;

    if (pMal !== null) {
      html += '<h3 style="margin-top:20px;">Confidence</h3>';
      html += `
        <div class="prob-bar">
          <div class="prob-bar-header"><span>benign</span><b>${pBen}%</b></div>
          <div class="prob-track"><div class="prob-fill prob-ok" style="width:${pBen}%"></div></div>
        </div>
        <div class="prob-bar">
          <div class="prob-bar-header"><span>malignant</span><b>${pMal}%</b></div>
          <div class="prob-track"><div class="prob-fill prob-danger" style="width:${pMal}%"></div></div>
        </div>`;
    }

    html += `<p class="muted" style="margin-top:8px;font-size:11px">Model: xgboost</p>`;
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
            <th>Mean Features (R, T, P, A, S, C, Cv, CP, Sy, FD)</th>
            <th>Result</th><th>Prob. (malignant)</th><th>Time</th>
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

    const probStr = data.probability_malignant != null
      ? (data.probability_malignant * 100).toFixed(1) + '%'
      : '—';

    const meanStr = [
      payload['mean radius'], payload['mean texture'], payload['mean perimeter'], payload['mean area'],
      payload['mean smoothness'], payload['mean compactness'], payload['mean concavity'],
      payload['mean concave points'], payload['mean symmetry'], payload['mean fractal dimension']
    ].join(', ');

    const tr = document.createElement('tr');
    tr.className = 'row-new';
    tr.innerHTML = `
      <td class="mono">${meanStr}</td>
      <td><span class="class-pill ${data.class_index === 0 ? 'danger-pill' : 'ok-pill'}">${data.label}</span></td>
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