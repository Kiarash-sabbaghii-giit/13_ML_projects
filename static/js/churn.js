document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('predictForm');
  const resultBox = document.getElementById('resultBox');
  const predictBtn = document.getElementById('predictBtn');
  const historyWrapper = document.getElementById('historyWrapper');
  const historyCount = document.getElementById('historyCount');
  if (!form) return;

  // ===== Samples (Yes/No for HasCrCard / IsActiveMember) =====
  const SAMPLES = {
    churn: {
      CreditScore: 600, Geography: 'Germany', Gender: 'Female', Age: 45,
      Tenure: 2, Balance: 120000, NumOfProducts: 1,
      HasCrCard: 'Yes', IsActiveMember: 'No', EstimatedSalary: 50000,
    },
    stay: {
      CreditScore: 750, Geography: 'France', Gender: 'Male', Age: 30,
      Tenure: 7, Balance: 30000, NumOfProducts: 2,
      HasCrCard: 'Yes', IsActiveMember: 'Yes', EstimatedSalary: 70000,
    },
  };

  function fillForm(sample) {
    for (const [name, value] of Object.entries(sample)) {
      const el = form.querySelector(`[name="${name}"]`);
      if (el) el.value = value;
    }
  }
  const bChurn = document.getElementById('loadChurnBtn');
  const bStay = document.getElementById('loadStayBtn');
  if (bChurn) bChurn.addEventListener('click', () => fillForm(SAMPLES.churn));
  if (bStay) bStay.addEventListener('click', () => fillForm(SAMPLES.stay));

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const fd = new FormData(form);
    const payload = {};
    for (const [key, value] of fd.entries()) {
      if (key === 'csrfmiddlewaretoken' || key === 'model') continue;
      payload[key] = value;
    }

    predictBtn.disabled = true;
    predictBtn.querySelector('.btn-label').textContent = 'Predicting...';
    resultBox.innerHTML = `<div class="result-empty"><p>Predicting...</p></div>`;

    try {
      const res = await fetch('/churn/api/predict/', {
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
      predictBtn.querySelector('.btn-label').textContent = 'Predict Churn';
    }
  });

  function renderResult(data) {
    const isChurned = data.class_index === 1;
    const label = data.label.toUpperCase();
    const pChurn = data.probability_churned != null ? (data.probability_churned * 100).toFixed(1) : null;
    const pStay = data.probability_stayed != null ? (data.probability_stayed * 100).toFixed(1) : null;

    let html = `<div class="result-content">`;

    html += `
      <div class="result-class ${isChurned ? 'danger-result' : 'ok-result'}">
        <div class="icon"><svg width="46" height="46"><use href="#icon-user-x"/></svg></div>
        <div class="label">PREDICTED RESULT</div>
        <div class="name">${label}</div>
      </div>`;

    if (pChurn !== null) {
      html += '<h3 style="margin-top:20px;">Confidence</h3>';
      html += `
        <div class="prob-bar">
          <div class="prob-bar-header"><span>stayed</span><b>${pStay}%</b></div>
          <div class="prob-track"><div class="prob-fill prob-ok" style="width:${pStay}%"></div></div>
        </div>
        <div class="prob-bar">
          <div class="prob-bar-header"><span>churned</span><b>${pChurn}%</b></div>
          <div class="prob-track"><div class="prob-fill prob-danger" style="width:${pChurn}%"></div></div>
        </div>`;
    }

    html += `<p class="muted" style="margin-top:8px;font-size:11px">Model: best churn pipeline</p>`;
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
            <th>Age / Geography / Balance / Products / Active</th>
            <th>Result</th><th>Prob. (churn)</th><th>Time</th>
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

    const prob = data.probability_churned != null
      ? (data.probability_churned * 100).toFixed(1) + '%'
      : '—';

    const tr = document.createElement('tr');
    tr.className = 'row-new';
    tr.innerHTML = `
      <td class="mono">${payload.Age} / ${payload.Geography} / ${payload.Balance} / ${payload.NumOfProducts} / ${payload.IsActiveMember}</td>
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