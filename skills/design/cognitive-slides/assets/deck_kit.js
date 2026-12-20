/**
 * deck_kit.js — a pptxgenjs layer that makes the cognitive rules the default.
 *
 * The point of this file is that the rules stop being things you remember and
 * start being the only easy path. You cannot accidentally add an accent stripe,
 * because there is no function that draws one. The headline slot only accepts a
 * sentence. Code blocks refuse to grow past ten lines.
 *
 *   const K = require('./deck_kit');
 *   const d = K.deck({ title: 'Pointers', accent: 'D62828' });
 *   const s = d.page('Memory addresses are just integers with a promise');
 *   K.byteColumn(s, { x: 1.0, y: 2.2, bytes: ['0x7ffd', '0x7ffe'], mark: 1 });
 *   d.save('/mnt/user-data/outputs/pointers.pptx');
 *
 * Every geometry argument is in inches on a 13.333 x 7.5 canvas.
 */
const pptxgen = require('pptxgenjs');

const W = 13.333, H = 7.5;
const MARGIN = 0.7;

// ---------------------------------------------------------------- palette
// One dominant ink, one accent, one wash. Nothing else. A third hue is how
// decks start looking like corporate templates.
const DEFAULTS = {
  paper:  'FFFFFF',
  ink:    '1B1B1E',   // body text, structural lines
  deep:   '2B2D42',   // dominant: headers on dark slides, diagram bodies
  mute:   '8D99AE',   // secondary: axes, captions, inactive elements
  wash:   'EDF2F4',   // panel fill
  accent: 'D62828',   // THE critical path. One per slide. Never decorative.
  accentWash: 'FBE3E3',
  sans: 'Calibri',    // prose
  mono: 'Courier New',// code, variables, symbols — a functional distinction
  bodySize: 24,       // projected default; set 17 for a read-alone handout deck
  headSize: 32,
  headMaxWords: 9,    // see SKILL.md on the 7-vs-9 tension
  numbers: true       // slide index, no total (a total invites clock-watching)
};

function deck(opts = {}) {
  const cfg = Object.assign({}, DEFAULTS, opts);
  const pres = new pptxgen();
  pres.layout = 'LAYOUT_WIDE';
  const state = { n: 0, cfg, pres, log: [] };

  function page(assertion, o = {}) {
    const s = pres.addSlide();
    s.background = { color: o.dark ? cfg.deep : cfg.paper };
    state.n++;
    s._kit = { cfg, units: 0, index: state.n };
    if (assertion) headline(s, assertion, o);
    if (cfg.numbers && !o.dark) {
      s.addText(String(state.n), { x: W - 0.9, y: H - 0.5, w: 0.4, h: 0.28,
        align: 'right', fontFace: cfg.mono, fontSize: 10, color: cfg.mute, margin: 0 });
    }
    state.log.push({ index: state.n, assertion: assertion || '(no headline)', dark: !!o.dark });
    return s;
  }

  function headline(s, text, o = {}) {
    const words = text.trim().split(/\s+/).length;
    if (words > cfg.headMaxWords) {
      console.warn(`[kit] slide ${state.n}: headline is ${words} words — "${text}"`);
    }
    s.addText(text, {
      x: MARGIN, y: 0.5, w: W - 2 * MARGIN, h: 0.95,
      fontFace: cfg.sans, fontSize: cfg.headSize, bold: true,
      color: o.dark ? cfg.paper : cfg.ink, margin: 0, valign: 'top'
    });
    // No rule beneath. No stripe. Whitespace does the separating.
  }

  function save(path) {
    return pres.writeFile({ fileName: path }).then(() => {
      console.log(`[kit] ${state.n} slides -> ${path}`);
      return path;
    });
  }

  return { pres, cfg, page, save, log: state.log,
           get count() { return state.n; } };
}

// ---------------------------------------------------------------- primitives
// pptxgenjs shape types are plain strings; no instance needed.
const SHAPE = { rect: 'rect', round: 'roundRect', line: 'line', ellipse: 'ellipse' };
function C(s) { return s._kit.cfg; }

/** Directed connector. Arrowheads touch the block borders you pass in. */
function arrow(s, x1, y1, x2, y2, o = {}) {
  const cfg = C(s);
  const opt = { x: Math.min(x1, x2), y: Math.min(y1, y2),
    w: Math.abs(x2 - x1), h: Math.abs(y2 - y1),
    line: { color: o.color || cfg.ink, width: o.width || 1.75, endArrowType: 'triangle' } };
  if (o.dash) opt.line.dashType = 'dash';
  if (x2 < x1) opt.flipH = true;
  if (y2 < y1) opt.flipV = true;
  s.addShape(SHAPE.line, opt);
}

function seg(s, x1, y1, x2, y2, o = {}) {
  const cfg = C(s);
  const opt = { x: Math.min(x1, x2), y: Math.min(y1, y2),
    w: Math.abs(x2 - x1), h: Math.abs(y2 - y1),
    line: { color: o.color || cfg.mute, width: o.width || 1 } };
  if (o.dash) opt.line.dashType = 'dash';
  if (x2 < x1) opt.flipH = true;
  if (y2 < y1) opt.flipV = true;
  s.addShape(SHAPE.line, opt);
}

/** Cartesian axes, origin bottom-left of the plot area. */
function axes(s, ox, oy, rw, rh, o = {}) {
  const cfg = C(s);
  arrow(s, ox - 0.2, oy, ox + rw, oy, { color: cfg.mute, width: 1.25 });
  arrow(s, ox, oy + 0.2, ox, oy - rh, { color: cfg.mute, width: 1.25 });
  if (o.grid) {
    const u = o.grid;
    for (let i = 1; i * u <= rw; i++) seg(s, ox + i * u, oy, ox + i * u, oy - rh, { color: 'D8DEE6', width: 0.75 });
    for (let i = 1; i * u <= rh; i++) seg(s, ox, oy - i * u, ox + rw, oy - i * u, { color: 'D8DEE6', width: 0.75 });
  }
}

/** Labelled block. Labels sit inside, never in a legend elsewhere. */
function box(s, { x, y, w, h, label, active = false, mono = false, size }) {
  const cfg = C(s);
  s.addShape(SHAPE.round, { x, y, w, h, rectRadius: 0.08,
    fill: { color: active ? cfg.accentWash : cfg.wash },
    line: { color: active ? cfg.accent : cfg.deep, width: 1.5 } });
  if (label) s.addText(label, { x, y, w, h, align: 'center', valign: 'middle',
    fontFace: mono ? cfg.mono : cfg.sans, fontSize: size || 16, bold: true,
    color: active ? cfg.accent : cfg.deep, margin: 0 });
  s._kit.units++;
  return { x, y, w, h, cx: x + w / 2, cy: y + h / 2, r: x + w, b: y + h };
}

/** Quiet background panel. A tint, never an edge stripe. */
function panel(s, x, y, w, h, tone) {
  const cfg = C(s);
  s.addShape(SHAPE.round, { x, y, w, h, rectRadius: 0.06,
    fill: { color: tone === 'accent' ? cfg.accentWash : cfg.wash },
    line: { color: tone === 'accent' ? cfg.accentWash : cfg.wash, width: 0 } });
}

function body(s, x, y, w, text, o = {}) {
  const cfg = C(s);
  s.addText(text, { x, y, w, h: 0.4, fontFace: o.mono ? cfg.mono : cfg.sans,
    fontSize: o.size || cfg.bodySize, color: o.color || cfg.ink,
    bold: !!o.bold, margin: 0, valign: 'top', align: 'left' });
  s._kit.units++;
}

/** Small muted label pinned next to the thing it names. */
function label(s, x, y, w, text, o = {}) {
  const cfg = C(s);
  s.addText(text, { x, y, w, h: 0.3, fontFace: o.mono ? cfg.mono : cfg.sans,
    fontSize: o.size || 12, italic: o.italic !== false,
    color: o.color || cfg.mute, margin: 0, align: o.align || 'left' });
}

/** Matrix as real cells, so single cells can be marked as the active path. */
function matrix(s, { x, y, cw = 0.72, ch = 0.6, vals, mark, name, size = 14 }) {
  const cfg = C(s);
  vals.forEach((row, r) => row.forEach((v, c) => {
    const hot = mark && ((mark.row === r && mark.col === undefined) ||
                         (mark.col === c && mark.row === undefined) ||
                         (mark.row === r && mark.col === c));
    s.addShape(SHAPE.rect, { x: x + c * cw, y: y + r * ch, w: cw, h: ch,
      fill: { color: hot ? cfg.accentWash : cfg.paper },
      line: { color: cfg.mute, width: 0.75 } });
    s.addText(String(v), { x: x + c * cw, y: y + r * ch, w: cw, h: ch,
      align: 'center', valign: 'middle', fontFace: cfg.mono, fontSize: size,
      color: hot ? cfg.accent : cfg.ink, bold: !!hot, margin: 0 });
  }));
  if (name) s.addText(name, { x, y: y - 0.36, w: vals[0].length * cw, h: 0.3,
    align: 'center', fontFace: cfg.mono, fontSize: 13, bold: true, color: cfg.deep, margin: 0 });
  s._kit.units++;
  return { x, y, w: vals[0].length * cw, h: vals.length * ch };
}

/** Memory as a vertical byte column — preserves the hardware analogy. */
function byteColumn(s, { x, y, bytes, cw = 1.9, ch = 0.42, mark, base }) {
  const cfg = C(s);
  bytes.forEach((b, i) => {
    const hot = i === mark;
    s.addShape(SHAPE.rect, { x, y: y + i * ch, w: cw, h: ch,
      fill: { color: hot ? cfg.accentWash : cfg.paper },
      line: { color: hot ? cfg.accent : cfg.mute, width: hot ? 1.5 : 0.75 } });
    s.addText(String(b), { x, y: y + i * ch, w: cw, h: ch, align: 'center',
      valign: 'middle', fontFace: cfg.mono, fontSize: 13,
      color: hot ? cfg.accent : cfg.ink, margin: 0 });
    if (base !== undefined) {
      const addr = '0x' + (base + i * (bytes.addrStride || 1)).toString(16);
      s.addText(addr, { x: x - 1.15, y: y + i * ch, w: 1.05, h: ch, align: 'right',
        valign: 'middle', fontFace: cfg.mono, fontSize: 10, color: cfg.mute, margin: 0 });
    }
  });
  s._kit.units++;
  return { x, y, w: cw, h: bytes.length * ch };
}

/** Node chain / graph, isolated and thin-linked. */
function nodeChain(s, { nodes, y, x = MARGIN, gap, r = 0.26, mark }) {
  const cfg = C(s);
  const g = gap || (W - 2 * MARGIN) / Math.max(nodes.length, 1);
  const pts = nodes.map((n, i) => ({ n, cx: x + i * g + g / 2, cy: y }));
  pts.forEach((p, i) => { if (i) seg(s, pts[i - 1].cx, pts[i - 1].cy, p.cx, p.cy, { color: cfg.mute, width: 1.25 }); });
  pts.forEach((p, i) => {
    const hot = i === mark;
    s.addShape(SHAPE.ellipse, { x: p.cx - r, y: p.cy - r, w: 2 * r, h: 2 * r,
      fill: { color: hot ? cfg.accent : cfg.deep }, line: { color: cfg.paper, width: 1 } });
    s.addText(String(p.n), { x: p.cx - r, y: p.cy - r, w: 2 * r, h: 2 * r, align: 'center',
      valign: 'middle', fontFace: cfg.mono, fontSize: 12, color: cfg.paper, bold: true, margin: 0 });
  });
  s._kit.units++;
  return pts;
}

/** Horizontal stage timeline. Never vertical — reading order fights it. */
function timeline(s, { stages, y, x = MARGIN, w = W - 2 * MARGIN, mark }) {
  const cfg = C(s);
  const step = w / stages.length;
  stages.forEach((st, i) => {
    const bx = x + i * step;
    box(s, { x: bx, y, w: step - 0.25, h: 0.85, label: st, active: i === mark, size: 14 });
    if (i < stages.length - 1) arrow(s, bx + step - 0.23, y + 0.42, bx + step - 0.02, y + 0.42,
      { color: cfg.mute, width: 1.5 });
  });
}

/**
 * Code block. Hard-capped at ten lines because a longer one is a different slide.
 * Line numbers on, comments desaturated, keywords carry the only colour.
 */
function codeBlock(s, { x, y, w, lines, lang = 'py', size = 14, keywords }) {
  const cfg = C(s);
  if (lines.length > 10) {
    throw new Error(`[kit] code block has ${lines.length} lines; cap is 10. Split the slide.`);
  }
  const lh = (size + 6) / 72;
  const h = lines.length * lh + 0.5;
  s.addShape(SHAPE.round, { x, y, w, h, rectRadius: 0.06,
    fill: { color: 'F4F6F8' }, line: { color: 'F4F6F8', width: 0 } });
  const KW = keywords || /\b(def|return|for|while|if|else|elif|import|from|class|lambda|yield|in|not|and|or|None|True|False|int|char|void|struct|malloc|free|func|let|const)\b/;
  lines.forEach((ln, i) => {
    s.addText(String(i + 1), { x: x + 0.12, y: y + 0.25 + i * lh, w: 0.32, h: lh,
      align: 'right', fontFace: cfg.mono, fontSize: size - 2, color: cfg.mute, margin: 0 });
    const cut = ln.indexOf(lang === 'c' ? '//' : '#');
    const code = cut > -1 ? ln.slice(0, cut) : ln;
    const cmt = cut > -1 ? ln.slice(cut) : '';
    const runs = [];
    code.split(/(\s+)/).forEach(tok => runs.push({ text: tok,
      options: { color: KW.test(tok) ? cfg.accent : cfg.ink, bold: KW.test(tok) } }));
    if (cmt) runs.push({ text: '  ' + cmt, options: { color: cfg.mute } });
    s.addText(runs, { x: x + 0.55, y: y + 0.25 + i * lh, w: w - 0.7, h: lh,
      fontFace: cfg.mono, fontSize: size, margin: 0, valign: 'middle' });
  });
  s._kit.units++;
  return { x, y, w, h };
}

/** Drop a pre-rendered LaTeX PNG (see scripts/render_math.py). */
function mathImage(s, { path, x, y, w, h }) {
  s.addImage({ path, x, y, w, h });
  s._kit.units++;
}

/** A full-bleed dark slide. Section breaks and deliberate recovery pauses. */
function breakSlide(deckObj, { kicker, title, sub, blank = false }) {
  const s = deckObj.page(null, { dark: true });
  const cfg = deckObj.cfg;
  if (blank) return s;                       // pure black-out: nothing to read
  if (kicker) s.addText(kicker.toUpperCase(), { x: 1.1, y: 2.8, w: 11, h: 0.35,
    fontFace: cfg.sans, fontSize: 13, bold: true, color: cfg.mute, charSpacing: 3, margin: 0 });
  s.addText(title, { x: 1.1, y: 3.2, w: 11, h: 1.0,
    fontFace: cfg.sans, fontSize: 40, bold: true, color: cfg.paper, margin: 0 });
  if (sub) s.addText(sub, { x: 1.1, y: 4.3, w: 9.5, h: 0.7,
    fontFace: cfg.sans, fontSize: 16, color: 'C9CEDA', margin: 0 });
  return s;
}

/** Retrieval checkpoint. A question with the answer deliberately absent. */
function checkpoint(deckObj, question, o = {}) {
  const s = deckObj.page(null, { dark: true });
  const cfg = deckObj.cfg;
  s.addText('ANSWER BEFORE THE NEXT SLIDE', { x: 1.1, y: 2.6, w: 11, h: 0.35,
    fontFace: cfg.sans, fontSize: 13, bold: true, color: cfg.accent, charSpacing: 3, margin: 0 });
  s.addText(question, { x: 1.1, y: 3.05, w: 10.5, h: 1.6,
    fontFace: cfg.sans, fontSize: 30, bold: true, color: cfg.paper, margin: 0 });
  if (o.hint) s.addText(o.hint, { x: 1.1, y: 4.8, w: 9.5, h: 0.5,
    fontFace: cfg.sans, fontSize: 15, color: '9AA3B5', margin: 0 });
  return s;
}

module.exports = { deck, W, H, MARGIN, DEFAULTS,
  arrow, seg, axes, box, panel, body, label, matrix, byteColumn,
  nodeChain, timeline, codeBlock, mathImage, breakSlide, checkpoint };
