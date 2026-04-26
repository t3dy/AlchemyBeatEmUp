// Alchemical Image DB viewer — vanilla JS, no frameworks.
// Reads /site/beatemup_alchemy/data.json and renders side-by-side cards.

const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => Array.from(document.querySelectorAll(sel));

let DATA = null;
let WORKS_BY_SLUG = {};
let FILTERED = [];
let currentSize = 'thumb';

async function init() {
  const r = await fetch('data.json', { cache: 'no-cache' });
  DATA = await r.json();
  WORKS_BY_SLUG = Object.fromEntries(DATA.works.map(w => [w.slug, w]));

  renderStats();
  populateFilters();
  applyFilters();
  bindControls();
}

function renderStats() {
  const s = DATA.stats;
  $('#stats').innerHTML = `
    <span><strong>${s.total_images}</strong> images</span>
    <span><strong>${DATA.works.length}</strong> source works</span>
    <span><strong>${s.pixelated}</strong> pixelated</span>
    <span><strong>${DATA.palette.length}</strong>-color palette</span>
    <span>Generated: <strong>${DATA.generated_at}</strong></span>
  `;
}

function populateFilters() {
  const sel = $('#work-filter');
  // sort works by image count desc
  const sorted = [...DATA.works].sort((a, b) => b.image_count - a.image_count);
  for (const w of sorted) {
    const opt = document.createElement('option');
    opt.value = w.slug;
    opt.textContent = `${w.full_title || w.slug} (${w.image_count})`;
    sel.appendChild(opt);
  }
}

function bindControls() {
  $('#work-filter').addEventListener('change', applyFilters);
  $('#search').addEventListener('input', debounce(applyFilters, 200));
  $('#size-toggle').addEventListener('change', (e) => {
    currentSize = e.target.value;
    document.querySelector('main#grid').classList.toggle('size-bg', currentSize === 'bg');
    renderGrid();
  });
  $('#reset').addEventListener('click', () => {
    $('#work-filter').value = '';
    $('#search').value = '';
    applyFilters();
  });
  $('#modal-close').addEventListener('click', closeModal);
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeModal(); });
  $('#modal').addEventListener('click', (e) => { if (e.target.id === 'modal') closeModal(); });
  $('#modal-mode-side')?.addEventListener('click', () => setMode('side'));
  $('#modal-mode-compare')?.addEventListener('click', () => setMode('compare'));
  bindCompareSlider();
}

function applyFilters() {
  const work = $('#work-filter').value;
  const q = $('#search').value.trim().toLowerCase();
  FILTERED = DATA.images.filter(img => {
    if (work && img.work_slug !== work) return false;
    if (q) {
      const hay = [
        img.caption, img.license, img.folio,
        img.work_slug, img.scene_summary,
      ].filter(Boolean).join(' ').toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });
  renderGrid();
}

function renderGrid() {
  const grid = $('#grid');
  grid.innerHTML = '';
  // group by work_slug, preserving order from filter
  const groups = new Map();
  for (const img of FILTERED) {
    if (!groups.has(img.work_slug)) groups.set(img.work_slug, []);
    groups.get(img.work_slug).push(img);
  }
  for (const [slug, imgs] of groups.entries()) {
    const w = WORKS_BY_SLUG[slug] || { full_title: slug };
    const section = document.createElement('section');
    section.className = 'work-section';
    section.innerHTML = `
      <h2>${escapeHtml(w.full_title || slug)}</h2>
      <div class="work-meta">${escapeHtml(w.author || '')} ${w.date_text ? '· ' + escapeHtml(w.date_text) : ''} · ${imgs.length} images</div>
    `;
    grid.appendChild(section);
    for (const img of imgs) grid.appendChild(makeCard(img));
  }
  if (FILTERED.length === 0) {
    grid.innerHTML = '<p style="grid-column: 1/-1; text-align:center; padding:3rem; color:var(--text-muted);">No images match.</p>';
  }
}

function makeCard(img) {
  const card = document.createElement('article');
  card.className = 'card';
  const rawSrc = img.raw_url || '';
  const pixSrc = (currentSize === 'bg' ? img.pixel_url : img.thumb_url) || img.pixel_url || '';
  card.innerHTML = `
    <div class="pair">
      <div class="raw"><img loading="lazy" src="${rawSrc}" alt="original ${img.image_id}" /></div>
      <div class="pix"><img loading="lazy" src="${pixSrc || ''}" alt="pixelated ${img.image_id}" /></div>
    </div>
    <div class="meta">
      <span class="caption">${escapeHtml(img.caption || img.folio || '(untitled)')}</span>
      <span>
        <span class="badge">${escapeHtml(img.license || '?')}</span>
        ${img.pixel_url ? `<span class="badge">pixelated</span>` : `<span class="badge" style="color:var(--accent)">unpixelated</span>`}
      </span>
    </div>
  `;
  card.addEventListener('click', () => openModal(img));
  return card;
}

function openModal(img) {
  const modal = $('#modal');
  const blank = 'data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==';
  $('#modal-raw').src = img.raw_url || blank;
  $('#modal-pixel').src = img.pixel_url || blank;
  $('#compare-raw').src = img.raw_url || blank;
  $('#compare-pixel').src = img.raw_url || blank; // shown clipped; we want raw underneath
  // Actually swap: raw on bottom, pixel on top revealed by clip
  $('#compare-raw').src = img.raw_url || blank;
  $('#compare-pixel').src = img.pixel_url || blank;
  setComparePosition(50);
  const w = WORKS_BY_SLUG[img.work_slug] || {};
  $('#modal-meta').innerHTML = `
    <dl>
      <dt>image_id</dt><dd>${img.image_id}</dd>
      <dt>work</dt><dd>${escapeHtml(w.full_title || img.work_slug)}</dd>
      <dt>author</dt><dd>${escapeHtml(w.author || '—')}</dd>
      <dt>date</dt><dd>${escapeHtml(w.date_text || '—')}</dd>
      <dt>caption</dt><dd>${escapeHtml(img.caption || '—')}</dd>
      <dt>folio</dt><dd>${escapeHtml(img.folio || '—')}</dd>
      <dt>license</dt><dd>${escapeHtml(img.license || '—')}</dd>
      <dt>source_method</dt><dd>${escapeHtml(img.source_method || '—')}</dd>
      <dt>review_status</dt><dd>${escapeHtml(img.review_status || '—')}</dd>
      <dt>source_url</dt><dd>${img.source_url ? `<a href="${img.source_url}" target="_blank" rel="noopener">${escapeHtml(img.source_url)}</a>` : '—'}</dd>
      <dt>raw_path</dt><dd><code>${escapeHtml(img.raw_url || '—')}</code></dd>
      <dt>pixel_path</dt><dd><code>${escapeHtml(img.pixel_url || '—')}</code></dd>
    </dl>
  `;
  modal.classList.remove('hidden');
}

function closeModal() {
  $('#modal').classList.add('hidden');
  const blank = 'data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==';
  $('#modal-raw').src = blank;
  $('#modal-pixel').src = blank;
  $('#compare-raw').src = blank;
  $('#compare-pixel').src = blank;
  setMode('side');
}

let comparePct = 50;
function setComparePosition(pct) {
  comparePct = Math.max(0, Math.min(100, pct));
  const overlay = document.getElementById('compare-pixel');
  const handle = document.getElementById('compare-handle');
  if (overlay) overlay.style.clipPath = `inset(0 ${100 - comparePct}% 0 0)`;
  if (handle) handle.style.left = comparePct + '%';
}

function setMode(mode) {
  const inner = document.querySelector('.modal-inner');
  const stage = document.getElementById('compare-stage');
  const sideBtn = document.getElementById('modal-mode-side');
  const cmpBtn = document.getElementById('modal-mode-compare');
  if (mode === 'compare') {
    inner.classList.add('compare-mode');
    stage.style.display = 'block';
    cmpBtn?.classList.add('active');
    sideBtn?.classList.remove('active');
  } else {
    inner.classList.remove('compare-mode');
    stage.style.display = 'none';
    sideBtn?.classList.add('active');
    cmpBtn?.classList.remove('active');
  }
}

function bindCompareSlider() {
  const wrap = document.querySelector('.compare-wrap');
  const handle = document.getElementById('compare-handle');
  if (!wrap || !handle) return;
  let dragging = false;
  const onMove = (clientX) => {
    const rect = wrap.getBoundingClientRect();
    const pct = ((clientX - rect.left) / rect.width) * 100;
    setComparePosition(pct);
  };
  handle.addEventListener('mousedown', (e) => { dragging = true; e.preventDefault(); });
  document.addEventListener('mousemove', (e) => { if (dragging) onMove(e.clientX); });
  document.addEventListener('mouseup', () => { dragging = false; });
  handle.addEventListener('touchstart', (e) => { dragging = true; }, { passive: true });
  document.addEventListener('touchmove', (e) => {
    if (dragging && e.touches[0]) onMove(e.touches[0].clientX);
  }, { passive: true });
  document.addEventListener('touchend', () => { dragging = false; });
  wrap.addEventListener('click', (e) => {
    if (e.target === handle || handle.contains(e.target)) return;
    onMove(e.clientX);
  });
  handle.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft')  { setComparePosition(comparePct - 2); e.preventDefault(); }
    if (e.key === 'ArrowRight') { setComparePosition(comparePct + 2); e.preventDefault(); }
    if (e.key === 'Home')       { setComparePosition(0);   e.preventDefault(); }
    if (e.key === 'End')        { setComparePosition(100); e.preventDefault(); }
  });
}

function escapeHtml(s) {
  if (s == null) return '';
  return String(s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

function debounce(fn, ms) {
  let t;
  return (...args) => { clearTimeout(t); t = setTimeout(() => fn(...args), ms); };
}

init();
