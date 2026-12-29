document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('predictForm');
  const resultBox = document.getElementById('resultBox');
  const predictBtn = document.getElementById('predictBtn');
  const historyWrapper = document.getElementById('historyWrapper');
  const historyCount = document.getElementById('historyCount');
  if (!form) return;

  // Samples
  const SAMPLES = {
    buy: { gender: 'Male', age: 40, salary: 80000 },
    notBuy: { gender: 'Female', age: 22, salary: 25000 },
  };

  function fillForm(sample) {
    for (const [name, value] of Object.entries(sample)) {
      const el = form.querySelector(`[name="${name}"]`);
      if (el) el.value = value;
    }
  }
  const bBuy = document.getElementById('loadBuyBtn');
  const bNotBuy = document.getElementById('loadNotBuyBtn');
  if (bBuy) bBuy.addEventListener('click', () => fillForm(SAMPLES.buy));
  if (bNotBuy) bNotBuy.addEventListener('click', () => fillForm(SAMPLES.notBuy));

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const fd = new FormData(form);
    const payload = {
      gender: fd.get('gender'),
      age: parseFloat(fd.get('age')),
      salary: parseFloat(fd.get('salary')),
    };

    predictBtn.disabled = true;
    predictBtn.querySelector('.btn-label').textContent = 'Predicting...';
    resultBox.innerHTML = `<div class="result-empty"><p>Predicting...</p></div>`;

    try {
      const res = await fetch('/social_ads/api/predict/', {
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
      predictBtn.querySelector('.btn-label').textContent = 'Predict Purchase';
    }
  });

  function renderResult(data) {
    const isPurchased = data.class_index === 1;
    const label = data.label.toUpperCase().replace('_', ' ');
    const pBuy = data.probability_purchased != null ? (data.probability_purchased * 100).toFixed(1) : null;
    const pNotBuy = data.probability_not_purchased != null ? (data.probability_not_purchased * 100).toFixed(1) : null;

    let html = `<div class="result-content">`;

    html += `
      <div class="result-class ${isPurchased ? 'ok-result' : 'danger-result'}">
        <div class="icon"><svg width="46" height="46"><use href="#icon-users"/></svg></div>
        <div class="label">PREDICTED RESULT</div>
        <div class="name">${label}</div>
      </div>`;

    if (pBuy !== null) {
      html += '<h3 style="margin-top:20px;">Confidence</h3>';
      html += `
        <div class="prob-bar">
          <div class="prob-bar-header"><span>not purchased</span><b>${pNotBuy}%</b></div>
          <div class="prob-track"><div class="prob-fill prob-danger" style="width:${pNotBuy}%"></div></div>
        </div>
        <div class="prob-bar">
          <div class="prob-bar-header"><span>purchased</span><b>${pBuy}%</b></div>
          <div class="prob-track"><div class="prob-fill prob-ok" style="width:${pBuy}%"></div></div>
        </div>`;
    }

    html += `<p class="muted" style="margin-top:8px;font-size:11px">Model: SVM (best)</p>`;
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
            <th>Gender / Age / Salary</th>
            <th>Result</th><th>Prob. (buy)</th><th>Time</th>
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

    const prob = data.probability_purchased != null
      ? (data.probability_purchased * 100).toFixed(1) + '%'
      : '—';

    const tr = document.createElement('tr');
    tr.className = 'row-new';
    tr.innerHTML = `
      <td class="mono">${payload.gender} / ${payload.age} / ${payload.salary}</td>
      <td><span class="class-pill ${data.class_index === 1 ? 'ok-pill' : 'danger-pill'}">${data.label}</span></td>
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