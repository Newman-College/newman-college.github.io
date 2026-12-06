// Photo framing for faculty photographs: the photograph is shown inside the 4:5 card frame with two guides
// (where the top of the hair goes, and an oval for the head). The person drags it into place and zooms with
// the slider, two fingers or the mouse wheel. The same rule as the photographs on the website:
// the hair starts 12% down from the top of the card.
// The admin panel keeps an identical copy (admin/app/photo-frame.js): change both together.

export const CARD_W = 800;
export const CARD_H = 1000;
export const HAIR_LINE = 0.12;
const MAX_SIDE = 1600;
const MAX_DATA_URL = 1100000;

// A photograph chosen on the phone or computer, turned the right way up and made smaller.
export async function loadPhoto(file) {
  if (!file) throw new Error('Choose a photograph first.');
  if (file.size > 40 * 1024 * 1024) throw new Error('That file is larger than 40 MB. Choose a photograph from the camera or gallery.');
  let source;
  try {
    source = await createImageBitmap(file, { imageOrientation: 'from-image' });
  } catch {
    source = await new Promise((resolve, reject) => {
      const url = URL.createObjectURL(file);
      const img = new Image();
      img.onload = () => { URL.revokeObjectURL(url); resolve(img); };
      img.onerror = () => { URL.revokeObjectURL(url); reject(new Error('This photograph cannot be read here. Choose a JPG or PNG photograph, or take a new one.')); };
      img.src = url;
    });
  }
  const w0 = source.width || source.naturalWidth;
  const h0 = source.height || source.naturalHeight;
  if (!w0 || !h0) throw new Error('This photograph cannot be read here. Choose another one.');
  const scale = Math.min(1, MAX_SIDE / Math.max(w0, h0));
  const canvas = document.createElement('canvas');
  canvas.width = Math.round(w0 * scale);
  canvas.height = Math.round(h0 * scale);
  const ctx = canvas.getContext('2d');
  ctx.fillStyle = '#fff';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.drawImage(source, 0, 0, canvas.width, canvas.height);
  if (source.close) source.close();
  let dataUrl = '';
  for (const q of [0.88, 0.8, 0.72, 0.62]) {
    dataUrl = canvas.toDataURL('image/jpeg', q);
    if (dataUrl.length <= MAX_DATA_URL) break;
  }
  return { canvas, width: canvas.width, height: canvas.height, dataUrl };
}

// A photograph saved earlier (a data: address), as something that can be drawn.
export function photoFromDataUrl(dataUrl) {
  return new Promise((resolve, reject) => {
    if (!/^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/.test(String(dataUrl ?? ''))) {
      reject(new Error('The saved photograph could not be read.'));
      return;
    }
    const img = new Image();
    img.onload = () => resolve({ canvas: img, width: img.naturalWidth, height: img.naturalHeight, dataUrl });
    img.onerror = () => reject(new Error('The saved photograph could not be read.'));
    img.src = dataUrl;
  });
}

const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));

// A crop that keeps the 4:5 shape and stays inside the photograph (fractions of its width and height).
export function fitCrop(crop, iw, ih) {
  const ratio = CARD_W / CARD_H;
  let w = clamp(Number(crop?.w) || 1, 0.02, 1);
  let h = (w * iw) / ratio / ih;
  if (h > 1) { h = 1; w = (h * ih * ratio) / iw; }
  const x = clamp(Number(crop?.x) || 0, 0, 1 - w);
  const y = clamp(Number(crop?.y) || 0, 0, 1 - h);
  return { x, y, w, h };
}

// The first crop offered: the largest 4:5 box, centred, from near the top.
export function defaultCrop(iw, ih) {
  const ratio = CARD_W / CARD_H;
  let w = 1;
  let h = (iw / ratio) / ih;
  if (h > 1) { h = 1; w = (ih * ratio) / iw; }
  return fitCrop({ x: (1 - w) / 2, y: Math.min(0.04, 1 - h), w }, iw, ih);
}

// The card photograph (800 x 1000) cut from the photograph.
export function renderCard(photo, crop, w = CARD_W, h = CARD_H) {
  const c = fitCrop(crop, photo.width, photo.height);
  const out = document.createElement('canvas');
  out.width = w;
  out.height = h;
  const ctx = out.getContext('2d');
  ctx.imageSmoothingQuality = 'high';
  ctx.drawImage(photo.canvas, c.x * photo.width, c.y * photo.height, c.w * photo.width, c.h * photo.height, 0, 0, w, h);
  return out;
}

// Gentle advice about a framed photograph. Nothing here stops anyone from sending it.
export function photoHints(photo, crop) {
  const hints = [];
  const c = fitCrop(crop, photo.width, photo.height);
  if (c.h * photo.height < 450) hints.push('small');
  const small = renderCard(photo, c, 80, 100);
  const px = small.getContext('2d').getImageData(0, 0, 80, 100).data;
  const lum = (i) => 0.299 * px[i] + 0.587 * px[i + 1] + 0.114 * px[i + 2];
  const band = [];
  for (let y = 0; y < 10; y++) {
    for (let x = 0; x < 14; x++) {          // the two top corners, beside the head
      band.push(lum((y * 80 + x) * 4));
      band.push(lum((y * 80 + 79 - x) * 4));
    }
  }
  const mean = band.reduce((a, b) => a + b, 0) / band.length;
  const sd = Math.sqrt(band.reduce((a, b) => a + (b - mean) ** 2, 0) / band.length);
  if (mean < 135) hints.push('dark_background');
  else if (sd > 26) hints.push('busy_background');
  let face = 0;
  let n = 0;
  for (let y = 25; y < 60; y++) for (let x = 25; x < 55; x++) { face += lum((y * 80 + x) * 4); n++; }
  if (face / n < 75) hints.push('dark_photo');
  return hints;
}

export const HINT_TEXT = {
  small: 'The photograph is small, so it may look blurred on the website. A new photograph from the phone camera is better.',
  dark_background: 'The background looks dark. A plain light-coloured wall works best.',
  busy_background: 'There seem to be things behind you. A plain light-coloured wall works best.',
  dark_photo: 'The face looks dark. Stand facing a window or in daylight.',
};

// The framing tool. Returns getCrop() and a way to be told of changes.
export function frameEditor(host, photo, crop, { onChange } = {}) {
  const frame = document.createElement('div');
  frame.className = 'pf-frame';
  const img = document.createElement('img');
  img.className = 'pf-img';
  img.alt = '';
  img.draggable = false;
  img.src = photo.dataUrl || photo.canvas.toDataURL('image/jpeg', 0.9);
  const hair = document.createElement('div');
  hair.className = 'pf-hair';
  const hairLabel = document.createElement('span');
  hairLabel.textContent = 'Top of the hair';
  hair.append(hairLabel);
  const oval = document.createElement('div');
  oval.className = 'pf-oval';
  frame.append(img, oval, hair);
  const zoomLabel = document.createElement('label');
  zoomLabel.className = 'pf-zoom';
  const zoomText = document.createElement('span');
  zoomText.textContent = 'Zoom';
  const zoom = document.createElement('input');
  zoom.type = 'range';
  zoom.min = '100';
  zoom.max = '400';
  zoom.step = '1';
  zoomLabel.append(zoomText, zoom);
  const help = document.createElement('p');
  help.className = 'pf-help';
  help.textContent = 'Drag the photograph so the top of the hair touches the line and the head fills the oval. Use Zoom to make it bigger or smaller.';
  host.replaceChildren(frame, zoomLabel, help);

  const iw = photo.width;
  const ih = photo.height;
  let c = fitCrop(crop || defaultCrop(iw, ih), iw, ih);
  const minW = Math.max(0.02, Math.min(1, (CARD_W / CARD_H) * ih / iw) / 4);

  function maxW() { return Math.min(1, (CARD_W / CARD_H) * ih / iw); }
  function draw() {
    const W = frame.clientWidth || 300;
    const s = W / (c.w * iw);
    img.style.width = `${iw * s}px`;
    img.style.height = `${ih * s}px`;
    img.style.transform = `translate(${-c.x * iw * s}px, ${-c.y * ih * s}px)`;
    zoom.value = String(Math.round(clamp((maxW() / c.w) * 100, 100, 400)));
  }
  function changed() { draw(); onChange?.(getCrop()); }
  function setWidth(w, cx = c.x + c.w / 2, cy = c.y + c.h / 2) {
    const nw = clamp(w, Math.max(minW, maxW() / 4), maxW());
    const nh = (nw * iw) / (CARD_W / CARD_H) / ih;
    c = fitCrop({ x: cx - nw / 2, y: cy - nh / 2, w: nw }, iw, ih);
  }
  zoom.addEventListener('input', () => { setWidth(maxW() / (Number(zoom.value) / 100)); changed(); });

  const pointers = new Map();
  let start = null;
  frame.addEventListener('pointerdown', (ev) => {
    frame.setPointerCapture(ev.pointerId);
    pointers.set(ev.pointerId, { x: ev.clientX, y: ev.clientY });
    start = { c: { ...c }, pts: new Map([...pointers].map(([k, v]) => [k, { ...v }])) };
  });
  frame.addEventListener('pointermove', (ev) => {
    if (!pointers.has(ev.pointerId) || !start) return;
    pointers.set(ev.pointerId, { x: ev.clientX, y: ev.clientY });
    const W = frame.clientWidth || 300;
    const ids = [...start.pts.keys()].filter((k) => pointers.has(k));
    if (ids.length >= 2) {
      const [a, b] = ids;
      const d0 = Math.hypot(start.pts.get(a).x - start.pts.get(b).x, start.pts.get(a).y - start.pts.get(b).y) || 1;
      const d1 = Math.hypot(pointers.get(a).x - pointers.get(b).x, pointers.get(a).y - pointers.get(b).y) || 1;
      c = { ...start.c };
      setWidth(start.c.w * (d0 / d1));
    } else {
      const p0 = start.pts.get(ev.pointerId);
      if (!p0) return;
      const s = W / (start.c.w * iw);
      c = fitCrop({ x: start.c.x - (ev.clientX - p0.x) / s / iw, y: start.c.y - (ev.clientY - p0.y) / s / ih, w: start.c.w }, iw, ih);
    }
    changed();
  });
  const end = (ev) => {
    pointers.delete(ev.pointerId);
    start = pointers.size ? { c: { ...c }, pts: new Map([...pointers].map(([k, v]) => [k, { ...v }])) } : null;
  };
  frame.addEventListener('pointerup', end);
  frame.addEventListener('pointercancel', end);
  frame.addEventListener('wheel', (ev) => {
    ev.preventDefault();
    setWidth(c.w * (ev.deltaY > 0 ? 1.06 : 1 / 1.06));
    changed();
  }, { passive: false });
  frame.tabIndex = 0;
  frame.setAttribute('role', 'img');
  frame.setAttribute('aria-label', 'The photograph in the card frame. Use the arrow keys to move it.');
  frame.addEventListener('keydown', (ev) => {
    const step = c.w * 0.03;
    const moves = { ArrowLeft: [-step, 0], ArrowRight: [step, 0], ArrowUp: [0, -step], ArrowDown: [0, step] };
    if (!moves[ev.key]) return;
    ev.preventDefault();
    c = fitCrop({ x: c.x + moves[ev.key][0], y: c.y + moves[ev.key][1] * (iw / ih), w: c.w }, iw, ih);
    changed();
  });
  const ro = typeof ResizeObserver === 'function' ? new ResizeObserver(draw) : null;
  ro?.observe(frame);
  requestAnimationFrame(draw);

  function getCrop() { return { ...c }; }
  return { getCrop, destroy() { ro?.disconnect(); host.replaceChildren(); } };
}
