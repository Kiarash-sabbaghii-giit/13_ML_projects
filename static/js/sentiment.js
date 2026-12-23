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
    const payload = { text: fd.get('text') || '' };

    if (!payload.text.trim()) {
      resultBox.innerHTML = `<div class="result-empty error-text"><p>Please enter a comment.</p></div>`;
      return;
    }

    predictBtn.disabled = true;
    predictBtn.querySelector('.btn-label').textContent = 'Analyzing...';
    resultBox.innerHTML = `<div class="result-empty"><p>Analyzing text...</p></div>`;

    try {
      const res = await fetch('/sentiment/api/predict/', {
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
      predictBtn.querySelector('.btn-label').textContent = 'Analyze Comment';
    }
  });

  function renderResult(data) {
    const isSad = data.class_index === 1;
    const label = data.label.toUpperCase();
    const pSad = data.probability_sad != null ? (data.probability_sad * 100).toFixed(1) : null;
    const pHappy = data.probability_happy != null ? (data.probability_happy * 100).toFixed(1) : null;

    // ✅ آیکون بر اساس نتیجه: happy → icon-smile ، sad → icon-frown
    const iconId = isSad ? 'icon-frown' : 'icon-smile';

    let html = `<div class="result-content">`;

    html += `
      <div class="result-class ${isSad ? 'danger-result' : 'ok-result'}">
        <div class="icon"><svg width="46" height="46"><use href="#${iconId}"/></svg></div>
        <div class="label">PREDICTED SENTIMENT</div>
        <div class="name">${label}</div>
      </div>`;

    if (pSad !== null) {
      html += '<h3 style="margin-top:20px;">Confidence</h3>';
      html += `
        <div class="prob-bar">
          <div class="prob-bar-header"><span>happy</span><b>${pHappy}%</b></div>
          <div class="prob-track"><div class="prob-fill prob-ok" style="width:${pHappy}%"></div></div>
        </div>
        <div class="prob-bar">
          <div class="prob-bar-header"><span>sad</span><b>${pSad}%</b></div>
          <div class="prob-track"><div class="prob-fill prob-danger" style="width:${pSad}%"></div></div>
        </div>`;
    }

    if (data.cleaned_text) {
      html += `<p class="muted" style="margin-top:16px;font-size:11px;line-height:1.6;direction:rtl;">
        <b>Cleaned:</b> ${escapeHtml(data.cleaned_text || '(empty after preprocessing)')}</p>`;
    }

    html += `<p class="muted" style="margin-top:8px;font-size:11px">Vector size: ${data.vectorizer_features}</p>`;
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
          <thead><tr><th>Comment</th><th>Result</th><th>Prob. (sad)</th><th>Time</th></tr></thead>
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

    const probStr = data.probability_sad != null
      ? (data.probability_sad * 100).toFixed(1) + '%'
      : '—';

    const tr = document.createElement('tr');
    tr.className = 'row-new';
    tr.innerHTML = `
      <td class="mono" style="max-width:420px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;direction:rtl;">
        ${escapeHtml(payload.text)}
      </td>
      <td><span class="class-pill ${data.class_index === 1 ? 'danger-pill' : 'ok-pill'}">${data.label}</span></td>
      <td class="mono">${probStr}</td>
      <td class="muted-cell">${time}</td>`;
    tbody.prepend(tr);

    while (tbody.children.length > 10) tbody.removeChild(tbody.lastChild);
  }

  function escapeHtml(s) {
    return String(s || '').replace(/[&<>"']/g, c => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
    }[c]));
  }

  function getCSRFToken() {
    const el = document.querySelector('[name=csrfmiddlewaretoken]');
    if (el) return el.value;
    const m = document.cookie.match(/csrftoken=([^;]+)/);
    return m ? m[1] : '';
  }
});