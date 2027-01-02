const pptxgen = require('pptxgenjs');
const fs = require('fs');
const path = require('path');
const { applyTheme } = require('/root/.claude/skills/synced/d7e40bb8-6ce7-4486-9e34-05278f5d2b93_dafb7652-fbbe-43be-ae4f-a15174d81e5c/pptx/scripts/apply_theme.js');

const DIR = process.argv[2] ? path.resolve(process.argv[2]) : __dirname;
const CH = path.join(DIR, 'charts');
const RAW = JSON.parse(fs.readFileSync(path.join(DIR, 'content.json'), 'utf8'));
const content = Array.isArray(RAW) ? RAW : RAW.slides;
const META = Object.assign({ chapter_no: 6, title_mr: 'पुरवठा आणि मागणी', slug: 'Supply_Demand', cover_chart: 'chart_DBR.png',
  gallery_title_mr: 'उदाहरण गॅलरी (Example gallery)', gallery_subtitle_mr: '', gallery_order: ['DBR', 'RBR', 'RBD', 'DBD'] }, Array.isArray(RAW) ? {} : (RAW.meta || {}));
const FONT = 'Nirmala UI';
const THEME = {
  name: 'Price Action Course', headFontFace: FONT, bodyFontFace: FONT,
  colors: { dk1: '0F1B2D', lt1: 'FFFFFF', dk2: '1B2A44', lt2: 'F2F5F9',
    accent1: '2EC4A6', accent2: 'F2545B', accent3: 'F4B942', accent4: '3D7BFD', accent5: '8A94A6', accent6: '7B61FF',
    hlink: '3D7BFD', folHlink: '7B61FF' }
};
const HEX = THEME.colors;
const NAVY = HEX.dk1, TEAL = HEX.accent1, CORAL = HEX.accent2, GOLD = HEX.accent3, SLATE = '5B6B82', TINT = HEX.lt2;

const pres = new pptxgen();
pres.layout = 'LAYOUT_WIDE'; // 13.33 x 7.5
pres.theme = { headFontFace: FONT, bodyFontFace: FONT };
pres.title = META.title_mr;
pres.author = 'AiAlgoDesk';
const C = pres.SchemeColor;

pres.defineSlideMaster({
  title: 'DARK', background: { color: NAVY },
  objects: [
    { placeholder: { options: { name: 'title', type: 'title', x: 0.8, y: 2.2, w: 7.4, h: 1.6, fontSize: 40, bold: true, color: 'FFFFFF', valign: 'bottom', align: 'left', margin: 0 }, text: '' } },
    { placeholder: { options: { name: 'body', type: 'body', x: 0.8, y: 3.95, w: 7.0, h: 0.8, fontSize: 18, color: 'CFE0F5', valign: 'top', margin: 0 }, text: '' } },
  ],
});
pres.defineSlideMaster({
  title: 'CONTENT', background: { color: 'FFFFFF' },
  objects: [
    { placeholder: { options: { name: 'title', type: 'title', x: 0.6, y: 0.35, w: 12.1, h: 0.75, fontSize: 30, bold: true, color: NAVY, valign: 'middle', align: 'left', margin: 0 }, text: '' } },
    { text: { text: `प्राइस ॲक्शन कोर्स  ·  प्रकरण ${META.chapter_no}: ${META.title_mr}`, options: { x: 0.6, y: 7.05, w: 8, h: 0.3, fontSize: 10, color: '8A94A6', margin: 0 } } },
  ],
  slideNumber: { x: 12.2, y: 7.05, w: 0.5, h: 0.3, fontSize: 10, color: '8A94A6', align: 'right' },
});

// ---------- helpers ----------
const est = (t, w, pt) => { // rough line count for Devanagari text
  const cpl = Math.max(8, Math.floor((w * 72 * 1.75) / pt)); // chars per line
  return Math.max(1, Math.ceil(String(t).length / cpl));
};
function subtitle(s, txt, x, y, w) {
  s.addText(txt, { x, y, w, h: 0.4, fontSize: 15, color: SLATE, italic: true, margin: 0, isTextBox: true });
}
function bullets(s, items, x, y, w, h, pt = 16, col = '24324A') {
  const runs = items.map((t, i) => ({ text: t, options: { bullet: { code: '25CF' }, breakLine: i < items.length - 1, paraSpaceAfter: 8, color: col } }));
  s.addText(runs, { x, y, w, h, fontSize: pt, valign: 'top', margin: 0.05, isTextBox: true, fit: 'shrink' });
}
function numCircle(s, n, x, y, d, fill) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { color: fill } });
  s.addText(String(n), { x, y, w: d, h: d, fontSize: d * 26, bold: true, color: 'FFFFFF', align: 'center', valign: 'middle', margin: 0, isTextBox: true });
}
const ACC = [TEAL, CORAL, GOLD, HEX.accent4, HEX.accent6, SLATE];
function cards(s, items, x, y, w, h, cols) {
  cols = cols || Math.min(items.length, items.length === 4 ? 2 : items.length);
  const rows = Math.ceil(items.length / cols), gap = 0.25;
  h = Math.min(h, rows * 1.75);
  const cw = (w - gap * (cols - 1)) / cols, chh = (h - gap * (rows - 1)) / rows;
  items.forEach((it, i) => {
    const cx = x + (i % cols) * (cw + gap), cy = y + Math.floor(i / cols) * (chh + gap);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: cx, y: cy, w: cw, h: chh, rectRadius: 0.12, fill: { color: TINT }, line: { color: 'E1E7EF' } });
    numCircle(s, i + 1, cx + 0.2, cy + 0.2, 0.42, ACC[i % ACC.length]);
    s.addText(it.title, { x: cx + 0.75, y: cy + 0.15, w: cw - 0.9, h: 0.52, fontSize: 16, bold: true, color: NAVY, valign: 'middle', margin: 0, isTextBox: true, fit: 'shrink' });
    s.addText(it.body || '', { x: cx + 0.2, y: cy + 0.75, w: cw - 0.4, h: chh - 0.85, fontSize: 14, color: '33435C', valign: 'top', margin: 0, isTextBox: true, fit: 'shrink' });
  });
  return h;
}
function steps(s, items, x, y, w, h, vertical) {
  const n = items.length;
  if (vertical) {
    const rh = h / n;
    items.forEach((it, i) => {
      const cy = y + i * rh;
      numCircle(s, i + 1, x, cy + 0.05, 0.42, ACC[i % ACC.length]);
      const t = typeof it === 'string' ? { title: it } : it;
      s.addText([{ text: t.title, options: { bold: true, color: NAVY, breakLine: !!t.body } }, ...(t.body ? [{ text: t.body, options: { color: '33435C', fontSize: 13 } }] : [])],
        { x: x + 0.6, y: cy, w: w - 0.6, h: rh - 0.05, fontSize: 15, valign: 'top', margin: 0, isTextBox: true, fit: 'shrink' });
    });
    return;
  }
  h = Math.min(h, s._stepsCap || 3.0);
  const gap = 0.3, cw = (w - gap * (n - 1)) / n;
  items.forEach((it, i) => {
    const t = typeof it === 'string' ? { title: it } : it;
    const cx = x + i * (cw + gap);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: cx, y, w: cw, h, rectRadius: 0.12, fill: { color: TINT }, line: { color: 'E1E7EF' } });
    numCircle(s, i + 1, cx + cw / 2 - 0.27, y + 0.22, 0.54, ACC[i % ACC.length]);
    s.addText(t.title, { x: cx + 0.15, y: y + 0.9, w: cw - 0.3, h: 0.75, fontSize: 16, bold: true, color: NAVY, align: 'center', valign: 'top', margin: 0, isTextBox: true, fit: 'shrink' });
    if (t.body) s.addText(t.body, { x: cx + 0.2, y: y + 1.65, w: cw - 0.4, h: h - 1.8, fontSize: 13.5, color: '33435C', align: 'center', valign: 'top', margin: 0, isTextBox: true, fit: 'shrink' });
    if (i === n - 1) s._lastStepsH = h;
    if (i < n - 1) s.addText('›', { x: cx + cw - 0.02, y: y + h / 2 - 0.3, w: gap + 0.04, h: 0.6, fontSize: 28, bold: true, color: GOLD, align: 'center', valign: 'middle', margin: 0, isTextBox: true });
  });
}
function table(s, headers, rows, x, y, w, pt = 14) {
  const head = headers.map(hh => ({ text: hh, options: { bold: true, color: 'FFFFFF', fill: { color: NAVY } } }));
  const body = rows.map((r, ri) => r.map(c => ({ text: String(c), options: { color: '24324A', fill: { color: ri % 2 ? 'FFFFFF' : TINT } } })));
  s.addTable([head, ...body], { x, y, w, fontSize: pt, fontFace: FONT, border: { type: 'solid', color: 'E1E7EF', pt: 0.75 }, margin: [4, 6, 4, 6], valign: 'middle' });
}
function blockHeight(b, w) {
  if (b.kind === 'bullets') return b.items.reduce((a, t) => a + est(t, w, 16) * 0.32 + 0.11, 0.1);
  if (b.kind === 'table') return 0.45 + b.rows.reduce((a, r) => a + Math.max(...r.map(c => est(c, w / r.length, 14))) * 0.3 + 0.12, 0);
  if (b.kind === 'cards') return Math.ceil(b.items.length / 2) * 1.55;
  if (b.kind === 'steps') return 1.0 * b.items.length;
  return 1.2;
}
function chartImg(s, file, x, y, w) {
  const h = w * 6.2 / 11;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x - 0.06, y: y - 0.06, w: w + 0.12, h: h + 0.12, rectRadius: 0.08, fill: { color: NAVY }, line: { color: NAVY },
    shadow: { type: 'outer', color: '000000', opacity: 0.25, blur: 8, offset: 3, angle: 90 } });
  s.addImage({ path: path.join(CH, file), x, y, w, h, altText: file });
  return h;
}


function gallery() {
  const mf = path.join(CH, 'gallery', 'manifest.json');
  if (!fs.existsSync(mf)) return;
  const items = JSON.parse(fs.readFileSync(mf, 'utf8'));
  const order = META.gallery_order || [];
  const key = it => it.label || it.formation || '';
  items.sort((a, b) => (order.indexOf(key(a)) - order.indexOf(key(b))) || (a.outcome === 'failed') - (b.outcome === 'failed'));
  const d = pres.addSlide({ masterName: 'DARK' });
  d.addText(META.gallery_title_mr, { placeholder: 'title' });
  d.addText(META.gallery_subtitle_mr || (items.length + ' खरे चार्ट (NIFTY / BANKNIFTY)'), { placeholder: 'body' });
  d.addNotes(META.gallery_notes_mr || 'पुढील स्लाइड्समध्ये प्रत्येक रचनेची अनेक खरी उदाहरणे आहेत. प्रत्येक चार्टवर आधी लेग-इन, बेस आणि लेग-आउट स्वतः शोधा, मग प्रॉक्सिमल आणि डिस्टल रेषा कुठे येतील ते ठरवा, आणि शेवटी चार्टवरील खुणांशी तुलना करा. काही उदाहरणांत क्षेत्र मोडले आहे; प्रत्येक क्षेत्र चालतेच असे नाही हे लक्षात ठेवा.');
  items.forEach((it, k) => {
    const s = pres.addSlide({ masterName: 'CONTENT' });
    s.addText(`${key(it)} · ${it.tf} · उदाहरण ${k + 1}/${items.length}`, { placeholder: 'title' });
    const held = it.outcome !== 'failed';
    if (it.outcome) {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 10.35, y: 0.45, w: 2.35, h: 0.5, rectRadius: 0.25, fill: { color: held ? TEAL : CORAL }, line: { color: held ? TEAL : CORAL } });
    s.addText(it.badge_mr || (held ? 'टिकले (Held)' : 'मोडले (Failed)'), { x: 10.35, y: 0.45, w: 2.35, h: 0.5, fontSize: 15, bold: true, color: NAVY, align: 'center', valign: 'middle', margin: 0, isTextBox: true, fit: 'shrink' });
    }
    subtitle(s, it.caption_mr || '', 0.6, 1.05, 12.1);
    const w = 9.6; chartImg(s, path.join('gallery', it.file), 0.6 + (12.1 - w) / 2, 1.5, w);
    s.addNotes(it.caption_mr || '');
  });
}

// ---------- slides ----------
const TOP = 1.25;
content.forEach((sl, idx) => { buildSlide(sl, idx); });
function buildSlide(sl, idx) {
  const id = sl.layout === 'gallery' ? 'GAL' : (idx === 0 ? 'S01' : (idx === content.length - 1 ? 'S26' : (sl.layout || (Array.isArray(RAW) ? sl.id : 'N_' + sl.id))));
  if (sl.layout === 'gallery' || (Array.isArray(RAW) && sl.id === 'S12')) { gallery(); if (sl.layout === 'gallery') return; }
  if (id === 'S01' || id === 'S26') {
    const s = pres.addSlide({ masterName: 'DARK' });
    if (id === 'S01') {
      if (META.cover_chart && fs.existsSync(path.join(CH, META.cover_chart))) s.addImage({ path: path.join(CH, META.cover_chart), x: 6.9, y: 0, w: 13.3 * 0.55, h: 13.3 * 0.55 * 6.2 / 11, transparency: 55 });
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.8, y: 1.45, w: 2.9, h: 0.5, rectRadius: 0.25, fill: { color: GOLD }, line: { color: GOLD } });
      s.addText(`प्रकरण ${META.chapter_no}  ·  प्राइस ॲक्शन कोर्स`, { x: 0.8, y: 1.45, w: 2.9, h: 0.5, fontSize: 13, bold: true, color: NAVY, align: 'center', valign: 'middle', margin: 0, isTextBox: true });
      s.addText(sl.title_mr, { placeholder: 'title' });
      s.addText(sl.subtitle_mr || '', { placeholder: 'body' });
      const it = (sl.blocks[0] && sl.blocks[0].items) || [];
      it.forEach((t, i) => {
        s.addShape(pres.shapes.OVAL, { x: 0.8, y: 5.05 + i * 0.42 + 0.1, w: 0.14, h: 0.14, fill: { color: TEAL }, line: { color: TEAL } });
        s.addText(t, { x: 1.05, y: 5.05 + i * 0.42, w: 6.8, h: 0.36, fontSize: 14, color: 'CFE0F5', margin: 0, valign: 'middle', isTextBox: true });
      });
    } else {
      s.addText(sl.title_mr, { placeholder: 'title' });
      bullets(s, sl.blocks[0].items, 0.8, 4.0, 11.5, 3.0, 17, 'CFE0F5');
      s.addShape(pres.shapes.OVAL, { x: 11.2, y: 0.8, w: 1.3, h: 1.3, fill: { color: GOLD }, line: { color: GOLD } });
      s.addText('!', { x: 11.2, y: 0.8, w: 1.3, h: 1.3, fontSize: 48, bold: true, color: NAVY, align: 'center', valign: 'middle', margin: 0, isTextBox: true });
      // recolor bullets for dark bg
    }
    s.addNotes(sl.speaker_notes_mr || '');
    return;
  }
  const s = pres.addSlide({ masterName: 'CONTENT' });
  s.addText(sl.title_mr, { placeholder: 'title' });
  let y = TOP;
  if (sl.subtitle_mr) { subtitle(s, sl.subtitle_mr, 0.6, 1.05, 12); y = 1.55; }
  const charts = sl.charts || (sl.chart ? [sl.chart] : []);
  const B = sl.blocks;

  if (charts.length > 1) {
    const labels = sl.chart_labels || (Array.isArray(RAW) ? ['ताजे (Fresh)', 'तपासलेले (Tested)', 'मोडलेले (Violated)'] : []); const cols = [TEAL, GOLD, CORAL];
    charts.forEach((f, i) => {
      const ss = i === 0 ? s : pres.addSlide({ masterName: 'CONTENT' });
      if (i > 0) { ss.addText(sl.title_mr, { placeholder: 'title' }); subtitle(ss, sl.subtitle_mr || '', 0.6, 1.05, 12); }
      const cw = 9.3; chartImg(ss, f, 0.45, y + 0.05, cw);
      const by = y + 0.05 + cw * 6.2 / 11 - 0.62;
      if (labels[i]) {
      ss.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: by, w: 2.2, h: 0.42, rectRadius: 0.2, fill: { color: cols[i] }, line: { color: cols[i] } });
      ss.addText(labels[i], { x: 0.6, y: by, w: 2.2, h: 0.42, fontSize: 14, bold: true, color: NAVY, align: 'center', valign: 'middle', margin: 0, isTextBox: true });
      }
      const cb = B.find(b => b.kind === 'cards'); const it = cb && cb.items[i];
      if (it) cards(ss, [it], 10.0, y + 0.05, 2.75, 2.2, 1);
      const bb = B.find(b => b.kind === 'bullets');
      if (i === charts.length - 1 && bb) bullets(ss, bb.items, 10.0, y + 2.5, 2.75, 6.85 - (y + 2.5), 13);
      if (false) bullets(ss, B[1].items, 10.0, y + 2.5, 2.75, 6.85 - (y + 2.5), 13);
      ss.addNotes(i === 0 ? (sl.speaker_notes_mr || '') : '');
    });
    return;
  }
  if (charts.length) {
    const cw = 9.3; chartImg(s, charts[0], 0.45, y + 0.05, cw);
    let ty = y + 0.05; const tx = 10.0, tw = 2.85;
    const tables = B.filter(b => b.kind === 'table');
    for (const b of B) {
      if (b.kind === 'bullets') { const bh = Math.min(b.items.length * 0.95, 6.85 - ty); bullets(s, b.items, tx, ty, tw, bh, 13.5); ty += bh + 0.15; }
      else if (b.kind === 'cards') { cards(s, b.items, tx, ty, tw, 6.85 - ty, 1); }
    }
    if (tables.length && ty < y + 0.3) { // no bullets: point to the table slide
      s.addText('तपशील पुढील स्लाइडवरील तक्त्यात →', { x: tx, y: ty, w: tw, h: 0.8, fontSize: 13, italic: true, color: SLATE, margin: 0, isTextBox: true });
    }
    s.addNotes(sl.speaker_notes_mr || '');
    for (const t of tables) {
      const ts = pres.addSlide({ masterName: 'CONTENT' });
      ts.addText(sl.title_mr + ' · तक्ता', { placeholder: 'title' });
      table(ts, t.headers, t.rows, 0.6, 1.35, 12.1, 17);
      ts.addNotes('');
    }
    return;
  }
  // no chart
  const W = 12.1, X = 0.6;
  if (B.some(b => b.kind === 'stat')) {
    const st = B[0].items; const sw = (W - 0.6) / 3;
    st.forEach((it, i) => {
      const x = X + i * (sw + 0.3);
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: sw, h: 1.55, rectRadius: 0.12, fill: { color: i === 1 ? NAVY : TINT }, line: { color: i === 1 ? NAVY : 'E1E7EF' } });
      s.addText(it.value, { x, y: y + 0.15, w: sw, h: 0.8, fontSize: 30, bold: true, color: i === 1 ? GOLD : NAVY, align: 'center', valign: 'middle', margin: 0, isTextBox: true, fit: 'shrink' });
      s.addText(it.label, { x, y: y + 0.95, w: sw, h: 0.45, fontSize: 14, color: i === 1 ? 'CFE0F5' : SLATE, align: 'center', margin: 0, isTextBox: true });
    });
    const sb = B.find(b => b.kind === 'steps'); if (sb) steps(s, sb.items, X, y + 1.85, W, 6.85 - (y + 1.85));
    s.addNotes(sl.speaker_notes_mr || ''); return;
  }
  if (B.some(b => b.kind === 'quiz')) {
    const q = B[0].questions; const cw = (W - 0.3) / 2;
    q.forEach((qq, i) => {
      const col = i < 3 ? 0 : 1, row = i < 3 ? i : i - 3;
      const x = X + col * (cw + 0.3), yy = y + row * 1.78, hh = 1.62;
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: yy, w: cw, h: hh, rectRadius: 0.1, fill: { color: TINT }, line: { color: 'E1E7EF' } });
      s.addText(qq.q, { x: x + 0.2, y: yy + 0.08, w: cw - 0.4, h: 0.62, fontSize: 14.5, bold: true, color: NAVY, valign: 'middle', margin: 0, isTextBox: true, fit: 'shrink' });
      qq.options.forEach((o, k) => {
        s.addText(o, { x: x + 0.2 + (k % 2) * (cw - 0.4) / 2, y: yy + 0.75 + Math.floor(k / 2) * 0.4, w: (cw - 0.4) / 2 - 0.05, h: 0.38, fontSize: 13, color: '33435C', valign: 'middle', margin: 0, isTextBox: true, fit: 'shrink' });
      });
    });
    s.addNotes(sl.speaker_notes_mr || ''); return;
  }
  if (B.some(b => b.kind === 'glossary')) {
    const it = B[0].items; const half = Math.ceil(it.length / 2); const cw = (W - 0.3) / 2;
    [it.slice(0, half), it.slice(half)].forEach((part, c) => {
      table(s, ['मराठी', 'English', 'अर्थ'], part.map(g => [g.mr, g.en, g.meaning_mr]), X + c * (cw + 0.3), y, cw, 11.5);
    });
    s.addNotes(sl.speaker_notes_mr || ''); return;
  }
  let yy = y;
  s._stepsCap = (sl.fill_chart || (Array.isArray(RAW) && ['S14','S15','S22'].includes(id))) ? 2.35 : 3.0;
  for (const b of B) {
    const room = 6.85 - yy;
    if (b.kind === 'bullets') {
      const bh = Math.min(blockHeight(b, W * 0.62), room);
      if (B.length === 1) { // single bullet list: two-column visual - list left, icon panel right
        bullets(s, b.items, X, yy + 0.1, W * 0.62, room - 0.2, 18);
        s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X + W * 0.67, y: yy + 0.1, w: W * 0.33, h: room - 0.3, rectRadius: 0.15, fill: { color: NAVY }, line: { color: NAVY } });
        const pimg = sl.fill_chart || META.panel_chart || (Array.isArray(RAW) ? 'chart_schematics.png' : META.cover_chart);
        if (pimg && fs.existsSync(path.join(CH, pimg))) s.addImage({ path: path.join(CH, pimg), x: X + W * 0.67 + 0.15, y: yy + 0.3, w: W * 0.33 - 0.3, h: (W * 0.33 - 0.3) * 6.2 / 11 });
        s.addText(b.items.length + ' मुद्दे', { x: X + W * 0.67, y: yy + 0.5 + (W * 0.33 - 0.3) * 6.2 / 11, w: W * 0.33, h: 0.6, fontSize: 22, bold: true, color: GOLD, align: 'center', margin: 0, isTextBox: true });
        yy += room; continue;
      }
      bullets(s, b.items, X, yy, W, bh, 16); yy += bh + 0.15;
    } else if (b.kind === 'cards') {
      const ch = Math.min(room, B.length > 1 ? 2.4 : room); const ah = cards(s, b.items, X, yy, W, ch, b.items.length <= 3 ? b.items.length : (b.items.length === 4 ? 4 : 3)); yy += ah + 0.25;
    } else if (b.kind === 'steps') {
      const ch = Math.min(room, B.length > 1 ? 2.6 : room);
      if (b.items.length > 5) { steps(s, b.items, X, yy, W, ch, true); yy += ch + 0.25; } else { steps(s, b.items, X, yy, W, ch); yy += Math.min(ch, s._stepsCap) + 0.25; }
    } else if (b.kind === 'table') {
      table(s, b.headers, b.rows, X, yy, W, B.length === 1 ? 17 : 14); yy += blockHeight(b, W) * (B.length === 1 ? 1.25 : 1) + 0.2;
    }
  }
  const FILL = Array.isArray(RAW) ? { S03: 'chart_DBR.png', S14: 'chart_prox_dist.png', S15: 'chart_erc_nrc.png', S22: 'chart_trade.png', S16: 'chart_schematics.png' } : {}; if (sl.fill_chart) FILL[id] = sl.fill_chart;
  if (((Array.isArray(RAW) && id === 'S16') || (sl.fill_chart && B.length === 1 && B[0].kind === 'table'))) yy = Math.max(yy, 4.35);
  if (FILL[id] && yy < 4.9) { const fw = Math.min(12.1, (6.75 - yy - 0.1) * 11 / 6.2); chartImg(s, FILL[id], 0.6 + (12.1 - fw) / 2, yy + 0.05, fw); }
  s.addNotes(sl.speaker_notes_mr || '');
}

(async () => {
  const out = path.join(DIR, `Ch${String(META.chapter_no).padStart(2, '0')}_${META.slug}_MR.pptx`);
  await pres.writeFile({ fileName: out });
  await applyTheme(out, THEME);
  console.log('written', out);
})();
