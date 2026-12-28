document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('predictForm');
  const resultBox = document.getElementById('resultBox');
  const predictBtn = document.getElementById('predictBtn');
  const historyWrapper = document.getElementById('historyWrapper');
  const historyCount = document.getElementById('historyCount');
  if (!form) return;

  const SAMPLE = {
    Sale: 50, weight: 180, resoloution: 1080, ppi: 400,
    'cpu core': 8, 'cpu freq': 2.4, 'internal mem': 128, ram: 8,
    RearCam: 48, Front_Cam: 16, battery: 4500, thickness: 8.5,
  };

  const sampleBtn = document.getElementById('loadSampleBtn');
  if (sampleBtn) {
    sampleBtn.addEventListener('click', () => {
      for (const [name, value] of Object.entries(SAMPLE)) {
        const el = form.querySelector(`[name="${name}"]`);
        if (el) el.value = value;
      }
    });
  }

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const fd = new FormData(form);
    const payload = {};
    for (const [key, value] of fd.entries()) {
      if (key === 'csrfmiddlewaretoken' || key === 'model') continue;
      payload[key] = parseFloat(value);
    }

    predictBtn.disabled = true;
    predictBtn.querySelector('.btn-label').textContent = 'Predicting...';
    resultBox.innerHTML = `<div class="result-empty"><p>Predicting...</p></div>`;

    try {
      const res = await fetch('/phone/api/predict/', {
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
      predictBtn.querySelector('.btn-label').textContent = 'Predict Price';
    }
  });

  function renderResult(data) {
    const price = data.predicted_price;

    let html = `<div class="result-content">`;

    html += `
      <div class="result-class">
        <div class="icon"><svg width="46" height="46"><use href="#icon-phone"/></svg></div>
        <div class="label">PREDICTED PRICE</div>
        <div class="name price-name">${price}</div>
      </div>`;

    html += `<p class="muted" style="margin-top:12px;font-size:11px">Model: KNN Regressor (Pipeline)</p>`;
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
            <th>Sale / RAM / Battery / Weight / CPU</th>
            <th>Predicted Price</th><th>Time</th>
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

    const tr = document.createElement('tr');
    tr.className = 'row-new';
    tr.innerHTML = `
      <td class="mono">${payload.Sale} / ${payload.ram} / ${payload.battery} / ${payload.weight} / ${payload['cpu core']} cores</td>
      <td><span class="price-pill">${data.predicted_price}</span></td>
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