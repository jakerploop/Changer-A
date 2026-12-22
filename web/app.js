/* Panel web de testing — los datos y resultados provienen exclusivamente del API local. */
(() => {
  const TOKEN_KEY = 'testing_dashboard_token';
  const state = {
    token: sessionStorage.getItem(TOKEN_KEY) || '',
    overview: null,
    cases: [],
    runs: [],
    evidence: [],
    lastRun: null,
    polling: null,
    currentRunId: null,
  };

  const $ = (sel) => document.querySelector(sel);
  const $$ = (sel) => Array.from(document.querySelectorAll(sel));
  const esc = (v) => String(v ?? '').replace(/[&<>"']/g, (c) =>
    ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const fmtBytes = (n) => n < 1024 ? `${n} B` : n < 1048576 ? `${(n / 1024).toFixed(1)} KB` : `${(n / 1048576).toFixed(1)} MB`;
  const fmtTime = (iso) => iso ? new Date(iso).toLocaleString('es-PE', { hour12: false }) : '—';
  const badge = (estado) => {
    const map = {
      aprobado: ['ok', 'Aprobado'], completado: ['ok', 'Completado'],
      fallido: ['fail', 'Fallido'], con_fallos: ['fail', 'Con fallos'], error: ['fail', 'Error'],
      pendiente: ['wait', 'Pendiente'], en_ejecucion: ['info', 'En ejecución'],
    };
    const [cls, txt] = map[estado] || ['info', estado];
    return `<span class="badge ${cls}">${esc(txt)}</span>`;
  };

  function alert(msg, tipo = 'error') {
    const bar = $('#alert-bar');
    bar.className = `alert-bar ${tipo}`;
    bar.textContent = msg;
    bar.classList.remove('hidden');
    setTimeout(() => bar.classList.add('hidden'), 6000);
  }

  async function apiFetch(url, options = {}) {
    const headers = { ...(options.headers || {}) };
    if (state.token) headers['X-Dashboard-Token'] = state.token;
    const resp = await fetch(url, { ...options, headers });
    if (resp.status === 401) {
      $('#auth-modal').classList.remove('hidden');
      throw new Error('Token de acceso requerido');
    }
    const data = await resp.json().catch(() => ({}));
    if (!resp.ok) throw new Error(data.error || `HTTP ${resp.status}`);
    return data;
  }

  async function fetchEvidenceBlob(url) {
    const headers = {};
    if (state.token) headers['X-Dashboard-Token'] = state.token;
    const resp = await fetch(url, { headers });
    if (!resp.ok) throw new Error(`No se pudo cargar evidencia (HTTP ${resp.status})`);
    return resp.blob();
  }

  const SECTION_TITLES = {
    panel: 'Panel principal', semanas: 'Semanas', casos: 'Casos de prueba',
    ejecucion: 'Ejecución de pruebas', evidencias: 'Evidencias', reportes: 'Reportes',
  };

  function go(section) {
    if (!SECTION_TITLES[section]) section = 'panel';
    $$('.section').forEach((s) => s.classList.remove('active'));
    $(`#section-${section}`).classList.add('active');
    $$('.nav-link').forEach((b) => b.classList.toggle('active', b.dataset.section === section));
    $('#section-title').textContent = SECTION_TITLES[section];
    $('#sidebar').classList.remove('open');
    location.hash = section;
    if (section === 'casos') renderCases();
    if (section === 'evidencias') renderEvidence();
    if (section === 'reportes') renderReports();
  }

  function renderStats(container, resumen) {
    const pct = resumen.porcentaje_exito;
    container.innerHTML = `
      <div class="stat"><div class="stat-label">Pruebas ejecutadas</div><div class="stat-value">${resumen.total_pruebas_ejecutadas}</div><div class="stat-sub">${resumen.ejecuciones_registradas} ejecuciones registradas</div></div>
      <div class="stat ok"><div class="stat-label">Aprobadas</div><div class="stat-value">${resumen.aprobadas}</div><div class="stat-sub">Resultados reales en verde</div></div>
      <div class="stat fail"><div class="stat-label">Fallidas</div><div class="stat-value">${resumen.fallidas}</div><div class="stat-sub">Con error o aserción no cumplida</div></div>
      <div class="stat rate"><div class="stat-label">Porcentaje de éxito</div><div class="stat-value">${pct}%</div><div class="stat-sub">Calculado sobre ejecuciones reales</div></div>
      <div class="stat"><div class="stat-label">Evidencias</div><div class="stat-value">${resumen.archivos_evidencia}</div><div class="stat-sub">Capturas, logs y reportes</div></div>`;
  }

  function renderPanel() {
    const o = state.overview;
    if (!o) return;
    $('#hero-project').textContent = o.proyecto;
    $('#hero-desc').textContent = 'Sistema verificable: cada resultado se obtiene al ejecutar realmente Selenium, Newman o JUnit desde este panel.';
    $('#hero-meta').innerHTML = [
      o.estudiante, o.institucion,
      `SUT: ${o.sistema_bajo_prueba.nombre || '—'}`,
      `Última actualización: ${fmtTime(o.servidor.hora_actual)}`,
    ].map((t) => `<span class="pill">${esc(t)}</span>`).join('');
    $('#last-update').textContent = `Actualizado ${fmtTime(o.servidor.hora_actual)}`;
    renderStats($('#stats-grid'), o.resumen);

    $('#panel-weeks').innerHTML = o.semanas.map((w) => `
      <div class="mini-row"><div><strong>Semana ${w.numero} · ${esc(w.titulo)}</strong><span>${esc(w.detalle)}</span></div>${badge('completado')}</div>`).join('');

    $('#panel-tools').innerHTML = o.herramientas.map((t) => `
      <div class="tool-item"><div class="tool-badge">${esc(t.nombre.slice(0, 2).toUpperCase())}</div>
      <div><strong>${esc(t.nombre)}</strong><span>${esc(t.uso)}</span></div></div>`).join('');

    const last = o.resumen.ultima_ejecucion;
    $('#panel-last-run').innerHTML = last ? `
      <div class="mini-row"><div><strong>${esc(last.id)} · ${fmtTime(last.started_at)}</strong>
      <span>Suites: ${Object.keys(last.suites || {}).join(', ')} · Duración ${(last.duration_ms / 1000).toFixed(1)} s</span></div>
      <div style="display:flex;gap:8px;align-items:center">${badge(last.status)}
      <span class="pill">${last.passed}/${last.total} aprobadas</span></div></div>` :
      `<p class="muted">Todavía no hay ejecuciones registradas. Use «Ejecutar Semana 2» para generar resultados reales.</p>`;

    $('#repo-link').href = o.repositorio;
  }

  function renderWeeks() {
    const o = state.overview;
    if (!o) return;
    $('#weeks-list').innerHTML = o.semanas.map((w) => `
      <article class="week-card">
        <div class="week-top"><div><div class="week-num">Semana ${w.numero}</div><h3>${esc(w.titulo)}</h3></div>${badge('completado')}</div>
        <p>${esc(w.detalle || '')}</p>
        <div>${w.indicador ? `<span class="muted">Indicador:</span> ${esc(w.indicador)}` : ''}</div>
        ${w.instrumento ? `<div class="muted">Instrumento de evaluación: ${esc(w.instrumento)}</div>` : ''}
        ${w.evidencia ? `<div class="week-meta">Evidencia: ${esc(w.evidencia)}</div>` : ''}
        ${(w.entregables || []).length ? `<div class="tag-list">${w.entregables.map((e) => `<span class="tag">${esc(e)}</span>`).join('')}</div>` : ''}
      </article>`).join('');
    const c = o.criterio_aceptacion || {};
    $('#acceptance-criteria').innerHTML = `
      <div><b>Dado que</b> ${esc(c.dado)}</div>
      <div><b>Cuando</b> ${esc(c.cuando)}</div>
      <div><b>Entonces</b> ${esc(c.entonces)}</div>`;
  }

  function renderCases() {
    const q = $('#case-search').value.trim().toLowerCase();
    const est = $('#case-status-filter').value;
    const pri = $('#case-priority-filter').value;
    const lista = state.cases.filter((c) => {
      const txt = [c.id, c.nombre, c.descripcion, c.datos, c.procedimiento, c.resultado_obtenido].join(' ').toLowerCase();
      return (!q || txt.includes(q)) && (!est || c.estado === est) && (!pri || c.prioridad === pri);
    });
    $('#cases-count').textContent = `${lista.length} de ${state.cases.length} casos`;
    $('#cases-body').innerHTML = lista.length ? lista.map((c) => `
      <tr class="clickable" data-case="${esc(c.id)}">
        <td class="cell-id">${esc(c.id)}</td>
        <td><strong>${esc(c.nombre)}</strong><div class="cell-small">${esc(c.objetivo)}</div></td>
        <td class="cell-small">${esc(c.procedimiento)}</td>
        <td class="cell-small">${esc(c.datos)}</td>
        <td class="cell-small">${esc(c.resultado_esperado)}</td>
        <td class="cell-detail">${esc(c.resultado_obtenido || 'Pendiente de ejecución')}${c.error ? `<div class="error-detail">${esc(c.error.split('|')[0])}</div>` : ''}</td>
        <td>${badge(c.estado)}</td>
        <td>${c.evidencia ? `<button class="link-btn ev-open" data-evidence="${esc(c.evidencia)}">Ver evidencia</button>` : '—'}</td>
      </tr>`).join('') : '<tr><td colspan="8" class="muted">No hay casos que coincidan con el filtro.</td></tr>';

    $$('#cases-body tr[data-case]').forEach((tr) => tr.addEventListener('click', (e) => {
      if (e.target.closest('.ev-open')) return;
      showCaseModal(state.cases.find((c) => c.id === tr.dataset.case));
    }));
    bindEvidenceButtons();
  }

  function showCaseModal(c) {
    if (!c) return;
    $('#modal-case-title').textContent = `${c.id} — ${c.nombre}`;
    $('#modal-case-body').innerHTML = `
      <dl class="detail-grid">
        <dt>Descripción</dt><dd>${esc(c.descripcion)}</dd>
        <dt>Objetivo</dt><dd>${esc(c.objetivo)}</dd>
        <dt>Precondición</dt><dd>${esc(c.precondicion)}</dd>
        <dt>Procedimiento</dt><dd><ol class="detail-steps">${(c.pasos || []).map((p) => `<li>${esc(p)}</li>`).join('')}</ol></dd>
        <dt>Datos utilizados</dt><dd>${esc(c.datos)}${c.datos_detalle ? ` (${Object.entries(c.datos_detalle).map(([k, v]) => `${k}=${v}`).join(', ')})` : ''}</dd>
        <dt>Resultado esperado</dt><dd>${esc(c.resultado_esperado)}</dd>
        <dt>Resultado obtenido</dt><dd>${esc(c.resultado_obtenido || 'Pendiente de ejecución')}</dd>
        <dt>Estado</dt><dd>${badge(c.estado)}</dd>
        <dt>Prioridad / Tipo</dt><dd>${esc(c.prioridad)} · ${esc(c.tipo)}</dd>
        ${c.error ? `<dt>Detalle del error</dt><dd class="error-detail">${esc(c.error)}</dd>` : ''}
        <dt>Evidencia</dt><dd>${c.evidencia ? `<button class="link-btn ev-open" data-evidence="${esc(c.evidencia)}">Abrir ${esc(c.evidencia.split('/').pop())}</button>` : 'Pendiente de ejecución'}</dd>
        ${c.ejecutado_en ? `<dt>Ejecutado</dt><dd>${fmtTime(c.ejecutado_en)}</dd>` : ''}
      </dl>`;
    $('#case-modal').classList.remove('hidden');
    bindEvidenceButtons();
  }

  function renderCasePicker() {
    $('#case-checkboxes').innerHTML = state.cases.map((c) => `
      <label class="case-check"><input type="checkbox" value="${esc(c.id)}" checked> ${esc(c.id)} · ${esc(c.nombre)}</label>`).join('');
  }

  function selectedCaseIds() {
    return $$('#case-checkboxes input:checked').map((i) => i.value);
  }

  function updateSuiteUI() {
    const suite = $('input[name="suite"]:checked').value;
    $$('.suite-card').forEach((c) => c.classList.toggle('selected', c.querySelector('input').checked));
    $('#case-picker').classList.toggle('hidden', suite !== 'semana2');
  }

  async function startRun(suite, caseIds = null) {
    if (state.polling) return;
    const btn = $('#btn-run');
    btn.disabled = true;
    $('#btn-rerun').disabled = true;
    $('#run-status').textContent = 'Iniciando proceso real…';
    $('#run-result-card').classList.add('hidden');
    $('#run-progress-card').classList.remove('hidden');
    $('#progress-fill').style.width = '10%';
    const t0 = Date.now();
    $('#progress-time').textContent = '0 s';
    state.elapsedTimer = setInterval(() => { $('#progress-time').textContent = `${Math.floor((Date.now() - t0) / 1000)} s`; }, 1000);

    try {
      const body = { suite };
      if (suite === 'semana2' && caseIds) body.case_ids = caseIds;
      const resp = await apiFetch('/api/run', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
      });
      $('#progress-title').textContent = `Ejecutando ${suite} (ID: ${resp.run_id})…`;
      await pollRun(resp.run_id);
    } catch (err) {
      clearInterval(state.elapsedTimer);
      state.polling = null;
      $('#run-progress-card').classList.add('hidden');
      btn.disabled = false;
      $('#btn-rerun').disabled = false;
      $('#run-status').textContent = '';
      alert(err.message);
    }
  }

  async function pollRun(runId) {
    state.currentRunId = runId;
    state.polling = true;
    const poll = async () => {
      try {
        const run = await apiFetch(`/api/runs/${encodeURIComponent(runId)}`);
        if (run.status === 'en_ejecucion') {
          $('#progress-fill').style.width = '55%';
          state.polling = setTimeout(poll, 1500);
          return;
        }
        clearTimeout(state.polling);
        clearInterval(state.elapsedTimer);
        state.polling = null;
        $('#run-progress-card').classList.add('hidden');
        $('#btn-run').disabled = false;
        $('#btn-rerun').disabled = false;
        $('#btn-rerun').classList.remove('hidden');
        $('#run-status').textContent = `Última ejecución: ${run.status === 'completado' ? 'completada' : 'con fallos'}`;
        state.lastRun = run;
        showRunResult(run);
        await refreshAll();
        alert(`Ejecución ${run.id}: ${run.passed}/${run.total} aprobadas, ${run.failed} fallidas`,
              run.failed ? 'error' : 'info');
      } catch (err) {
        clearTimeout(state.polling);
        clearInterval(state.elapsedTimer);
        state.polling = null;
        $('#run-progress-card').classList.add('hidden');
        $('#btn-run').disabled = false;
        $('#btn-rerun').disabled = false;
        alert(err.message);
      }
    };
    state.polling = setTimeout(poll, 800);
  }

  function showRunResult(run) {
    $('#run-result-card').classList.remove('hidden');
    $('#run-result-meta').innerHTML = `${esc(run.id)} · ${fmtTime(run.finished_at)} · ${(run.duration_ms / 1000).toFixed(1)} s`;
    $('#run-result-summary').innerHTML = `
      <span class="pill">Total: <strong>${run.total}</strong></span>
      <span class="badge ok">Aprobadas: ${run.passed}</span>
      <span class="badge fail">Fallidas: ${run.failed}</span>
      <span class="pill">Éxito: ${run.total ? Math.round(100 * run.passed / run.total) : 0}%</span>
      ${badge(run.status)}`;
    const suiteSel = $('#result-suite-filter');
    suiteSel.innerHTML = '<option value="">Todas las suites</option>' +
      Object.keys(run.suites || {}).map((s) => `<option value="${esc(s)}">${esc(s)}</option>`).join('');
    renderRunResultTable();
  }

  function renderRunResultTable() {
    const run = state.lastRun;
    if (!run) return;
    const sf = $('#result-suite-filter').value;
    const ef = $('#result-status-filter').value;
    const rows = [];
    Object.entries(run.suites || {}).forEach(([suite, data]) => {
      if (sf && sf !== suite) return;
      (data.cases || []).forEach((c) => {
        if (ef && c.estado !== ef) return;
        rows.push(`<tr>
          <td class="cell-id">${esc(c.id)}</td>
          <td><strong>${esc(c.nombre)}</strong><div class="cell-small">${esc(c.objetivo || c.descripcion || '')}</div></td>
          <td class="cell-small">${esc(c.herramienta || data.tool || suite)}</td>
          <td class="cell-small">${esc(c.esperado || '—')}</td>
          <td class="cell-detail">${esc(c.obtenido || '—')}${c.error ? `<div class="error-detail">${esc(c.error)}</div>` : ''}</td>
          <td>${badge(c.estado)}</td>
          <td>${c.evidencia ? `<button class="link-btn ev-open" data-evidence="${esc(c.evidencia)}">Ver</button>` : '—'}</td>
        </tr>`);
      });
    });
    $('#run-result-body').innerHTML = rows.length ? rows.join('') : '<tr><td colspan="7" class="muted">Sin resultados para este filtro.</td></tr>';
    bindEvidenceButtons();
  }

  async function openEvidence(rawPath) {
    const url = rawPath.startsWith('/') ? rawPath : '/' + rawPath;
    const nombre = url.split('/').pop();
    try {
      const blob = await fetchEvidenceBlob(url);
      const objUrl = URL.createObjectURL(blob);
      if (/\.(png|jpe?g|gif|webp)$/i.test(nombre)) {
        $('#image-title').textContent = nombre;
        $('#image-full').src = objUrl;
        $('#image-modal').classList.remove('hidden');
      } else {
        const texto = await blob.text();
        $('#modal-case-title').textContent = nombre;
        $('#modal-case-body').innerHTML = `
          <p><a class="btn btn-secondary btn-sm" href="${objUrl}" download="${esc(nombre)}" target="_blank" rel="noopener">Descargar / abrir ${esc(nombre)}</a></p>
          <pre style="background:var(--bg-elev);border:1px solid var(--border);border-radius:8px;padding:14px;overflow:auto;max-height:60vh;font-size:12px;white-space:pre-wrap">${esc(texto.slice(0, 60000))}</pre>`;
        $('#case-modal').classList.remove('hidden');
      }
    } catch (err) { alert(err.message); }
  }

  function bindEvidenceButtons() {
    $$('.ev-open').forEach((b) => b.addEventListener('click', (e) => {
      e.stopPropagation();
      openEvidence(b.dataset.evidence);
    }));
  }

  function renderEvidence() {
    const q = $('#evidence-search').value.trim().toLowerCase();
    const cat = $('#evidence-category').value;
    const lista = state.evidence.filter((e) =>
      (!q || (e.nombre + ' ' + e.run_id).toLowerCase().includes(q)) && (!cat || e.categoria === cat));
    $('#evidence-count').textContent = `${lista.length} de ${state.evidence.length} archivos`;
    $('#evidence-grid').innerHTML = lista.length ? lista.map((e) => `
      <article class="ev-card">
        <div class="ev-preview" data-evidence="${esc(e.url)}">
          ${e.categoria === 'Captura de pantalla'
            ? `<img loading="lazy" data-src="${esc(e.url)}" alt="${esc(e.nombre)}">`
            : `<span class="ev-icon">${e.categoria.includes('HTML') ? '◫' : e.categoria.includes('JSON') ? '{}' : '≡'}</span>`}
        </div>
        <div class="ev-body">
          <div class="ev-name">${esc(e.nombre)}</div>
          <div class="ev-meta">${esc(e.categoria)} · ${fmtBytes(e.bytes)}</div>
          <div class="ev-meta">Ejecución: ${esc(e.run_id)}</div>
          <button class="link-btn ev-open" style="text-align:left" data-evidence="${esc(e.url)}">Abrir evidencia →</button>
        </div>
      </article>`).join('') : '<p class="muted">No hay evidencias que coincidan con el filtro.</p>';

    // Cargar miniaturas de capturas con autorización (fetch + blob).
    $$('.ev-preview img[data-src]').forEach(async (img) => {
      try { img.src = URL.createObjectURL(await fetchEvidenceBlob(img.dataset.src)); }
      catch (_) { img.remove(); }
    });
    $$('.ev-preview[data-evidence]').forEach((div) => div.addEventListener('click', () => openEvidence(div.dataset.evidence)));
    bindEvidenceButtons();
  }

  function renderReports() {
    const o = state.overview;
    if (o) renderStats($('#report-stats'), o.resumen);
    $('#history-count').textContent = `${state.runs.length} ejecuciones`;
    $('#history-body').innerHTML = state.runs.length ? state.runs.map((r) => {
      const pct = r.total ? Math.round(100 * r.passed / r.total) : 0;
      return `<tr>
        <td>${fmtTime(r.started_at)}</td>
        <td class="cell-id">${esc(r.id)}</td>
        <td class="cell-small">${Object.keys(r.suites || {}).map(esc).join(', ')}</td>
        <td>${r.total}</td><td style="color:var(--ok);font-weight:700">${r.passed}</td>
        <td style="color:var(--fail);font-weight:700">${r.failed}</td>
        <td>${pct}%</td>
        <td>${(r.duration_ms / 1000).toFixed(1)} s</td>
        <td>${badge(r.status)} <button class="link-btn" data-run-detail="${esc(r.id)}">Ver</button></td>
      </tr>`;
    }).join('') : '<tr><td colspan="9" class="muted">Sin ejecuciones registradas todavía.</td></tr>';

    $$('[data-run-detail]').forEach((b) => b.addEventListener('click', async () => {
      try {
        const run = await apiFetch(`/api/runs/${encodeURIComponent(b.dataset.runDetail)}`);
        state.lastRun = run;
        go('ejecucion');
        showRunResult(run);
      } catch (err) { alert(err.message); }
    }));
  }

  async function refreshAll() {
    const [overview, casesData, runsData, evidenceData] = await Promise.all([
      apiFetch('/api/overview'), apiFetch('/api/cases'),
      apiFetch('/api/runs'), apiFetch('/api/evidence'),
    ]);
    state.overview = overview;
    state.cases = casesData.casos || [];
    state.runs = runsData.runs || [];
    state.evidence = evidenceData.evidencias || [];
    $('#server-dot').className = 'dot on';
    $('#server-state').textContent = 'Servidor activo · ejecución real';
    renderPanel();
    renderWeeks();
    renderCases();
    renderCasePicker();
    renderEvidence();
    renderReports();
  }

  function bindEvents() {
    $$('.nav-link').forEach((b) => b.addEventListener('click', () => go(b.dataset.section)));
    $$('[data-goto]').forEach((b) => b.addEventListener('click', () => go(b.dataset.goto)));
    $$('[data-close]').forEach((b) => b.addEventListener('click', () => $(`#${b.dataset.close}`).classList.add('hidden')));
    $$('.modal-backdrop').forEach((m) => m.addEventListener('click', (e) => { if (e.target === m) m.classList.add('hidden'); }));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') $$('.modal-backdrop').forEach((m) => m.classList.add('hidden')); });
    $('#menu-toggle').addEventListener('click', () => $('#sidebar').classList.toggle('open'));
    $('#btn-refresh').addEventListener('click', () => refreshAll().catch((e) => alert(e.message)));
    $('#btn-quick-run').addEventListener('click', () => { go('ejecucion'); startRun('semana2', state.cases.map((c) => c.id)); });
    $('#btn-run').addEventListener('click', () => {
      const suite = $('input[name="suite"]:checked').value;
      const ids = suite === 'semana2' ? selectedCaseIds() : null;
      if (suite === 'semana2' && (!ids || !ids.length)) { alert('Seleccione al menos un caso de prueba'); return; }
      startRun(suite, ids);
    });
    $('#btn-rerun').addEventListener('click', () => $('#btn-run').click());
    $$('input[name="suite"]').forEach((r) => r.addEventListener('change', updateSuiteUI));
    $('#btn-select-all').addEventListener('click', () => $$('#case-checkboxes input').forEach((i) => i.checked = true));
    $('#btn-select-none').addEventListener('click', () => $$('#case-checkboxes input').forEach((i) => i.checked = false));
    ['#case-search', '#case-status-filter', '#case-priority-filter'].forEach((s) => $(s).addEventListener('input', renderCases));
    ['#result-suite-filter', '#result-status-filter'].forEach((s) => $(s).addEventListener('change', renderRunResultTable));
    ['#evidence-search', '#evidence-category'].forEach((s) => $(s).addEventListener('input', renderEvidence));
    $('#btn-auth').addEventListener('click', () => {
      state.token = $('#auth-token').value.trim();
      sessionStorage.setItem(TOKEN_KEY, state.token);
      $('#auth-error').classList.add('hidden');
      $('#auth-modal').classList.add('hidden');
      refreshAll().catch((e) => {
        sessionStorage.removeItem(TOKEN_KEY);
        state.token = '';
        $('#auth-error').classList.remove('hidden');
        $('#auth-modal').classList.remove('hidden');
      });
    });
    window.addEventListener('hashchange', () => go(location.hash.slice(1) || 'panel'));
  }

  async function init() {
    bindEvents();
    updateSuiteUI();
    try {
      const health = await fetch('/api/health').then((r) => r.json());
      if (!health.ok) throw new Error('Servidor no disponible');
      await refreshAll();
      go(location.hash.slice(1) || 'panel');
    } catch (err) {
      $('#server-dot').className = 'dot off';
      $('#server-state').textContent = 'Servidor no disponible';
      alert('No se pudo conectar con el servidor de testing: ' + err.message);
    }
  }

  init();
})();
