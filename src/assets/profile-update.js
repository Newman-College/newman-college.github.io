// The page a teacher opens from their personal link to check and complete their profile.
// It talks only to two database functions, which accept nothing without the right link:
// profile_request_open (read your own profile and draft), profile_request_save (save or submit) and
// profile_request_cv_save (send a CV as a PDF, kept with the request until approval).
// Nothing a teacher saves reaches the website until the college office approves it.

import { SECTIONS, formFromProfile, upgradeForm, profileFromForm, problems, smartCase } from './profile-form-core.js';
import { loadPhoto, photoFromDataUrl, frameEditor, photoHints, HINT_TEXT, renderCard } from './photo-frame.js';
import { renderPerson } from './profile-preview.js';   // the admin's live preview (tools/sync_profile_preview.py)

const app = document.getElementById('pu-app');
const API = app.dataset.api;
const KEY = app.dataset.key;
const BUCKET = app.dataset.bucket;
const MAX_BYTES = 2800000;
const CV_MAX = 3 * 1024 * 1024;   // as in 020_profile_cv.sql

// ---------------------------------------------------------------- small helpers (text only, never HTML)
function el(tag, attrs = {}, ...kids) {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs ?? {})) {
    if (v == null || v === false) continue;
    if (k === 'class') n.className = v;
    else if (k.startsWith('on') && typeof v === 'function') n.addEventListener(k.slice(2), v);
    else if (k === 'value') n.value = v;
    else n.setAttribute(k, v === true ? '' : String(v));
  }
  for (const c of kids.flat(Infinity)) if (c != null && c !== false) n.append(c instanceof Node ? c : document.createTextNode(String(c)));
  return n;
}
const uid = (() => { let i = 0; return (p) => `${p}-${++i}`; })();

const MESSAGES = {
  invalid: 'This link does not work. It may have been replaced by a newer link. Please ask the college office for your link.',
  stopped: 'This link has been stopped by the college office. Please ask them for a new link if you still need to update your profile.',
  expired: 'This link has expired. Please ask the college office for a new link.',
  done: 'Your profile has been reviewed and published on the college website. Thank you.',
  bad_draft: 'Something went wrong while saving. Please try again.',
  too_large: 'Your answers are too large to save, most likely because of the photograph. Choose a smaller photograph and try again.',
  slow_down: 'You have saved many times in a few minutes. Please wait a little and try again.',
  network: 'The college server could not be reached. Check your internet connection and try again.',
  cv_too_large: 'The CV is larger than 3 MB. Save it again as a smaller PDF (for example with “Save as PDF” in Word, rather than a scan) and choose it again.',
  not_pdf: 'That file is not a PDF. Save your CV as a PDF and choose it again.',
};

async function rpc(name, body) {
  let res;
  try {
    res = await fetch(`${API}/rest/v1/rpc/${name}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', apikey: KEY },
      body: JSON.stringify(body),
      cache: 'no-store',
      referrerPolicy: 'no-referrer',
    });
  } catch {
    throw new Error(MESSAGES.network);
  }
  const out = await res.json().catch(() => null);
  if (!res.ok || !out) throw new Error(res.status === 413 ? MESSAGES.too_large : MESSAGES.network);
  if (out.error) throw new Error(MESSAGES[out.error] ?? MESSAGES.network);
  return out;
}

function message(title, text, kind = 'info') {
  app.replaceChildren(el('section', { class: `pu-card pu-msg ${kind}` }, el('h1', {}, title), el('p', {}, text)));
}

function currentPhotoUrl(data) {
  if (data.photo_path && /^[A-Za-z0-9/_.-]+$/.test(data.photo_path)) return `${API}/storage/v1/object/public/${BUCKET}/${data.photo_path}`;
  const ref = String(data.photo_ref ?? '');
  if (ref.startsWith('{R}assets/')) return (document.body.dataset.root ?? '') + ref.slice(3);   // the site's top: the page is in a folder of its own
  if (ref.startsWith('https://')) return ref;
  return '';
}

// ---------------------------------------------------------------- the form
const OTHER = '__other';

// One answer box. row is the row (or object) the answer belongs to: a degree list depends on the level in it.
function fieldControl(fd0, value, onInput, row = {}) {
  // a label, example or need that depends on the row: "Research centre" for a PhD
  const fd = { ...fd0, label: fd0.labelFor?.(row) ?? fd0.label, example: fd0.exampleFor?.(row) ?? fd0.example, help: fd0.helpFor?.(row) ?? fd0.help,
    required: fd0.requiredFor ? fd0.requiredFor(row) : fd0.required };
  const id = uid('f');
  let input;
  let extra = null;
  if (fd.kind === 'select') {
    input = el('select', { id }, fd.options.map(([v, label]) => el('option', { value: v, selected: v === value ? true : null }, label)));
    if (!fd.options.some(([v]) => v === value)) input.value = fd.options[0][0];
    input.addEventListener('change', () => onInput(input.value));
    if (input.value !== (value ?? '')) queueMicrotask(() => onInput(input.value));
  } else if (fd.kind === 'choice') {
    // A list to choose from, with "Other (type it)" for anything not in the list
    const options = fd.optionsBy ? fd.optionsBy[row[fd.dependsOn]] ?? [] : fd.options;
    const v = String(value ?? '');
    const typed = el('input', { type: 'text', maxlength: 120, autocomplete: 'off', 'aria-label': `${fd.label} (type it)`,
      placeholder: options.length ? 'Type it' : (row[fd.dependsOn] ? 'Type it' : 'Choose the level first') });
    typed.value = options.includes(v) ? '' : v;
    typed.addEventListener('input', () => onInput(typed.value));
    typed.addEventListener('change', () => { const t = fd.canon ? fd.canon(typed.value, row) : smartCase(typed.value); if (t !== typed.value) { typed.value = t; onInput(t); } });
    if (!options.length) {
      input = typed;
      input.id = id;
      if (fd.dependsOn && !row[fd.dependsOn]) input.disabled = true;
    } else {
      input = el('select', { id },
        el('option', { value: '' }, fd.blank ?? `Choose the ${fd.label.toLowerCase()}`),
        options.map((o) => el('option', { value: o }, o)),
        el('option', { value: OTHER }, 'Other (type it)'));
      input.value = !v ? '' : options.includes(v) ? v : OTHER;
      typed.hidden = input.value !== OTHER;
      input.addEventListener('change', () => {
        typed.hidden = input.value !== OTHER;
        if (input.value === OTHER) { onInput(typed.value); typed.focus(); } else onInput(input.value);
      });
      extra = typed;
    }
  } else if (fd.kind === 'check') {
    input = el('input', { id, type: 'checkbox', checked: value === 'yes' ? true : null });
    input.addEventListener('change', () => onInput(input.checked ? 'yes' : ''));
    const err = el('span', { class: 'pu-err', id: `${id}-err` });
    input.setAttribute('aria-describedby', `${id}-err`);
    return el('div', { class: 'pu-field pu-check wide', 'data-field': fd.key }, el('label', { for: id }, input, ` ${fd.label}`), err);
  } else if (fd.kind === 'yesno') {
    const name = uid('yn');
    const radios = [['yes', 'Yes'], ['no', 'No']].map(([v, label]) => {
      const r = el('input', { type: 'radio', name, value: v, checked: value === v ? true : null });
      r.addEventListener('change', () => { if (r.checked) onInput(v); });
      return el('label', {}, r, ` ${label}`);
    });
    const err = el('span', { class: 'pu-err', id: `${name}-err` });
    return el('fieldset', { class: 'pu-field pu-yesno', 'data-field': fd.key, 'aria-describedby': `${name}-err` },
      el('legend', {}, fd.label), el('div', { class: 'pu-yesno-in' }, radios), err);
  } else if (fd.kind === 'textarea') {
    input = el('textarea', { id, rows: 3 });
    input.value = value ?? '';
    input.addEventListener('input', () => onInput(input.value));
  } else {
    const numeric = fd.kind === 'year' || fd.kind === 'number';
    input = el('input', { id, type: 'text', inputmode: numeric ? 'numeric' : null, maxlength: fd.max ?? (numeric ? 4 : 1500),
      placeholder: fd.example ?? (fd.kind === 'year' ? 'YYYY' : null), autocomplete: 'off' });
    input.value = value ?? '';
    input.addEventListener('input', () => onInput(input.value));
    if (fd.tidy) {
      // Capital letters put right when the teacher leaves the box: "applied physics" -> "Applied Physics"
      input.addEventListener('change', () => { const t = smartCase(input.value); if (t !== input.value) { input.value = t; onInput(t); } });
    }
  }
  const err = el('span', { class: 'pu-err', 'aria-live': 'polite' });
  input.setAttribute('aria-describedby', `${id}-err`);
  err.id = `${id}-err`;
  const wrap = el('div', { class: `pu-field${fd.wide ? ' wide' : ''}${fd.kind === 'year' || fd.kind === 'number' ? ' short' : ''}`, 'data-field': fd.key },
    el('label', { for: id }, fd.label, fd.required ? el('span', { class: 'pu-star', 'aria-hidden': 'true' }, ' *') : null), input, extra,
    fd.help ? el('span', { class: 'pu-help' }, fd.help) : null, err);
  return wrap;
}

// When the level of a qualification changes, the degree list changes with it.
function levelChanged(s, row, before) {
  const degree = s.fields.find((fd) => fd.kind === 'choice' && fd.dependsOn === 'level');
  if (!degree) return;
  const now = degree.optionsBy[row.level] ?? [];
  const old = degree.optionsBy[before] ?? [];
  if (now.length === 1) row.degree = now[0];
  else if (row.degree && old.includes(row.degree) && !now.includes(row.degree)) row.degree = '';
  row.phd_status = row.level === 'phd' ? (row.phd_status || 'awarded') : '';
}

function rowsSection(s, form, touch) {
  const list = el('div', { class: 'pu-rows' });
  const rows = form[s.key];
  function drawRow(i) {
    const row = rows[i];
    const fields = s.fields.filter((fd) => !fd.show || fd.show(row));
    const grid = el('div', { class: 'pu-grid' }, fields.map((fd) => fieldControl(fd, row[fd.key], (v) => {
      if (fd.redraw && (typeof fd.redraw !== 'function' || fd.redraw(row[fd.key] ?? '', v))) {   // a function: redraw only when it says so
        if (v === (row[fd.key] ?? '')) return;
        const before = row[fd.key];
        row[fd.key] = v;
        if (fd.key === 'level') levelChanged(s, row, before);
        const fresh = drawRow(i);
        list.querySelector(`:scope > [data-row="${i}"]`)?.replaceWith(fresh);
        fresh.querySelector(`[data-field="${fd.key}"] input, [data-field="${fd.key}"] select`)?.focus();
      } else row[fd.key] = v;
      touch();
    }, row)));
    return el('fieldset', { class: 'pu-row', 'data-row': i },
      el('legend', {}, `${s.rowLabel ?? s.title.split(' ')[0]} ${i + 1}`),
      grid,
      el('div', { class: 'pu-row-actions' },
        i > 0 ? el('button', { type: 'button', class: 'pu-link', onclick: () => { [rows[i - 1], rows[i]] = [rows[i], rows[i - 1]]; draw(); touch(); } }, 'Move up') : null,
        el('button', { type: 'button', class: 'pu-link danger', onclick: () => { rows.splice(i, 1); draw(); touch(); } }, 'Remove')));
  }
  function draw() {
    list.replaceChildren(...rows.map((row, i) => drawRow(i)));
    if (!rows.length) list.append(el('p', { class: 'pu-empty' }, 'Nothing here yet.'));
  }
  draw();
  const add = el('button', { type: 'button', class: 'btn ghost sm', onclick: () => {
    rows.push(Object.fromEntries(s.fields.map((fd) => [fd.key, fd.kind === 'select' ? fd.options[0][0] : ''])));
    draw(); touch();
    list.lastElementChild?.querySelector('input,select,textarea')?.focus();
  } }, `+ ${s.add}`);
  const body = [list, add];
  return { body, redraw: draw };
}

function linesSection(s, form, touch) {
  const list = el('div', { class: 'pu-lines' });
  const lines = form[s.key];
  function draw() {
    list.replaceChildren(...lines.map((v, i) => {
      const input = el('input', { type: 'text', maxlength: 500, 'aria-label': `${s.title} ${i + 1}`, placeholder: s.example ?? null });
      input.value = v;
      input.addEventListener('input', () => { lines[i] = input.value; touch(); });
      return el('div', { class: 'pu-line' }, input,
        el('button', { type: 'button', class: 'pu-link danger', onclick: () => { lines.splice(i, 1); draw(); touch(); } }, 'Remove'));
    }));
    if (!lines.length) list.append(el('p', { class: 'pu-empty' }, 'Nothing here yet.'));
  }
  draw();
  const add = el('button', { type: 'button', class: 'btn ghost sm', onclick: () => { lines.push(''); draw(); touch(); list.lastElementChild?.querySelector('input')?.focus(); } }, `+ ${s.add}`);
  return { body: [list, add], redraw: draw };
}

// NET, JRF and SET: a plain yes or no
function testsSection(s, form, touch) {
  if (!form.tests || typeof form.tests !== 'object') form.tests = {};
  return { body: [el('div', { class: 'pu-grid three' }, s.tests.map(([k, label]) => fieldControl({ key: k, label, kind: 'yesno' }, form.tests[k], (v) => { form.tests[k] = v; touch(); })))] };
}

// Research supervision: guide, university, centre and year; the scholars; other lines
function guidanceSection(s, form, touch) {
  const g = form.guidance;
  if (!Array.isArray(g.scholars)) g.scholars = [];
  if (!Array.isArray(g.other)) g.other = [];
  const top = el('div', { class: 'pu-grid' });
  const scholars = el('div', { class: 'pu-subsec' });
  function draw() {
    top.replaceChildren(...s.fields.filter((fd) => !fd.show || fd.show(g)).map((fd) => fieldControl({ ...fd, required: fd.requiredFor?.(g) }, g[fd.key], (v) => {
      const before = g[fd.key];
      g[fd.key] = v;
      if (fd.redraw && v !== before) { draw(); top.querySelector(`[data-field="${fd.key}"] select`)?.focus(); }
      touch();
    }, g)));
    if (g.guide === 'yes') {
      const built = rowsSection(s.scholars, g, touch);
      scholars.replaceChildren(el('p', { class: 'pu-tests-title' }, s.scholars.title),
        el('p', { class: 'pu-help' }, 'One row for each PhD scholar under you. The year: when a current scholar started; for the others, when the thesis was submitted or the PhD awarded. The website counts them: current scholars, theses submitted, PhDs awarded.'), ...built.body);
      scholars.hidden = false;
    } else scholars.hidden = true;
  }
  draw();
  const other = linesSection(s.other, g, touch);
  return { body: [top, scholars, el('div', { class: 'pu-subsec' }, el('p', { class: 'pu-tests-title' }, s.other.title),
    el('p', { class: 'pu-help' }, 'Anything else, one point per line: MPhil or PG dissertations supervised, research committees.'), ...other.body)], redraw: draw };
}

function formSection(s, form, touch) {
  const obj = form[s.key];
  return { body: [el('div', { class: 'pu-grid' }, s.fields.map((fd) => fieldControl({ ...fd, wide: fd.kind === 'textarea' || fd.wide }, obj[fd.key], (v) => { obj[fd.key] = v; touch(); })))] };
}

// ---------------------------------------------------------------- photograph
function photoCard(data, state, touch) {
  const current = currentPhotoUrl(data);
  const tools = el('div', { class: 'pu-photo-tools' });
  const hintsBox = el('div', { class: 'pu-hints', 'aria-live': 'polite' });
  const status = el('p', { class: 'pu-help' });
  const take = el('input', { type: 'file', accept: 'image/*', capture: 'user', class: 'pu-file', id: uid('cam') });
  const pick = el('input', { type: 'file', accept: 'image/*', class: 'pu-file', id: uid('pick') });
  let editor = null;

  function showHints() {
    hintsBox.replaceChildren();
    if (!state.photo) return;
    const hints = photoHints(state.photo, state.crop);
    state.hints = hints;
    if (!hints.length) { hintsBox.append(el('p', { class: 'pu-ok' }, 'The photograph looks good.')); return; }
    hintsBox.append(el('p', { class: 'pu-hint-title' }, 'Suggestions (you can still send it):'), el('ul', {}, hints.map((h) => el('li', {}, HINT_TEXT[h]))));
  }
  function showEditor() {
    editor?.destroy();
    editor = null;
    tools.replaceChildren();
    if (!state.photo) {
      status.textContent = current ? 'Take a photograph, or choose one from the gallery.' : 'No photograph yet.';
      return;
    }
    status.textContent = 'Your new photograph. It replaces the present one once the college office approves it.';
    editor = frameEditor(tools, state.photo, state.crop, { onChange: (c) => { state.crop = c; touch(); clearTimeout(showEditor.t); showEditor.t = setTimeout(showHints, 250); } });
    state.crop = editor.getCrop();
    tools.append(el('button', { type: 'button', class: 'pu-link danger', onclick: () => { state.photo = null; state.crop = null; state.hints = []; touch(); showEditor(); hintsBox.replaceChildren(); } }, 'Remove the new photograph'));
    showHints();
  }
  async function chosen(input) {
    const file = input.files?.[0];
    input.value = '';
    if (!file) return;
    status.textContent = 'Opening the photograph…';
    try {
      state.photo = await loadPhoto(file);
      state.crop = null;
      state.choice = 'new';
      touch();
      showEditor();
    } catch (err) {
      status.textContent = err.message;
    }
  }
  take.addEventListener('change', () => chosen(take));
  pick.addEventListener('change', () => chosen(pick));
  queueMicrotask(showEditor);
  // With a present photograph the teacher says which: it is fine, or a new one follows
  const upload = el('div', { class: 'pu-photo-new' },
    el('div', { class: 'pu-photo-buttons' },
      el('label', { class: 'btn ghost sm', for: take.id }, 'Take a photograph'), take,
      el('label', { class: 'btn ghost sm', for: pick.id }, 'Choose from the gallery'), pick),
    status, tools, hintsBox);
  let choiceBox = null;
  if (current) {
    if (!state.choice && state.photo) state.choice = 'new';
    upload.hidden = state.choice !== 'new';
    const radios = [['keep', 'My present photograph is fine'], ['new', 'I will send a new photograph']].map(([value, label]) => {
      const r = el('input', { type: 'radio', name: 'pu-photo-choice', value, checked: state.choice === value || null });
      r.addEventListener('change', () => {
        if (value === 'keep' && state.photo) {
          if (!window.confirm('Remove the new photograph you added and keep the present one?')) { radios.find((x) => x.firstChild.value === 'new').firstChild.checked = true; return; }
          state.photo = null; state.crop = null; state.hints = []; showEditor(); hintsBox.replaceChildren();
        }
        state.choice = value;
        upload.hidden = value !== 'new';
        choiceBox.classList.remove('bad');
        choiceBox.querySelector('.pu-err').textContent = '';
        touch();
      });
      return el('label', {}, r, label);
    });
    choiceBox = el('fieldset', { class: 'pu-field pu-yesno pu-photo-choice', 'data-field': 'photo_choice' },
      el('legend', {}, 'Your photograph on the website'), el('div', { class: 'pu-yesno-in' }, radios), el('p', { class: 'pu-err', role: 'alert' }));
  }
  // The present photograph shows the rule every photograph follows: the top of the hair on the line, the head in the oval.
  const guide = current
    ? el('figure', { class: 'pu-guide' },
      el('div', { class: 'pu-guide-frame' },
        el('img', { src: current, alt: 'Your present photograph on the website', width: 160, height: 200, loading: 'lazy' }),
        el('div', { class: 'pf-hair', 'aria-hidden': 'true' }, el('span', {}, 'Top of the hair')),
        el('div', { class: 'pf-oval', 'aria-hidden': 'true' })),
      el('figcaption', {}, 'Your present photograph, with the line for the top of the hair and the oval for the head.'))
    : el('div', { class: 'pu-photo-none' }, 'No photograph yet');
  return el('div', {},
    el('div', { class: 'pu-photo-current' },
      guide,
      el('div', {},
        el('p', { class: 'pu-tip-title' }, 'Every photograph on the website'),
        el('ul', { class: 'pu-tips' },
          el('li', {}, 'Portrait, 4 wide by 5 high, at least 800 × 1000 pixels. A phone photograph is large enough.'),
          el('li', {}, 'The top of the hair at the same height in every photograph; the head fills the oval.'),
          el('li', {}, 'A plain light-grey background.')),
        el('p', { class: 'pu-tip-title' }, 'Taking it'),
        el('ul', { class: 'pu-tips' },
          el('li', {}, 'Stand in front of a plain, light-coloured wall.'),
          el('li', {}, 'Face a window or stand in daylight; no flash.'),
          el('li', {}, 'Ask someone to take it at eye level, from the chest up.'),
          el('li', {}, 'Formal dress, as you would come to college.')),
        el('p', { class: 'pu-help' }, 'You can place the photograph on the line yourself after choosing it. The college office makes the background light grey if needed.'))),
    choiceBox, upload);
}

// ---------------------------------------------------------------- CV
// The CV is sent as soon as it is chosen (it is too large to go with every save); it reaches the website only when
// the college office approves the profile. The present CV can also be asked to be removed.
function cvUrl(v) {
  const t = String(v ?? '').trim();
  if (/^people\/\d{4}\/[a-z0-9][a-z0-9-]*\.pdf$/.test(t)) return `${API}/storage/v1/object/public/${BUCKET}/${t}`;
  return /^https:\/\/[^\s"'<>]+$/.test(t) ? t : '';
}
const isOldSiteCv = (v) => /^https?:\/\/(www\.)?newmancollege\.ac\.in\/(wp-content\/)?uploads\//i.test(String(v ?? '').trim());
const sizeText = (n) => (n >= 1048576 ? `${(n / 1048576).toFixed(1)} MB` : `${Math.max(1, Math.round(n / 1024))} KB`);
function readBase64(file) {
  return new Promise((resolve, reject) => {
    const r = new FileReader();
    r.onload = () => resolve(String(r.result).replace(/^data:[^,]*,/, ''));
    r.onerror = () => reject(new Error('The file could not be read. Choose it again.'));
    r.readAsDataURL(file);
  });
}

function cvCard(data, form, link, touch, when) {
  const present = String(data.profile?.links?.cv ?? '');
  const presentUrl = cvUrl(present);
  let sent = data.cv && typeof data.cv === 'object' ? data.cv : null;
  const box = el('div', {});
  const status = el('p', { class: 'pu-cv-status', 'aria-live': 'polite' });   // not .pu-status: that is the bar's
  const id = uid('cv');
  const input = el('input', { id, type: 'file', accept: 'application/pdf,.pdf', class: 'pu-file' });
  input.addEventListener('change', async () => {
    const file = input.files?.[0];
    input.value = '';
    if (!file) return;
    if (file.size > CV_MAX) { status.textContent = MESSAGES.cv_too_large; return; }
    if (file.size < 5 || (await file.slice(0, 5).text()) !== '%PDF-') { status.textContent = MESSAGES.not_pdf; return; }
    status.textContent = 'Sending your CV…';
    try {
      const out = await rpc('profile_request_cv_save', { p_link: link, p_data: await readBase64(file), p_name: file.name });
      sent = out.cv;
      draw();
      status.textContent = 'Your CV has been sent. It appears on the website once the college office approves your profile.';
    } catch (err) { status.textContent = err.message; }
  });
  async function removeSent() {
    if (!window.confirm('Remove the CV you sent?')) return;
    status.textContent = 'Removing…';
    try {
      await rpc('profile_request_cv_save', { p_link: link, p_data: null, p_name: null });
      sent = null;
      draw();
      status.textContent = 'The CV you sent has been removed.';
    } catch (err) { status.textContent = err.message; }
  }
  function draw() {
    const removeAsked = !!present && !String(form.links?.cv ?? '').trim();
    const ask = el('input', { type: 'checkbox', checked: removeAsked || null });
    ask.addEventListener('change', () => {
      if (!form.links || typeof form.links !== 'object') form.links = {};
      form.links.cv = ask.checked ? '' : present;
      touch();
    });
    box.replaceChildren(...[      // replaceChildren would print an empty part as "null"
      el('p', {}, present
        ? [el('b', {}, 'On the website now: '), presentUrl ? el('a', { href: presentUrl, target: '_blank', rel: 'noopener' }, 'your present CV') : 'a CV address that does not work']
        : 'There is no CV on the website yet.'),
      isOldSiteCv(present) && !sent ? el('p', { class: 'pu-help pu-warn' }, 'Your present CV is a file on the old college website, which will not be there after the website moves. Please send it here.') : null,
      sent
        ? el('div', { class: 'pu-cv-sent' }, el('p', { class: 'pu-ok' }, `You have sent: ${sent.name} (${sizeText(sent.size)}, ${when(sent.saved_at)}).`),
          el('button', { type: 'button', class: 'pu-link danger', onclick: removeSent }, 'Remove the CV I sent'))
        : null,
      el('div', { class: 'pu-cv-choose' },
        el('label', { class: 'btn ghost sm', for: id }, sent ? 'Choose a newer CV' : 'Choose your latest CV'), input,
        el('span', { class: 'pu-help' }, 'A PDF of at most 3 MB. It is sent as soon as you choose it.')),
      present && !sent ? el('div', { class: 'pu-field pu-check wide' }, el('label', {}, ask, ' Remove my present CV from the website')) : null,
      status].filter(Boolean));
  }
  draw();
  return box;
}

// ---------------------------------------------------------------- the page
async function start() {
  const link = decodeURIComponent(location.hash.replace(/^#/, '')).trim();
  if (!link) {
    message('Open your personal link', 'This page opens from the personal link the college office sent you. Please open that link again.');
    return;
  }
  let data;
  try {
    data = await rpc('profile_request_open', { p_link: link });
  } catch (err) {
    const done = err.message === MESSAGES.done;
    message(done ? 'All done' : 'This link cannot be opened', err.message, done ? 'ok' : 'warn');
    return;
  }
  // Keep the link out of the address bar history shown to others who use this phone
  history.replaceState(null, '', location.pathname);

  const draft = data.draft && typeof data.draft === 'object' ? data.draft : {};
  const form = draft.form && typeof draft.form === 'object'
    ? upgradeForm({ ...formFromProfile({}, {}), ...draft.form }, data.profile, data)
    : formFromProfile(data.profile, data);
  const photoState = { photo: null, crop: draft.photo?.crop ?? null, hints: [], choice: draft.photo?.original ? 'new' : draft.photo_ok ? 'keep' : '' };
  if (draft.photo?.original) {
    try { photoState.photo = await photoFromDataUrl(draft.photo.original); } catch { photoState.photo = null; }
  }

  let dirty = false;
  const statusLine = el('p', { class: 'pu-status', 'aria-live': 'polite' });
  // A live preview of the profile page as it will look on the website, the same as the college office sees in the
  // admin panel: beside the form on wide screens, and behind the "Preview" button on phones.
  const previewBody = el('div', { class: 'pu-preview-body' });
  let cardCache = { key: '', url: '' };
  function previewPhoto() {
    if (photoState.choice === 'new' && photoState.photo) {
      const key = JSON.stringify([photoState.photo.width, photoState.photo.height, photoState.crop]);
      if (cardCache.key !== key) cardCache = { key, url: renderCard(photoState.photo, photoState.crop, 240, 300).toDataURL('image/jpeg', 0.85) };
      return cardCache.url;
    }
    return currentPhotoUrl(data);
  }
  function drawPreview() {
    try {
      const row = { kind: 'faculty', status: 'current', name: data.name, designation: data.designation, qualification: data.qualification };
      previewBody.replaceChildren(renderPerson(row, profileFromForm(form), { deptName: data.department ?? '', photo: previewPhoto() }));
    } catch (err) {
      previewBody.replaceChildren(el('p', { class: 'pu-help' }, 'The preview could not be drawn just now; your entries are not affected.'));
    }
  }
  let previewTimer = 0;
  const schedulePreview = () => { clearTimeout(previewTimer); previewTimer = setTimeout(drawPreview, 250); };
  const touch = () => { dirty = true; statusLine.textContent = 'You have changes that are not saved yet.'; schedulePreview(); };
  window.addEventListener('beforeunload', (ev) => { if (dirty) { ev.preventDefault(); ev.returnValue = ''; } });
  const when = (t) => new Date(t).toLocaleString('en-IN', { day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit' });
  if (data.status === 'submitted') statusLine.textContent = `Sent for review on ${when(data.submitted_at)}. You can still make changes and send again.`;
  else if (data.saved_at) statusLine.textContent = `Last saved ${when(data.saved_at)}.`;

  // Basic details
  const basicsFields = [
    { key: 'qualification', label: 'Qualifications shown under your name', example: 'MSc, NET, PhD', help: 'Short, as on your name board.', max: 150 },
    { key: 'about', label: 'About you (optional)', kind: 'textarea', wide: true, help: 'Two or three sentences in the third person, for example "She teaches organic chemistry and works on…".' },
  ];
  const sections = [];
  const box = (key, title, help, body, open = false, required = false) => {
    const d = el('details', { class: 'pu-card pu-sec', 'data-section': key, open: open || null },
      el('summary', {}, el('span', { class: 'pu-sec-title' }, title), required ? el('span', { class: 'pu-req' }, 'Required') : null, el('span', { class: 'pu-count' })),
      help ? el('p', { class: 'pu-help' }, help) : null, body);
    sections.push(d);
    return d;
  };
  box('basics', 'Name and qualifications', null, [
    el('p', { class: 'pu-fixed' }, el('b', {}, data.name), ` · ${data.designation || ''}${data.department ? `, ${data.department}` : ''}`),
    el('p', { class: 'pu-help' }, 'To change your name, designation or department, please tell the college office.'),
    el('div', { class: 'pu-grid' }, basicsFields.map((fd) => fieldControl(fd, form.basics[fd.key], (v) => { form.basics[fd.key] = v; touch(); }))),
  ], true);
  box('photo', 'Photograph', null, photoCard(data, photoState, touch));
  for (const s of SECTIONS) {
    if (!form[s.key]) form[s.key] = s.kind === 'rows' || s.kind === 'lines' ? [] : {};
    const built = s.kind === 'rows' ? rowsSection(s, form, touch) : s.kind === 'lines' ? linesSection(s, form, touch)
      : s.kind === 'tests' ? testsSection(s, form, touch) : s.kind === 'guidance' ? guidanceSection(s, form, touch) : formSection(s, form, touch);
    const extra = s.key === 'pubs'
      ? el('div', { class: 'pu-grid' }, fieldControl({ key: 'pubs_total', label: 'Total number of publications (optional)', kind: 'number', help: 'If you list only some of them here.' },
        form.basics.pubs_total, (v) => { form.basics.pubs_total = v; touch(); }))
      : null;
    box(s.key, s.title, s.help, [built.body, extra], false, !!s.required);
  }
  box('cv', 'CV', 'Your curriculum vitae, shown as “CV” on your profile page. Leave this as it is if you have no CV to add.', cvCard(data, form, link, touch, when));
  const counts = () => {
    for (const d of sections) {
      const k = d.dataset.section;
      const v = form[k];
      const n = Array.isArray(v) ? v.filter((x) => (typeof x === 'string' ? x.trim() : Object.values(x).some((y) => String(y ?? '').trim() && !/^(ug|pg|mphil|phd|postdoc|net|bed|diploma|other|invited|paper|resource|organised|attended|training|yes|awarded)$/.test(String(y))))).length : null;
      d.querySelector('.pu-count').textContent = n ? String(n) : '';
    }
  };
  counts();
  app.addEventListener('input', counts);

  const errorsBox = el('div', { class: 'pu-errors', role: 'alert' });
  function showProblems(list) {
    app.querySelectorAll('.pu-field.bad').forEach((n) => n.classList.remove('bad'));
    app.querySelectorAll('.pu-err').forEach((n) => { n.textContent = ''; });
    errorsBox.replaceChildren();
    if (!list.length) return;
    errorsBox.append(el('p', {}, list.length === 1 ? 'One thing needs a look before you send:' : `${list.length} things need a look before you send:`),
      el('ul', {}, list.slice(0, 8).map((p) => el('li', {}, `${p.section === 'photo' ? 'Photograph' : (SECTIONS.find((s) => s.key === p.section)?.title) ?? 'Details'}: ${p.message}`))));
    let first = null;
    for (const p of list) {
      const sec = app.querySelector(`[data-section="${p.section === 'pubs' && p.field === 'pubs_total' ? 'pubs' : p.section}"]`);
      if (!sec) continue;
      sec.open = true;
      const scope = p.row != null ? sec.querySelector(`[data-row="${p.row}"]`) : sec;
      const f = scope?.querySelector(`[data-field="${p.field}"]`);
      if (!f) continue;
      f.classList.add('bad');
      f.querySelector('.pu-err').textContent = p.message;
      first ??= f;
    }
    (first ?? errorsBox).scrollIntoView({ behavior: 'smooth', block: 'center' });
    first?.querySelector('input,select,textarea')?.focus({ preventScroll: true });
  }

  async function save(submit) {
    const list = submit ? problems(form) : [];
    if (submit && currentPhotoUrl(data) && !photoState.photo) {
      if (photoState.choice !== 'keep') list.unshift({ section: 'photo', field: 'photo_choice', message: photoState.choice === 'new'
        ? 'Add the new photograph, or choose “My present photograph is fine”.' : 'Choose “My present photograph is fine”, or send a new photograph.' });
    }
    showProblems(list);
    if (list.length) return;
    const payload = {
      v: 1,
      form,
      profile: profileFromForm(form),
      qualification: String(form.basics.qualification ?? '').trim(),
      photo_ok: !photoState.photo && photoState.choice === 'keep',
      photo: photoState.photo ? { original: photoState.photo.dataUrl, crop: photoState.crop, hints: photoState.hints ?? [], width: photoState.photo.width, height: photoState.photo.height } : null,
    };
    const size = new Blob([JSON.stringify(payload)]).size;
    if (size > MAX_BYTES) { statusLine.textContent = MESSAGES.too_large; return; }
    for (const b of buttons) b.disabled = true;
    statusLine.textContent = submit ? 'Sending…' : 'Saving…';
    try {
      const out = await rpc('profile_request_save', { p_link: link, p_draft: payload, p_submit: submit });
      dirty = false;
      if (submit) {
        app.replaceChildren(el('section', { class: 'pu-card pu-msg ok' },
          el('h1', {}, 'Thank you'),
          el('p', {}, 'Your profile has been sent to the college office. It appears on the website once they have checked it.'),
          el('p', {}, 'You can open your link again to make changes until then.'),
          photoState.photo ? el('img', { class: 'pu-thanks-photo', alt: 'Your new photograph as it will appear', src: renderCard(photoState.photo, photoState.crop, 240, 300).toDataURL('image/jpeg', 0.85), width: 120, height: 150 }) : null));
        window.scrollTo({ top: 0 });
      } else {
        statusLine.textContent = `Saved ${when(out.saved_at)}. You can close this page and come back to it with the same link.`;
      }
    } catch (err) {
      statusLine.textContent = err.message;
    } finally {
      for (const b of buttons) b.disabled = false;
    }
  }
  const preview = el('aside', { class: 'pu-preview', 'aria-label': 'Preview of your profile page' },
    el('div', { class: 'pu-preview-head' }, el('b', {}, 'How your page will look'),
      el('button', { type: 'button', class: 'pu-link pu-preview-close', onclick: () => togglePreview(false) }, 'Close')),
    el('p', { class: 'pu-help pu-preview-note' }, 'It changes as you type. Nothing reaches the website until the college office approves it.'),
    previewBody);
  function togglePreview(open) {
    preview.classList.toggle('open', open);
    document.body.classList.toggle('pu-preview-open', open);
    if (open) { drawPreview(); preview.scrollTop = 0; }
  }
  const buttons = [
    el('button', { type: 'button', class: 'btn ghost pu-preview-btn', onclick: () => togglePreview(true) }, 'Preview'),
    el('button', { type: 'button', class: 'btn ghost', onclick: () => save(false) }, 'Save for later'),
    el('button', { type: 'button', class: 'btn', onclick: () => save(true) }, 'Send for review'),
  ];

  app.addEventListener('input', schedulePreview);
  app.addEventListener('change', schedulePreview);
  app.addEventListener('click', (ev) => { if (ev.target.closest('button') && !ev.target.closest('.pu-bar,.pu-preview')) schedulePreview(); });
  drawPreview();
  app.replaceChildren(el('div', { class: 'pu-split' }, el('div', { class: 'pu-form' },
    el('section', { class: 'pu-card pu-intro' },
      el('h1', {}, 'Your profile on the college website'),
      el('p', {}, `Hello ${data.name}. Please check what the website shows about you now, correct anything out of date and add what is missing. Open each section below.`),
      el('p', {}, 'Education and Experience are required. Leave any other section empty if it does not apply to you.'),
      el('p', { class: 'pu-help' }, 'Write in full, as it should appear on the website. Please do not add personal phone numbers or personal e-mail addresses.'),
      data.note ? el('div', { class: 'pu-note' }, el('b', {}, 'A note from the college office: '), data.note) : null),
    ...sections,
    errorsBox), preview),
    el('div', { class: 'pu-bar' }, el('div', { class: 'pu-bar-in' }, statusLine, el('div', { class: 'pu-bar-buttons' }, buttons))));
}

start().catch((err) => message('Something went wrong', err?.message || MESSAGES.network, 'warn'));
