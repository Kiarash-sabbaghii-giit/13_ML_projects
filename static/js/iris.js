document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('predictForm');
  const resultBox = document.getElementById('resultBox');
  const predictBtn = document.getElementById('predictBtn');
  const historyBody = document.getElementById('historyBody');
  const historyWrapper = document.getElementById('historyWrapper');
  const historyCount = document.getElementById('historyCount');
  if (!form) return;

  const CLASS_ICON = {
    setosa: 'flower',
    versicolor: 'flower',
    virginica: 'flower',
  };

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const fd = new FormData(form);
    const payload = {
      sepal_length: parseFloat(fd.get('sepal_length')),
      sepal_width: parseFloat(fd.get('sepal_width')),
      petal_length: parseFloat(fd.get('petal_length')),
      petal_width: parseFloat(fd.get('petal_width')),
      model: fd.get('model'),
    };

    predictBtn.disabled = true;
    predictBtn.querySelector('.btn-label').textContent = 'Running...';
    resultBox.innerHTML = `<div class="result-empty"><p>Running model...</p></div>`;

    try {
      const res = await fetch('/iris/api/predict/', {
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
    let html = `<div class="result-content">
      <div class="result-class">
        <div class="icon"><svg width="46" height="46"><use href="#icon-${CLASS_ICON[data.class_name] || 'flower'}"/></svg></div>
        <div class="label">PREDICTED CLASS</div>
        <div class="name">${data.class_name}</div>
      </div>`;

    if (data.probabilities_map) {
      html += '<h3 style="margin-top:20px;">Confidence</h3>';
      const sorted = Object.entries(data.probabilities_map).sort((a, b) => b[1] - a[1]);
      sorted.forEach(([cls, prob]) => {
        const pct = (prob * 100).toFixed(1);
        html += `
          <div class="prob-bar">
            <div class="prob-bar-header">
              <span>${cls}</span><b>${pct}%</b>
            </div>
            <div class="prob-track"><div class="prob-fill" style="width:${pct}%"></div></div>
          </div>`;
      });
    }
    html += `<p class="muted" style="margin-top:16px;font-size:11px">Model: ${modelName}</p></div>`;
    resultBox.innerHTML = html;
  }

  function prependHistory(payload, data) {
    // remove empty state
    const empty = document.getElementById('emptyHistory');
    if (empty) empty.remove();

    let table = historyWrapper.querySelector('table');
    let tbody = document.getElementById('historyBody');
    if (!table) {
      historyWrapper.innerHTML = `
        <table class="history-table">
          <thead><tr><th>Model</th><th>Features (SL, SW, PL, PW)</th><th>Class</th><th>Time</th></tr></thead>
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

    const tr = document.createElement('tr');
    tr.className = 'row-new';
    tr.innerHTML = `
      <td><span class="model-chip">${payload.model}</span></td>
      <td class="mono">${payload.sepal_length} , ${payload.sepal_width} , ${payload.petal_length} , ${payload.petal_width}</td>
      <td><span class="class-pill">${data.class_name}</span></td>
      <td class="muted-cell">${time}</td>`;
    tbody.prepend(tr);

    // keep only 10
    while (tbody.children.length > 10) tbody.removeChild(tbody.lastChild);
  }

  function getCSRFToken() {
    const el = document.querySelector('[name=csrfmiddlewaretoken]');
    if (el) return el.value;
    const m = document.cookie.match(/csrftoken=([^;]+)/);
    return m ? m[1] : '';
  }
});