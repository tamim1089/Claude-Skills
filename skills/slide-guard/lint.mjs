#!/usr/bin/env node
// slide-guard lint: checks Slidev decks (.md) and their CSS against plain, machine-checkable slide rules.
// Node built-ins only.
//
//   node lint.mjs <deck.md | style.css> [...]   lint; exit 1 if any error
//        --overlay <file.json>                 use this overlay instead of the nearest .slide-rules.json
//        --png <dir>                           also check rendered PNGs (1.png, 2.png, ...) from slidev export
//        --json                                machine-readable output
//        --list                                print every rule id with a one-line meaning
//   node lint.mjs --hook                       PostToolUse hook mode: reads the hook JSON on stdin,
//                                              silent unless the edited deck has errors (then exit 2)

import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));

const RULE_DOC = {
  'copy.banned-word': 'Banned hype or promo word in visible text',
  'copy.performative': 'Performative pattern (contrast slogans, "becomes", "turns X into Y", ranking slogans, metaphors)',
  'copy.title-length': 'h1 longer than limits.titleMaxChars characters',
  'copy.word-count': 'More body words on one slide than limits.wordsPerSlide',
  'copy.emoji': 'Emoji in slide text',
  'type.mono-text': 'Monospace font on ordinary text (p, h1-h3, li, page number); code blocks are fine',
  'type.contrast': 'Text contrast below 4.5:1 (body) or 3:1 (large), computed from CSS colours, opacity and background',
  'type.opacity': 'Text with opacity below 1',
  'type.grey-text': 'Body text in a mid grey',
  'type.letter-spacing': 'Letter-spacing below limits.letterSpacingMinEm',
  'type.heading-weight': 'Heading font-weight above limits.headingWeightMax',
  'type.all-caps': 'ALL-CAPS word of 4+ letters outside mono labels',
  'type.uppercase': 'text-transform: uppercase outside mono labels',
  'type.banned-font': 'Banned font family',
  'type.serif': 'Serif font in slide text (when the overlay sets fonts.noSerif)',
  'type.min-size': 'Text smaller than limits.minFontPxAt980 scaled to the canvas',
  'type.line-height': 'Line-height smaller than the font size: wrapped lines overlap',
  'slidev.line-height': 'Slidev default line-height (p 24px, h1 40px) wins over your CSS and overlaps large text',
  'slidev.h1-p-opacity': 'Slidev default `.slidev-layout h1 + p { opacity: .5 }` fades the paragraph after a title',
  'slidev.h6': 'Slidev h6 is uppercase, tracked and 40% opacity by default',
  'slidev.blank-line-in-html': 'Blank line inside HTML followed by an indented line (code block) or by text inside SVG: breaks the slide',
  'slidev.dollar-in-html': '$math$ inside an HTML block is not rendered by KaTeX',
  'slidev.markdown-in-html': 'Markdown syntax inside an HTML block is shown raw',
  'slidev.relative-asset': 'Relative ../ asset path: breaks in Slidev; put the file in public/ and use /name',
  'slidev.missing-asset': 'Absolute /asset not found in the deck\'s public/ folder',
  'slidev.root-in-slide-style': ':root inside a slide <style>: slide styles are scoped, so :root never matches',
  'figure.fake-plot': 'SVG bezier curve (C/S/Q/T) in an element called plot/chart/graph/data without data-source',
  'figure.missing-data': 'data-source file not found',
  'figure.no-y-ticks': 'Plot SVG has no numeric y-axis tick labels',
  'figure.no-x-ticks': 'Plot SVG has no numeric x-axis tick labels',
  'figure.text-outside-viewbox': 'SVG text placed outside its viewBox: clipped in the render',
  'evidence.label-in-chrome': 'SOURCE/MODELLED/SIMULATED label in a header, footer or meta line instead of on a claim',
  'palette.banned': 'Colour within bannedDeltaE (CIEDE2000) of a banned colour',
  'palette.off-palette': 'Colour not in the project palette',
  'palette.body-ink': 'Body text not in the project\'s body ink colour',
  'brand.spelling': 'Project or product name misspelled',
  'brand.wordmark-font': 'Wordmark uses the same font as the slide title',
  'logo.colour-non-compliant': 'Official logo asset measured too close to a banned colour; report it',
  'logo.unofficial': 'An image that looks like a logo but is not the official asset',
  'render.blank': 'Rendered PNG is (almost) one flat colour: rendering failed',
  'render.edge': 'Rendered PNG has content touching the slide edge: possible overflow or clipping',
  'render.banned-colour': 'Rendered PNG contains a banned colour (with location)',
  'render.count': 'Number of rendered PNGs differs from number of slides',
};

// ---------------------------------------------------------------- rules
const isObj = v => v && typeof v === 'object' && !Array.isArray(v);
function mergeRules(a, b) {
  if (Array.isArray(a) && Array.isArray(b)) {
    const out = [], seen = new Map();
    for (const x of [...a, ...b]) {
      const key = isObj(x) && x.id ? 'id:' + x.id : (typeof x === 'string' ? 's:' + x.toLowerCase() : JSON.stringify(x));
      if (seen.has(key)) out[seen.get(key)] = x; else { seen.set(key, out.length); out.push(x); }
    }
    return out;
  }
  if (isObj(a) && isObj(b)) { const o = { ...a }; for (const k of Object.keys(b)) o[k] = k in a ? mergeRules(a[k], b[k]) : b[k]; return o; }
  return b === undefined ? a : b;
}
function findOverlay(dir) {
  let d = path.resolve(dir);
  for (;;) {
    const f = path.join(d, '.slide-rules.json');
    if (fs.existsSync(f)) return f;
    const p = path.dirname(d); if (p === d) return null; d = p;
  }
}
function loadRules(target, overlayArg) {
  let rules = JSON.parse(fs.readFileSync(path.join(HERE, 'rules.base.json'), 'utf8'));
  const ov = overlayArg || findOverlay(path.dirname(path.resolve(target)));
  if (ov) { rules = mergeRules(rules, JSON.parse(fs.readFileSync(ov, 'utf8'))); rules._overlay = ov; }
  return rules;
}

// ---------------------------------------------------------------- report
class Report {
  constructor(rules) { this.rules = rules; this.items = []; this.seen = new Set(); this.notes = []; }
  add(id, file, line, msg, sev = 'error', sub = '') {
    sev = (this.rules.severity || {})[sub ? `${id}.${sub}` : id] || (this.rules.severity || {})[id] || sev;
    if (sev === 'off') return;
    const key = `${file}:${line}:${id}:${sub}`;
    if (this.seen.has(key)) return;
    this.seen.add(key);
    this.items.push({ sev, id, file, line, msg });
  }
  get errors() { return this.items.filter(i => i.sev === 'error'); }
  get warns() { return this.items.filter(i => i.sev !== 'error'); }
}

// ---------------------------------------------------------------- colour
const NAMED = { black: '#000000', white: '#ffffff', gray: '#808080', grey: '#808080', silver: '#c0c0c0', red: '#ff0000', green: '#008000', blue: '#0000ff', yellow: '#ffff00', orange: '#ffa500', purple: '#800080', darkgray: '#a9a9a9', darkgrey: '#a9a9a9', lightgray: '#d3d3d3', lightgrey: '#d3d3d3', dimgray: '#696969', dimgrey: '#696969', slategray: '#708090', gainsboro: '#dcdcdc', whitesmoke: '#f5f5f5' };
function parseColor(s) {
  if (!s) return null;
  s = String(s).trim().toLowerCase();
  if (NAMED[s]) s = NAMED[s];
  let m = s.match(/^#([0-9a-f]{3,8})$/);
  if (m) {
    let h = m[1];
    if (h.length === 3 || h.length === 4) h = [...h].map(c => c + c).join('');
    if (h.length !== 6 && h.length !== 8) return null;
    return { r: parseInt(h.slice(0, 2), 16), g: parseInt(h.slice(2, 4), 16), b: parseInt(h.slice(4, 6), 16), a: h.length === 8 ? parseInt(h.slice(6, 8), 16) / 255 : 1 };
  }
  m = s.match(/^rgba?\(\s*([\d.]+)[\s,]+([\d.]+)[\s,]+([\d.]+)(?:\s*[,/]\s*([\d.]+%?))?\s*\)$/);
  if (m) return { r: +m[1], g: +m[2], b: +m[3], a: m[4] === undefined ? 1 : (m[4].endsWith('%') ? parseFloat(m[4]) / 100 : parseFloat(m[4])) };
  return null;
}
const COLOR_TOKEN = /#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)/g;
function firstColor(v) { if (!v) return null; const t = v.match(COLOR_TOKEN); if (t) return parseColor(t[0]); const w = v.trim().split(/\s+/).find(x => NAMED[x.toLowerCase()]); return w ? parseColor(w) : null; }
const hex = c => '#' + [c.r, c.g, c.b].map(v => Math.round(v).toString(16).padStart(2, '0')).join('').toUpperCase();
function lum(c) { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); }
function contrast(a, b) { const L1 = lum(a), L2 = lum(b); return (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05); }
const blend = (fg, bg, al) => ({ r: fg.r * al + bg.r * (1 - al), g: fg.g * al + bg.g * (1 - al), b: fg.b * al + bg.b * (1 - al), a: 1 });
function lab(c) {
  const f = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
  const R = f(c.r), G = f(c.g), B = f(c.b);
  const X = (R * 0.4124564 + G * 0.3575761 + B * 0.1804375) / 0.95047, Y = R * 0.2126729 + G * 0.7151522 + B * 0.072175, Z = (R * 0.0193339 + G * 0.119192 + B * 0.9503041) / 1.08883;
  const g = t => t > 216 / 24389 ? Math.cbrt(t) : (24389 / 27 * t + 16) / 116;
  return [116 * g(Y) - 16, 500 * (g(X) - g(Y)), 200 * (g(Y) - g(Z))];
}
function de2000(c1, c2) {
  const [L1, a1, b1] = lab(c1), [L2, a2, b2] = lab(c2), rad = Math.PI / 180;
  const Cb = (Math.hypot(a1, b1) + Math.hypot(a2, b2)) / 2, G = 0.5 * (1 - Math.sqrt(Cb ** 7 / (Cb ** 7 + 25 ** 7)));
  const a1p = a1 * (1 + G), a2p = a2 * (1 + G), C1p = Math.hypot(a1p, b1), C2p = Math.hypot(a2p, b2);
  const hh = (b, a) => (a === 0 && b === 0) ? 0 : ((Math.atan2(b, a) / rad) + 360) % 360;
  const h1p = hh(b1, a1p), h2p = hh(b2, a2p);
  let dhp = 0; if (C1p * C2p) { dhp = h2p - h1p; if (dhp > 180) dhp -= 360; else if (dhp < -180) dhp += 360; }
  const dLp = L2 - L1, dCp = C2p - C1p, dHp = 2 * Math.sqrt(C1p * C2p) * Math.sin(dhp * rad / 2);
  const Lbp = (L1 + L2) / 2, Cbp = (C1p + C2p) / 2;
  let hbp = h1p + h2p;
  if (C1p * C2p) hbp = Math.abs(h1p - h2p) > 180 ? (h1p + h2p < 360 ? (h1p + h2p + 360) / 2 : (h1p + h2p - 360) / 2) : (h1p + h2p) / 2;
  const T = 1 - 0.17 * Math.cos((hbp - 30) * rad) + 0.24 * Math.cos(2 * hbp * rad) + 0.32 * Math.cos((3 * hbp + 6) * rad) - 0.2 * Math.cos((4 * hbp - 63) * rad);
  const dTh = 30 * Math.exp(-(((hbp - 275) / 25) ** 2)), Rc = 2 * Math.sqrt(Cbp ** 7 / (Cbp ** 7 + 25 ** 7));
  const Sl = 1 + 0.015 * (Lbp - 50) ** 2 / Math.sqrt(20 + (Lbp - 50) ** 2), Sc = 1 + 0.045 * Cbp, Sh = 1 + 0.015 * Cbp * T, Rt = -Math.sin(2 * dTh * rad) * Rc;
  return Math.sqrt((dLp / Sl) ** 2 + (dCp / Sc) ** 2 + (dHp / Sh) ** 2 + Rt * (dCp / Sc) * (dHp / Sh));
}
function bannedList(rules) { return ((rules.palette || {}).banned || []).map(b => ({ ...b, c: parseColor(b.hex || b) })).filter(b => b.c); }
function nearestBanned(c, rules) {
  let best = null;
  for (const b of bannedList(rules)) { const d = de2000(c, b.c); if (!best || d < best.d) best = { d, hex: b.hex || b, why: b.why }; }
  return best && best.d < ((rules.palette || {}).bannedDeltaE ?? 10) ? best : null;
}

// ---------------------------------------------------------------- CSS
function splitTop(s, sep = ',') { const out = []; let depth = 0, cur = ''; for (const ch of s) { if (ch === '(' || ch === '[') depth++; if (ch === ')' || ch === ']') depth--; if (ch === sep && depth === 0) { out.push(cur); cur = ''; } else cur += ch; } if (cur.trim()) out.push(cur); return out.map(x => x.trim()).filter(Boolean); }
function parseCss(text, file, startLine = 1, extra = {}) {
  const src = text.replace(/\/\*[\s\S]*?\*\//g, m => m.replace(/[^\n]/g, ' '));
  const rules = [], stack = [];
  let buf = '', line = startLine, bufLine = startLine, quote = null;
  const top = () => stack[stack.length - 1];
  const parentRule = () => { for (let i = stack.length - 1; i >= 0; i--) if (stack[i].type === 'rule') return stack[i]; return null; };
  const flush = () => {
    const t = buf.trim(); buf = '';
    const r = top();
    if (!t || !r) return;
    const m = t.match(/^([-\w]+)\s*:\s*([\s\S]*)$/);
    if (!m) return;
    let value = m[2].trim(), important = false;
    if (/!important\s*$/i.test(value)) { important = true; value = value.replace(/\s*!important\s*$/i, ''); }
    (r.type === 'rule' ? r.decls : (r.decls ||= [])).push({ prop: m[1].toLowerCase(), value, important, line: bufLine, file });
  };
  for (let i = 0; i < src.length; i++) {
    const ch = src[i];
    if (quote) { buf += ch; if (ch === quote) quote = null; if (ch === '\n') line++; continue; }
    if (ch === '"' || ch === "'") { if (!buf.trim()) bufLine = line; quote = ch; buf += ch; continue; }
    if (ch === '{') {
      const prelude = buf.trim(); buf = '';
      if (prelude.startsWith('@')) stack.push({ type: 'at', prelude, line: bufLine, decls: [] });
      else {
        const parent = parentRule();
        const sels = splitTop(prelude).flatMap(s => parent ? parent.selectors.map(p => s.includes('&') ? s.replace(/&/g, p) : `${p} ${s}`) : [s]);
        const r = { type: 'rule', selectors: sels, decls: [], line: bufLine, file, ...extra };
        rules.push(r); stack.push(r);
      }
    } else if (ch === '}') { flush(); const r = stack.pop(); if (r && r.type === 'at' && /^@font-face/i.test(r.prelude)) rules.push({ type: 'fontface', selectors: [], decls: r.decls, line: r.line, file, ...extra }); }
    else if (ch === ';') flush();
    else { if (!buf.trim() && ch.trim()) bufLine = line; buf += ch; }
    if (ch === '\n') line++;
  }
  return rules;
}
function parseCompound(s) {
  const out = { tag: null, ids: [], classes: [], attrs: [], pseudos: [], pseudoEls: [] };
  const re = /(::[\w-]+(?:\([^)]*\))?)|(:[\w-]+(?:\((?:[^()]|\([^)]*\))*\))?)|(\.[\w-]+)|(#[\w-]+)|(\[[^\]]*\])|([\w-]+|\*)/g;
  let m;
  while ((m = re.exec(s))) {
    if (m[1]) out.pseudoEls.push(m[1]);
    else if (m[2]) out.pseudos.push(m[2]);
    else if (m[3]) out.classes.push(m[3].slice(1));
    else if (m[4]) out.ids.push(m[4].slice(1));
    else if (m[5]) out.attrs.push(m[5]);
    else if (m[6] && m[6] !== '*') out.tag = m[6].toLowerCase();
  }
  return out;
}
function parseSelector(sel) {
  const parts = []; let cur = '', comb = null, depth = 0;
  for (const c of sel.trim()) {
    if (c === '(' || c === '[') depth++;
    if (c === ')' || c === ']') depth--;
    if (depth === 0 && (c === '>' || c === '+' || c === '~' || /\s/.test(c))) {
      if (cur) { parts.push({ comb, s: cur }); cur = ''; comb = ' '; }
      if (!/\s/.test(c)) comb = c;
      continue;
    }
    cur += c;
  }
  if (cur) parts.push({ comb, s: cur });
  return parts.map(p => ({ comb: p.comb, ...parseCompound(p.s) }));
}
function specificity(parts) {
  let a = 0, b = 0, c = 0;
  for (const p of parts) {
    a += p.ids.length; b += p.classes.length + p.attrs.length; c += (p.tag ? 1 : 0) + p.pseudoEls.length;
    for (const ps of p.pseudos) if (!/^:where\(/.test(ps)) b++;
  }
  return [a, b, c];
}
const INTERACTIVE = /^:(hover|focus|focus-within|focus-visible|active|visited|target|checked|disabled|placeholder-shown|empty)\b/;
function matchCompound(el, p) {
  if (!el || p.pseudoEls.length) return false;
  if (p.tag && el.tag !== p.tag) return false;
  for (const c of p.classes) if (!el.classes.has(c)) return false;
  for (const i of p.ids) if (el.attrs.id !== i) return false;
  for (const a of p.attrs) {
    const m = a.match(/^\[\s*([^\s~|^$*=\]]+)\s*(?:([~|^$*]?=)\s*["']?([^"'\]]*)["']?)?\s*\]$/);
    if (!m) continue;
    const v = el.attrs[m[1].toLowerCase()];
    if (v === undefined) return false;
    if (m[2] === '=' && v !== m[3]) return false;
  }
  for (const ps of p.pseudos) {
    if (INTERACTIVE.test(ps)) return false;
    if (ps === ':root' && el.tag !== 'html') return false;
    const not = ps.match(/^:not\((.*)\)$/);
    if (not && splitTop(not[1]).some(s => { const pp = parseSelector(s); return pp.length === 1 && matchCompound(el, pp[0]); })) return false;
  }
  return true;
}
function matches(el, parts, i = parts.length - 1) {
  if (!matchCompound(el, parts[i])) return false;
  if (i === 0) return true;
  const comb = parts[i].comb;
  if (comb === '>') return !!el.parent && matches(el.parent, parts, i - 1);
  if (comb === '+') return !!el.prev && matches(el.prev, parts, i - 1);
  if (comb === '~') { for (let s = el.prev; s; s = s.prev) if (matches(s, parts, i - 1)) return true; return false; }
  for (let a = el.parent; a; a = a.parent) if (matches(a, parts, i - 1)) return true;
  return false;
}
function resolveVars(v, vars, depth = 0) {
  if (!v || depth > 6 || !v.includes('var(')) return v;
  return resolveVars(v.replace(/var\(\s*(--[\w-]+)\s*(?:,\s*([^()]*(?:\([^)]*\))?[^()]*))?\)/g, (_, n, fb) => vars[n] ?? (fb ?? '').trim()), vars, depth + 1);
}
const firstFamily = v => (v || '').split(',')[0].trim().replace(/^["']|["']$/g, '').toLowerCase();
function toPx(v, parentPx, base = 16) {
  if (v == null) return null;
  v = String(v).trim();
  const m = v.match(/^(-?[\d.]+)(px|rem|em|%|pt)?$/);
  if (!m) {
    const k = { 'xx-small': 9, 'x-small': 10, small: 13, medium: 16, large: 18, 'x-large': 24, 'xx-large': 32 }[v];
    if (k) return k;
    const c = v.match(/(-?[\d.]+)px/); return c ? +c[1] : null;
  }
  const n = +m[1];
  return { px: n, rem: n * base, em: n * parentPx, '%': n * parentPx / 100, pt: n * 4 / 3 }[m[2]] ?? n;
}

// ---------------------------------------------------------------- PNG (8-bit, non-interlaced)
function readPng(file) {
  const buf = fs.readFileSync(file);
  if (buf.readUInt32BE(0) !== 0x89504e47) throw new Error('not a PNG');
  let pos = 8, w, h, depth, ctype, inter, pal = null, trns = null; const idat = [];
  while (pos < buf.length) {
    const len = buf.readUInt32BE(pos), type = buf.toString('ascii', pos + 4, pos + 8), data = buf.subarray(pos + 8, pos + 8 + len);
    if (type === 'IHDR') { w = data.readUInt32BE(0); h = data.readUInt32BE(4); depth = data[8]; ctype = data[9]; inter = data[12]; }
    else if (type === 'PLTE') pal = data; else if (type === 'tRNS') trns = data; else if (type === 'IDAT') idat.push(data); else if (type === 'IEND') break;
    pos += 12 + len;
  }
  if (depth !== 8 || inter) throw new Error('only 8-bit non-interlaced PNG is supported');
  const ch = { 0: 1, 2: 3, 3: 1, 4: 2, 6: 4 }[ctype], stride = w * ch, raw = zlib.inflateSync(Buffer.concat(idat)), out = Buffer.alloc(w * h * 4);
  let prev = Buffer.alloc(stride);
  for (let y = 0; y < h; y++) {
    const f = raw[y * (stride + 1)], cur = Buffer.from(raw.subarray(y * (stride + 1) + 1, (y + 1) * (stride + 1)));
    for (let x = 0; x < stride; x++) {
      const a = x >= ch ? cur[x - ch] : 0, b = prev[x], c = x >= ch ? prev[x - ch] : 0;
      let v = cur[x];
      if (f === 1) v += a; else if (f === 2) v += b; else if (f === 3) v += (a + b) >> 1;
      else if (f === 4) { const p = a + b - c, pa = Math.abs(p - a), pb = Math.abs(p - b), pc = Math.abs(p - c); v += pa <= pb && pa <= pc ? a : pb <= pc ? b : c; }
      cur[x] = v & 255;
    }
    for (let x = 0; x < w; x++) {
      const o = (y * w + x) * 4, i = x * ch;
      if (ctype === 6) cur.copy(out, o, i, i + 4);
      else if (ctype === 2) { cur.copy(out, o, i, i + 3); out[o + 3] = 255; }
      else if (ctype === 0) { out[o] = out[o + 1] = out[o + 2] = cur[i]; out[o + 3] = 255; }
      else if (ctype === 4) { out[o] = out[o + 1] = out[o + 2] = cur[i]; out[o + 3] = cur[i + 1]; }
      else { const p = cur[i]; out[o] = pal[p * 3]; out[o + 1] = pal[p * 3 + 1]; out[o + 2] = pal[p * 3 + 2]; out[o + 3] = trns && p < trns.length ? trns[p] : 255; }
    }
    prev = cur;
  }
  return { w, h, data: out };
}
function dominantColor(img) {
  const bins = new Map();
  for (let i = 0; i < img.data.length; i += 4) {
    if (img.data[i + 3] < 128) continue;
    const k = (img.data[i] >> 3) << 10 | (img.data[i + 1] >> 3) << 5 | (img.data[i + 2] >> 3);
    const e = bins.get(k) || { n: 0, r: 0, g: 0, b: 0 }; e.n++; e.r += img.data[i]; e.g += img.data[i + 1]; e.b += img.data[i + 2]; bins.set(k, e);
  }
  let best = null; for (const e of bins.values()) if (!best || e.n > best.n) best = e;
  return best ? { r: best.r / best.n, g: best.g / best.n, b: best.b / best.n, a: 1 } : null;
}

// ---------------------------------------------------------------- deck parsing
const HTML_BLOCK6 = /^<\/?(address|article|aside|base|basefont|blockquote|body|caption|center|col|colgroup|dd|details|dialog|dir|div|dl|dt|fieldset|figcaption|figure|footer|form|frame|frameset|h[1-6]|head|header|hr|html|iframe|legend|li|link|main|menu|menuitem|nav|noframes|ol|optgroup|option|p|param|search|section|source|summary|table|tbody|td|tfoot|th|thead|title|tr|track|ul)(?=[\s>\/]|$)/i;
const VOID = new Set(['area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr']);
const SKIP_TEXT = new Set(['title', 'desc', 'defs', 'marker', 'math', 'annotation', 'semantics', 'script', 'style', 'template', 'noscript', 'clippath', 'mask', 'pattern']);
const TITLE_CLASS = /(^|-)(title|heading|headline)$/;
const INLINE = new Set(['span', 'b', 'strong', 'em', 'i', 'a', 'code', 'small', 'sub', 'sup', 'tspan', 'mark', 'u', 's', 'abbr', 'kbd', 'br', 'img']);
const TOKEN = /<!--[\s\S]*?-->|<(style|script)\b([^>]*)>([\s\S]*?)<\/\1\s*>|^(```|~~~)[^\n]*\n[\s\S]*?^\4[ \t]*$|<\/([a-zA-Z][\w:.-]*)\s*>|<([a-zA-Z][\w:.-]*)((?:\s+[^\s"'>\/=]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+))?)*)\s*(\/?)>/gm;
function parseAttrs(s) { const a = {}; const re = /([^\s"'>\/=]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+)))?/g; let m; while ((m = re.exec(s || ''))) a[m[1].toLowerCase()] = m[2] ?? m[3] ?? m[4] ?? ''; return a; }
const decode = t => t.replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'").replace(/&middot;/g, '·').replace(/&mdash;/g, '—').replace(/&ndash;/g, '–').replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n)).replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16)));
function yamlish(lines, firstLine) {
  const o = { _lines: {} };
  lines.forEach((l, i) => { const m = l.match(/^([\w-]+)\s*:\s*(.*)$/); if (m) { o[m[1]] = m[2].trim().replace(/^['"]|['"]$/g, ''); o._lines[m[1]] = firstLine + i; } });
  o._raw = lines.map((t, i) => ({ t, n: firstLine + i }));
  return o;
}
function parseDeck(src) {
  const lines = src.split('\n'), starts = [];
  let off = 0; for (const l of lines) { starts.push(off); off += l.length + 1; }
  const lineOf = o => { let lo = 0, hi = starts.length - 1; while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (starts[mid] <= o) lo = mid; else hi = mid - 1; } return lo + 1; };
  let i = 0, head = { _lines: {}, _raw: [] };
  if (lines[0] !== undefined && lines[0].trim() === '---') {
    let j = 1; while (j < lines.length && lines[j].trim() !== '---') j++;
    head = yamlish(lines.slice(1, j), 2); i = j + 1;
  }
  const slides = []; let inFence = false;
  let cur = { fm: head, start: starts[i] ?? src.length, startLine: i + 1 };
  for (; i < lines.length; i++) {
    const t = lines[i];
    if (/^\s*(```|~~~)/.test(t)) inFence = !inFence;
    if (inFence || t.trim() !== '---') continue;
    cur.end = starts[i]; slides.push(cur);
    let j = i + 1, k = j, fm = { _lines: {}, _raw: [] };
    if (j < lines.length && /^[\w-]+\s*:/.test(lines[j])) {
      while (k < lines.length && lines[k].trim() !== '---' && (/^[\w-]+\s*:/.test(lines[k]) || /^\s+\S/.test(lines[k]) || /^\s*#/.test(lines[k]) || !lines[k].trim())) k++;
      if (k < lines.length && lines[k].trim() === '---') { fm = yamlish(lines.slice(j, k), j + 1); i = k; }
    }
    cur = { fm, start: starts[i + 1] ?? src.length, startLine: i + 2 };
  }
  cur.end = src.length; slides.push(cur);
  return { src, lines, starts, lineOf, head, slides: slides.filter((s, n) => n === 0 || src.slice(s.start, s.end).trim() || Object.keys(s.fm).length > 2) };
}

// Build an element tree per slide and collect text runs, style blocks and HTML-block problems.
// A project layout (layouts/<name>.vue) wraps every slide that uses it. Its template gives the
// wrapper elements; its <style> joins the cascade (scoped rules only reach slot content via :deep()).
function loadLayout(dir, name, cache) {
  if (cache.has(name)) return cache.get(name);
  const f = path.join(dir, 'layouts', name + '.vue');
  let lay = null;
  if (fs.existsSync(f)) {
    const src = fs.readFileSync(f, 'utf8'), starts = [0];
    for (let i = 0; i < src.length; i++) if (src[i] === '\n') starts.push(i + 1);
    const lineOf = o => { let n = 0; while (n + 1 < starts.length && starts[n + 1] <= o) n++; return n + 1; };
    const t = src.match(/<template>([\s\S]*)<\/template>/);
    lay = {
      name, file: f, tpl: t ? t[1] : '<div class="slidev-layout"><slot /></div>', tplAt: t ? t.index + 10 : 0, lineOf,
      styles: [...src.matchAll(/<style\b([^>]*)>([\s\S]*?)<\/style>/g)].map(m => ({ attrs: parseAttrs(m[1]), css: m[2], line: lineOf(m.index + m[0].indexOf('>') + 1) })),
    };
  }
  cache.set(name, lay);
  return lay;
}
function instantiateLayout(lay, parent, mk, extraClass) {
  const stack = [parent]; let slotParent = null, first = true, m;
  const re = /<!--[\s\S]*?-->|<\/([a-zA-Z][\w:.-]*)\s*>|<([a-zA-Z][\w:.-]*)((?:\s+[^\s"'>\/=]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+))?)*)\s*(\/?)>/g;
  while ((m = re.exec(lay.tpl))) {
    if (m[1]) { const idx = stack.map(n => n.tag).lastIndexOf(m[1].toLowerCase()); if (idx > 0) stack.length = idx; continue; }
    if (!m[2]) continue;
    const tag = m[2].toLowerCase();
    if (tag === 'slot') { slotParent ||= stack[stack.length - 1]; continue; }
    const attrs = parseAttrs(m[3]);
    if (first && extraClass) attrs.class = `${attrs.class || ''} ${extraClass}`;
    first = false;
    const n = mk(tag, attrs, stack[stack.length - 1], lay.lineOf(lay.tplAt + m.index));
    n.file = lay.file; n.fromLayout = true;
    if (!m[4] && !VOID.has(tag)) stack.push(n);
  }
  return slotParent || stack[stack.length - 1];
}

function buildTree(deck, file, rep, rules) {
  const { src, lineOf } = deck;
  const nodes = [], texts = [], styles = [], layoutCache = new Map();
  deck.slides.forEach((slide, si) => {
    const sn = si + 1;
    const layoutName = slide.fm.layout || (si === 0 ? 'cover' : 'default');
    const mk = (tag, attrs, parent, line) => {
      const n = { tag, attrs, classes: new Set((attrs.class || '').split(/\s+/).filter(Boolean)), parent, prev: parent ? parent._last || null : null, line, slide: sn, file, layoutName };
      if (parent) parent._last = n;
      n.inSvg = tag === 'svg' || !!(parent && parent.inSvg);
      nodes.push(n); return n;
    };
    const html = mk('html', {}, null, slide.startLine);
    const custom = loadLayout(path.dirname(file), layoutName, layoutCache);
    const layout = custom ? instantiateLayout(custom, html, mk, slide.fm.class) : mk('div', { class: `slidev-layout ${layoutName} ${slide.fm.class || ''}` }, html, slide.startLine);
    layout.isLayout = true;
    const stack = [layout];
    let mdPara = null;
    const text = (raw, offset) => {
      if (!raw) return;
      const topEl = stack[stack.length - 1];
      if (topEl.isLayout) {
        // Markdown context: headings, list items, paragraphs.
        let o = offset;
        for (const ln of raw.split('\n')) {
          const lineNo = lineOf(o); o += ln.length + 1;
          if (!ln.trim()) { mdPara = null; continue; }
          for (const im of ln.matchAll(/!\[[^\]]*\]\(([^)\s]+)/g)) checkAsset(im[1], file, lineNo, rep);
          const h = ln.match(/^(#{1,6})\s+(.*)$/);
          let node, t = ln;
          if (/^\s*\|/.test(ln)) {
            // Markdown table row: cells become td under one table.
            if (!mdPara || mdPara.tag !== 'table') mdPara = mk('table', {}, layout, lineNo);
            if (/^\s*\|?[\s:|-]+\|?\s*$/.test(ln)) continue;
            const tr = mk('tr', {}, mdPara, lineNo);
            for (const cell of ln.replace(/^\s*\||\|\s*$/g, '').split('|')) {
              const td = mk('td', {}, tr, lineNo);
              const ct = decode(cell.replace(/`[^`]*`/g, ' ').replace(/[*_]{1,3}/g, '').replace(/\{\{[\s\S]*?\}\}/g, ' '));
              if (ct.trim()) texts.push({ node: td, raw: ct, line: lineNo, slide: sn });
            }
            continue;
          }
          if (mdPara && mdPara.tag === 'table') mdPara = null;
          if (h) { node = mk('h' + h[1].length, {}, layout, lineNo); node.md = true; t = h[2]; mdPara = null; }
          else if (/^\s*([-*+]|\d+\.)\s+/.test(ln)) { node = mk('li', {}, layout, lineNo); t = ln.replace(/^\s*([-*+]|\d+\.)\s+/, ''); mdPara = null; }
          else { if (!mdPara) mdPara = mk('p', {}, layout, lineNo); node = mdPara; }
          t = decode(t.replace(/`[^`]*`/g, ' ').replace(/!\[[^\]]*\]\([^)]*\)/g, ' ').replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/\$\$?[^$]*\$\$?/g, ' ').replace(/[*_]{1,3}/g, '').replace(/\{\{[\s\S]*?\}\}/g, ' '));
          texts.push({ node, raw: t, line: lineNo, slide: sn });
        }
        return;
      }
      // Inside HTML.
      // A blank line ends a markdown-it HTML block. What follows decides whether the slide breaks.
      for (const bm of raw.matchAll(/\n[ \t]*\n/g)) {
        let ln = lineOf(offset + bm.index + 1) + 1;
        while (ln <= deck.lines.length && !deck.lines[ln - 1].trim()) ln++;
        const next = deck.lines[ln - 1];
        if (next === undefined) break;
        const indent = next.match(/^[ \t]*/)[0].replace(/\t/g, '    ').length, body = next.trim();
        const where0 = `<${topEl.tag}${topEl.attrs.class ? ' class="' + topEl.attrs.class + '"' : ''}> (opened line ${topEl.line})`;
        const blockStart = HTML_BLOCK6.test(body) || /^<\/?[A-Za-z][\w:.-]*(?:\s+[^\s"'>\/=]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+))?)*\s*\/?>\s*$/.test(body) || /^<!--/.test(body);
        if (indent >= 4) rep.add('slidev.blank-line-in-html', file, ln - 1, `Blank line inside ${where0}, then a line indented ${indent} spaces: Markdown renders it as a code block. Delete the blank line.`);
        else if (!blockStart && stack.some(n => n.inSvg)) rep.add('slidev.blank-line-in-html', file, ln - 1, `Blank line inside ${where0}: the next line becomes a Markdown paragraph inside the SVG and does not render. Delete the blank line.`);
        else if (!blockStart) rep.add('slidev.blank-line-in-html', file, ln - 1, `Blank line inside ${where0}: the next line becomes a Markdown paragraph. Fine for Markdown inside a component, otherwise delete the blank line.`, 'warn');
      }
      const clean = raw.replace(/\{\{[\s\S]*?\}\}/g, m => ' '.repeat(m.length));
      const dm = clean.match(/\$\$[\s\S]+?\$\$|\$(?!slidev|nav|page|clicks|frontmatter|renderContext)[^$\n]+\$/);
      if (dm) rep.add('slidev.dollar-in-html', file, lineOf(offset + dm.index), `"${dm[0].slice(0, 40)}" is inside HTML, so KaTeX never renders it. Put the formula in Markdown (outside the HTML block) or pre-render it.`);
      const mm = clean.match(/\*\*[^*\n]+\*\*|(?<![\w`])`[^`\n]+`(?![\w`])/);
      if (mm && !inTag(stack, 'code') && !inTag(stack, 'pre')) rep.add('slidev.markdown-in-html', file, lineOf(offset + mm.index), `"${mm[0]}" inside HTML is not Markdown; it shows raw. Use <b>/<code>.`, 'warn');
      if (stack.some(n => SKIP_TEXT.has(n.tag))) return;
      if (clean.trim()) texts.push({ node: topEl, raw: decode(clean), line: lineOf(offset + (clean.length - clean.trimStart().length)), slide: sn, offset });
    };
    TOKEN.lastIndex = slide.start;
    let pos = slide.start, m;
    while ((m = TOKEN.exec(src)) && m.index < slide.end) {
      text(src.slice(pos, m.index), pos);
      pos = TOKEN.lastIndex;
      const line = lineOf(m.index);
      if (m[1]) { if (m[1].toLowerCase() === 'style') styles.push({ css: m[3], line: lineOf(m.index + m[0].indexOf('>') + 1), slide: sn, attrs: parseAttrs(m[2]) }); }
      else if (m[4]) { mdPara = null; }
      else if (m[5]) {
        const tag = m[5].toLowerCase();
        const idx = stack.map(n => n.tag).lastIndexOf(tag);
        if (idx > 0) stack.length = idx;
      } else if (m[6]) {
        const tag = m[6].toLowerCase(), attrs = parseAttrs(m[7]);
        const parent = stack[stack.length - 1];
        if (parent.isLayout && mdPara) mdPara = null;
        const n = mk(tag, attrs, parent, line);
        for (const k of ['src', 'href', 'xlink:href', 'poster', 'data-source']) if (attrs[k] !== undefined) checkAsset(attrs[k], file, line, rep, k);
        if (!m[8] && !VOID.has(tag)) stack.push(n);
      }
    }
    text(src.slice(pos, slide.end), pos);
  });
  return { nodes, texts, styles, layouts: [...layoutCache.values()].filter(Boolean) };
}
const inTag = (stack, tag) => stack.some(n => n.tag === tag);
function checkAsset(ref, file, line, rep, attr = 'src') {
  if (!ref || /^(https?:|data:|#|mailto:|\{)/.test(ref)) return;
  if (/^\.\.\//.test(ref)) { rep.add('slidev.relative-asset', file, line, `${attr}="${ref}" uses a relative ../ path, which breaks in Slidev. Copy the file into public/ and reference it as /${path.basename(ref)}.`); return; }
  if (ref.startsWith('/') && attr !== 'data-source') {
    const dir = path.dirname(file);
    if (!fs.existsSync(path.join(dir, 'public', ref)) && !fs.existsSync(path.join(dir, ref))) rep.add('slidev.missing-asset', file, line, `${attr}="${ref}" not found in ${path.join(path.relative(process.cwd(), dir) || '.', 'public')}/.`);
  }
}

// ---------------------------------------------------------------- cascade
const PROPS = ['color', 'fill', 'opacity', 'font-size', 'font-weight', 'font-family', 'letter-spacing', 'text-transform', 'line-height', 'background-color'];
const INHERITED = new Set(['color', 'fill', 'font-size', 'font-weight', 'font-family', 'letter-spacing', 'text-transform', 'line-height']);
const SVG_PRES = ['fill', 'opacity', 'font-size', 'font-weight', 'font-family', 'letter-spacing'];
const cmpKey = (a, b) => { for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return a[i] - b[i]; return 0; };
function makeCascade(sheet, vars, rules, deckBg) {
  const prepared = [];
  sheet.forEach((r, order) => {
    if (r.type !== 'rule') return;
    r.selectors.forEach((s, i) => {
      const parts = parseSelector(s); if (!parts.length) return;
      const spec = specificity(parts);
      if (r.layoutScope) spec[1]++; // Vue adds a [data-v-*] attribute to scoped selectors
      prepared.push({ r, parts, spec, order, sel: s, deep: r.deepSel ? r.deepSel[i] : false });
    });
  });
  const weight = w => ({ bold: 700, bolder: 700, normal: 400, lighter: 300 }[w] ?? (parseFloat(w) || null));
  const FONT = /^(?:(?:italic|oblique|normal|small-caps)\s+)*(?:(\d{3}|bold|bolder|lighter|normal)\s+)?(?:(?:italic|oblique|normal|small-caps)\s+)*([\d.]+(?:px|rem|em|%|pt))(?:\s*\/\s*([\d.]+(?:px|rem|em|%)?|normal))?\s+(.+)$/i;
  function computed(el) {
    if (el._cs) return el._cs;
    const P = el.parent ? computed(el.parent) : { 'font-size': 16, color: parseColor('#000'), fill: parseColor('#000'), opacity: 1, 'font-weight': 400, 'font-family': 'serif', 'letter-spacing': 0, 'text-transform': 'none', 'line-height': null, bg: deckBg, src: {} };
    const win = {};
    const consider = (d, key, sel) => {
      let prop = d.prop, value = d.value;
      if (prop === 'background') { if (!firstColor(resolveVars(value, vars))) return; prop = 'background-color'; }
      if (prop === 'font') {
        const m = resolveVars(value, vars).trim().match(FONT);
        if (!m) return;
        const parts = { 'font-weight': m[1] || 'normal', 'font-size': m[2], 'line-height': m[3] || 'normal', 'font-family': m[4] };
        for (const [p2, v2] of Object.entries(parts)) consider({ ...d, prop: p2, value: v2 }, key, sel);
        return;
      }
      if (!PROPS.includes(prop)) return;
      const k = [d.important ? 1 : 0, ...key];
      if (!win[prop] || cmpKey(k, win[prop].k) >= 0) win[prop] = { k, d: { ...d, value }, sel };
    };
    // SVG presentation attributes: author level, specificity 0, before every stylesheet rule.
    if (el.inSvg) for (const a of SVG_PRES) if (el.attrs[a] !== undefined) consider({ prop: a, value: el.attrs[a], line: el.line, file: el.file, pres: true }, [1, 0, 0, 0, 0, -1], `${el.tag}[${a}]`);
    for (const p of prepared) {
      if (p.r.slide && p.r.slide !== el.slide) continue; // slide <style> is scoped to its slide
      if (p.r.layoutScope && (p.r.layoutScope !== el.layoutName || (!p.deep && !el.fromLayout))) continue;
      if (matches(el, p.parts)) for (const d of p.r.decls) consider(d, [p.r.origin === 'ua' ? 0 : 1, 0, ...p.spec, p.order], p.sel);
    }
    if (el.attrs.style) for (const d of parseCss(`x{${el.attrs.style}}`, el.file, el.line)[0]?.decls || []) consider(d, [1, 1, 0, 0, 0, 1e9], 'style=""');
    const cs = { src: {} };
    const val = p => win[p] ? resolveVars(win[p].d.value, vars) : null;
    for (const p of PROPS) cs.src[p] = win[p] ? { ...win[p].d, sel: win[p].sel, origin: win[p].d.file } : (INHERITED.has(p) ? P.src[p] : null);
    const fsv = val('font-size'); cs['font-size'] = fsv != null ? (toPx(fsv, P['font-size']) ?? P['font-size']) : P['font-size'];
    const fwv = val('font-weight'); cs['font-weight'] = fwv != null ? (weight(fwv) ?? P['font-weight']) : P['font-weight'];
    const ffv = val('font-family'); cs['font-family'] = ffv && ffv !== 'inherit' ? ffv : P['font-family'];
    const ttv = val('text-transform'); cs['text-transform'] = ttv || P['text-transform'];
    const lsv = val('letter-spacing');
    if (lsv != null) { const m = String(lsv).trim().match(/^(-?[\d.]+)(em|px|rem)?$/); cs.lsEm = lsv === 'normal' ? 0 : m ? (m[2] === 'em' ? +m[1] : m[2] === 'rem' ? +m[1] * 16 / cs['font-size'] : +m[1] / cs['font-size']) : 0; }
    else cs.lsEm = P.lsEm ?? 0;
    const lhv = val('line-height');
    if (lhv != null) { const m = String(lhv).trim().match(/^([\d.]+)(px|rem|em|%)?$/); cs.lhPx = lhv === 'normal' ? 1.2 * cs['font-size'] : m ? (!m[2] ? +m[1] * cs['font-size'] : toPx(lhv, cs['font-size'])) : null; cs.lhRatio = lhv === 'normal' ? 1.2 : m && !m[2] ? +m[1] : null; }
    else { cs.lhRatio = P.lhRatio; cs.lhPx = P.lhRatio ? P.lhRatio * cs['font-size'] : P.lhPx; }
    const cv = val('color'); cs.color = cv && !/currentcolor|inherit/i.test(cv) ? (parseColor(cv) ?? (cv.includes('var(') ? null : P.color)) : P.color;
    const fv = val('fill'); cs.fill = fv ? (/currentcolor/i.test(fv) ? cs.color : parseColor(fv) ?? P.fill) : P.fill;
    const ov = val('opacity'); cs.ownOpacity = ov != null ? Math.min(1, parseFloat(ov) / (String(ov).includes('%') ? 100 : 1)) : 1;
    cs.opacity = P.opacity * (isNaN(cs.ownOpacity) ? 1 : cs.ownOpacity);
    cs.opacitySrc = ov != null && cs.ownOpacity < 1 ? { ...win.opacity.d, sel: win.opacity.sel } : P.opacitySrc;
    const bv = val('background-color'); const bc = bv ? firstColor(bv) : null;
    cs.bg = bc && bc.a > 0 ? (bc.a < 1 ? blend(bc, P.bg, bc.a) : bc) : P.bg;
    el._cs = cs;
    return cs;
  }
  return computed;
}

// ---------------------------------------------------------------- checks
function bannedWordRegex(w) {
  const stem = w.endsWith('*'); let s = w.replace(/\*$/, '').replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/[-\s]+/g, '[-\\s]?');
  return new RegExp(`(?<![\\w-])${s}${stem ? '[\\w-]*' : '(?![\\w-])'}`, 'i');
}
const where = (rep, n) => n.origin && n.origin.startsWith('<') ? null : n;
function lintDeck(file, rules, rep, opts = {}) {
  const src = fs.readFileSync(file, 'utf8');
  const deck = parseDeck(src);
  const dir = path.dirname(file);
  const L = rules.limits;
  const { nodes, texts, styles, layouts } = buildTree(deck, file, rep, rules);

  // Stylesheets: browser defaults, Slidev defaults, project CSS (style.css, styles/index.css and
  // what they import), project layouts, then the deck's own <style> blocks.
  const sheet = [];
  sheet.push(...parseCss(rules.uaDefaultCss || '', '<browser default>', 1, { origin: 'ua' }));
  sheet.push(...parseCss(rules.slidevDefaultCss || '', '<slidev default>', 1, { origin: 'slidev' }));
  const theme = (deck.head.theme || 'default').trim();
  if (theme === 'default' || theme === '@slidev/theme-default') sheet.push(...parseCss(rules.slidevThemeDefaultCss || '', '<slidev default>', 1, { origin: 'slidev' }));
  else rep.notes.push(`${rel(process.cwd(), file)}: theme "${theme}" has its own CSS, which the lint does not load. Its colours and sizes are only checked in the rendered PNGs and by you.`);
  const seenCss = new Set();
  const loadCss = f => {
    if (seenCss.has(f) || !fs.existsSync(f)) return;
    seenCss.add(f);
    const text = fs.readFileSync(f, 'utf8');
    for (const m of text.matchAll(/(?:@import\s+(?:url\()?|^\s*import\s+)["']([^"']+\.css)["']/gm)) if (!/^(https?:)?\/\//.test(m[1])) loadCss(path.resolve(path.dirname(f), m[1]));
    if (f.endsWith('.css')) sheet.push(...parseCss(text, f));
  };
  for (const f of ['style.css', 'styles.css', 'styles/index.css', 'styles/index.ts', 'styles/index.js']) loadCss(path.join(dir, f));
  for (const lay of layouts) for (const st of lay.styles) {
    const rs = parseCss(st.css, lay.file, st.line, { origin: 'layout', layoutScope: 'scoped' in st.attrs ? lay.name : null });
    for (const r of rs) {
      r.deepSel = r.selectors.map(s => /:deep\(|::v-deep|>>>/.test(s));
      r.selectors = r.selectors.map(s => s.replace(/:deep\(([^)]*)\)/g, ' $1').replace(/::v-deep|>>>/g, ' ').replace(/\s+/g, ' ').trim());
    }
    sheet.push(...rs);
  }
  for (const st of styles) {
    const rs = parseCss(st.css, file, st.line, { slide: 'global' in st.attrs ? null : st.slide });
    for (const r of rs) if (r.selectors.some(s => /:root\b/.test(s)) && !('global' in st.attrs)) rep.add('slidev.root-in-slide-style', file, r.line, `:root inside the <style> of slide ${st.slide}. Slidev scopes slide styles, so these variables never reach the page. Move them to style.css.`);
    sheet.push(...rs);
  }
  const vars = {};
  for (const r of sheet) if (r.type === 'rule') for (const d of r.decls) if (d.prop.startsWith('--')) vars[d.prop] = d.value;
  const deckBg = firstColor(deck.head.background) || parseColor('#ffffff');
  const computed = makeCascade(sheet, vars, rules, deckBg);
  rawCssChecks(sheet.filter(r => !r.origin), vars, rules, rep);
  headmatterChecks(deck, file, rules, rep);

  const cw = parseFloat(deck.head.canvasWidth) || L.canvasWidthDefault;
  const minPx = L.minFontPxAt980 * cw / 980;
  const serif = new Set(rules.serifFamilies), mono = new Set(rules.monoFamilies);
  const chromeRe = new RegExp(rules.chromeClassPattern, 'i'), mathRe = new RegExp(rules.mathExemptPattern, 'i');
  const monoRe = new RegExp(rules.monoTextPattern || '(mono|courier)', 'i'), pageRe = new RegExp(rules.pageNumberClassPattern || '(page|count)', 'i');
  const ancestors = n => { const a = []; for (let x = n; x; x = x.parent) a.push(x); return a; };
  const isMono = (n, cs) => ancestors(n).some(a => ['code', 'kbd', 'pre', 'samp'].includes(a.tag)) || mono.has(firstFamily(cs['font-family']));
  const headingOf = n => { for (let a = n; a; a = a.parent) { if (/^h[1-6]$/.test(a.tag) || [...a.classes].some(c => TITLE_CLASS.test(c))) return a; if (!INLINE.has(a.tag)) return null; } return null; };
  const declLoc = (s, fallback) => s && s.file && !s.file.startsWith('<') ? [s.file, s.line] : fallback;
  const sample = t => `"${t.replace(/\s+/g, ' ').trim().slice(0, 40)}${t.trim().length > 40 ? '…' : ''}"`;

  // Per-text computed checks.
  for (const t of texts) {
    const n = t.node, cs = computed(n), txt = t.raw.trim();
    if (!txt) continue;
    const at = [file, t.line], where1 = `${sample(txt)}, slide ${t.slide}`;
    const heading = headingOf(n), monoText = isMono(n, cs), exempt = ancestors(n).some(a => mathRe.test(a.attrs.class || ''));
    const fsPx = cs['font-size'];
    // Contrast.
    const fg = n.inSvg ? cs.fill : cs.color;
    if (fg && cs.bg) {
      const eff = blend(fg, cs.bg, Math.max(0, Math.min(1, cs.opacity * (fg.a ?? 1))));
      const ratio = contrast(eff, cs.bg);
      const large = fsPx >= L.largeTextPx || (fsPx >= L.largeBoldTextPx && cs['font-weight'] >= 700);
      const need = large ? L.contrastLarge : L.contrastBody;
      if (ratio < need) rep.add('type.contrast', ...declLoc(cs.opacity < 1 ? cs.opacitySrc : (n.inSvg ? cs.src.fill : cs.src.color), at), `Contrast ${ratio.toFixed(2)}:1 < ${need}:1 for ${where1} (text ${hex(eff)} on ${hex(cs.bg)}${cs.opacity < 1 ? `, opacity ${+cs.opacity.toFixed(2)}` : ''}).`);
    }
    // Opacity.
    if (cs.opacity < 1) {
      const s = cs.opacitySrc || {};
      if (s.file === '<slidev default>' && /h1\s*\+\s*p/.test(s.sel || '')) rep.add('slidev.h1-p-opacity', ...at, `Slidev's \`.slidev-layout h1 + p { opacity: .5 }\` fades ${where1}. Add \`.slidev-layout h1 + p { opacity: 1; margin-top: 0 }\` to style.css.`);
      else if (s.file === '<slidev default>' && /h6/.test(s.sel || '')) rep.add('slidev.h6', ...at, `Slidev styles h6 at 40% opacity, uppercase and tracked: ${where1}. Use a <p class> label instead.`);
      else rep.add('type.opacity', ...declLoc(s, at), `Text opacity ${+cs.opacity.toFixed(2)} on ${where1} (from \`${s.sel || '?'}\`). Text must be fully opaque; use a solid colour.`);
    }
    if (!n.inSvg) {
      // Line-height overlap.
      const words = txt.split(/\s+/).length;
      const lhMin = heading ? L.headingLineHeightMin : L.bodyLineHeightMin;
      if (cs.lhPx && words >= 4 && cs.lhPx < lhMin * fsPx - 0.5) {
        const s = cs.src['line-height'] || {};
        if (s.file === '<slidev default>') rep.add('slidev.line-height', ...at, `Slidev's \`${s.sel} { line-height: ${s.value} }\` beats your CSS: ${Math.round(cs.lhPx)}px lines for ${Math.round(fsPx)}px text, so wrapped lines overlap (${where1}). Restate line-height with a \`.slidev-layout ...\` selector.`);
        else rep.add('type.line-height', ...declLoc(s, at), `line-height ${Math.round(cs.lhPx)}px for ${Math.round(fsPx)}px text: wrapped lines overlap (${where1}).`);
      }
      if (fsPx < minPx - 0.01) rep.add('type.min-size', ...declLoc(cs.src['font-size'], at), `${Math.round(fsPx)}px text is too small on a ${cw}px canvas (min ${Math.round(minPx)}px): ${where1}.`, 'warn');
      if (cs.lsEm < L.letterSpacingMinEm - 1e-9) rep.add('type.letter-spacing', ...declLoc(cs.src['letter-spacing'], at), `letter-spacing ${+cs.lsEm.toFixed(3)}em < ${L.letterSpacingMinEm}em on ${where1}. Use normal tracking.`);
      if (cs['text-transform'] === 'uppercase' && !monoText) {
        const s = cs.src['text-transform'] || {};
        rep.add(s.file === '<slidev default>' ? 'slidev.h6' : 'type.uppercase', ...declLoc(s, at), `text-transform: uppercase on ${where1}. Sentence case; caps only for small mono labels.`);
      }
      // Grey and project body ink.
      const col = cs.color;
      if (col && !monoText && !exempt) {
        const [l, a, b] = lab(col), chroma = Math.hypot(a, b);
        const bodyish = heading || ['p', 'li', 'blockquote', 'td', 'th', 'figcaption'].includes(n.tag) || fsPx >= 20;
        const gl = L.greyTextLightness;
        if (bodyish && chroma <= L.greyTextChromaMax && l >= gl[0] && l <= gl[1]) rep.add('type.grey-text', ...declLoc(cs.src.color, at), `Grey text ${hex(col)} on ${where1}. Use the darkest ink for anything that matters.`, 'warn');
        const ink = ((rules.palette || {}).bodyText || {}).colors;
        if (ink && bodyish && !ink.some(h => de2000(parseColor(h), col) < 2)) rep.add('palette.body-ink', ...declLoc(cs.src.color, at), `Body text ${hex(col)} on ${where1}; project body ink is ${ink.join(', ')}.`);
      }
      // Fonts.
      if ((rules.fonts || {}).noSerif && serif.has(firstFamily(cs['font-family'])) && !exempt) rep.add('type.serif', ...declLoc(cs.src['font-family'], at), `Serif font "${firstFamily(cs['font-family'])}" on ${where1}. Slides use the sans for text.`);
      // Monospace on ordinary text (p, h1-h3, li, page numbers). Code is fine.
      const fam = firstFamily(cs['font-family']);
      let blk = n; while (blk.parent && INLINE.has(blk.tag)) blk = blk.parent;
      const ordinary = ['p', 'h1', 'h2', 'h3', 'li'].includes(blk.tag) || ancestors(n).some(a => pageRe.test(a.attrs.class || ''));
      const inCode = ancestors(n).some(a => ['code', 'pre', 'kbd', 'samp'].includes(a.tag));
      if (ordinary && !inCode && (mono.has(fam) || monoRe.test(fam))) rep.add('type.mono-text', ...declLoc(cs.src['font-family'], at), `Monospace "${fam}" on ordinary text ${where1}. Use the sans; mono belongs in code blocks only.`);
    }
    // Heading weight.
    if (heading && cs['font-weight'] > L.headingWeightMax) {
      const s = cs.src['font-weight'] || {};
      if (s.file && !s.file.startsWith('<')) rep.add('type.heading-weight', s.file, s.line, `font-weight ${cs['font-weight']} > ${L.headingWeightMax} on heading ${where1}. Build hierarchy from size; use 400–600.`);
      else rep.add('type.heading-weight', ...at, `Heading ${where1} is bold by ${s.file || 'browser'} default (${cs['font-weight']}). Set font-weight 400–600.`, 'warn');
    }
    // ALL-CAPS words.
    if (!monoText) {
      const allow = new Set((rules.allCapsAllow || []).map(s => s.toUpperCase()));
      for (const w of txt.match(/(?<![\w-])[A-Z][A-Z]{3,}(?![\w-])/g) || []) if (!allow.has(w)) { rep.add('type.all-caps', ...at, `ALL-CAPS "${w}" on slide ${t.slide}. Sentence case; caps only in small mono labels.`); break; }
    }
    // Evidence label in chrome.
    const ev = new RegExp(`\\b(${(rules.evidenceLabels || []).join('|')})\\b`, 'i');
    if (ev.test(txt) && ancestors(n).some(a => ['header', 'footer'].includes(a.tag) || chromeRe.test(a.attrs.class || ''))) rep.add('evidence.label-in-chrome', ...at, `Evidence word in header/footer/meta: ${where1}. Attach SOURCE/MODELLED/SIMULATED to the number or claim it qualifies.`, 'warn');
  }

  // Copy checks, on text grouped by block element.
  const groups = new Map();
  for (const t of texts) {
    let b = t.node; while (b.parent && INLINE.has(b.tag)) b = b.parent;
    if (!groups.has(b)) groups.set(b, []);
    groups.get(b).push(t);
  }
  const banned = (rules.bannedWords || []).map(w => [w, bannedWordRegex(w)]);
  // Harvest format: { id, re, scope?: "title", severity, why }. Older format: { where, msg }.
  const perf = (rules.performative || []).map(p => ({ ...p, msg: p.msg || p.why, where: p.where || (p.scope === 'title' ? 'title' : 'any'), rx: new RegExp(p.re, (p.flags ?? 'i').replace(/[gm]/g, '')) }));
  const spell = ((rules.spelling) || []).map(s => ({ ...s, rx: new RegExp(s.re, s.flags || '') }));
  const words = new Map();
  const codeAnc = n => ancestors(n).some(a => ['code', 'pre', 'kbd', 'samp'].includes(a.tag));
  for (const [block, ts0] of groups) {
    const ts = ts0.filter(t => !codeAnc(t.node));
    if (!ts.length) continue;
    // Join the block into one line (as a reader sees it) and remember each character's source line.
    let text = '';
    const lines = [];
    for (const t of ts) {
      let ln = t.line;
      if (text && !text.endsWith(' ')) { text += ' '; lines.push(ln); }
      const raw = t.raw;
      for (let i = raw.length - raw.trimStart().length; i < raw.length; i++) {
        const c = raw[i];
        if (/\s/.test(c)) { if (c === '\n') ln++; if (text && !text.endsWith(' ')) { text += ' '; lines.push(ln); } }
        else { text += c; lines.push(ln); }
      }
    }
    text = text.trimEnd();
    if (!text) continue;
    const lineAt = i => lines[Math.max(0, Math.min(i, lines.length - 1))] ?? ts[0].line;
    const isHead = /^h[1-6]$/.test(block.tag) || [...block.classes].some(c => TITLE_CLASS.test(c));
    const isTitle = /^h[12]$/.test(block.tag) || [...block.classes].some(c => /(^|-)(title|headline)$/.test(c));
    const slide = ts[0].slide;
    const short = `"${text.slice(0, 70)}${text.length > 70 ? '…' : ''}" (slide ${slide})`;
    for (const [, rx] of banned) { const m = text.match(rx); if (m) rep.add('copy.banned-word', file, lineAt(m.index), `Banned word "${m[0]}" in ${short}. Say what it is and what it measures.`); }
    for (const p of perf) {
      if ((p.where === 'title' && !isTitle) || (p.where === 'heading' && !isHead) || (p.where === 'body' && isHead)) continue;
      const m = text.match(p.rx);
      if (m) rep.add('copy.performative', file, lineAt(m.index), `[${p.id}] ${p.msg}: "${m[0].trim().slice(0, 50)}" in ${short}.`, p.severity || 'error', p.id);
    }
    for (const s of spell) { const m = text.match(s.rx); if (m) rep.add('brand.spelling', file, lineAt(m.index), `${s.msg} Found "${m[0]}" (slide ${slide}).`, s.severity || 'error', s.id || s.re); }
    if (/\p{Extended_Pictographic}/u.test(text)) rep.add('copy.emoji', file, ts[0].line, `Emoji on slide ${slide}.`, 'warn');
    if (block.tag === 'h1' && text.length > (L.titleMaxChars ?? 62)) rep.add('copy.title-length', file, ts[0].line, `Title is ${text.length} characters (limit ${L.titleMaxChars ?? 62}): "${text.slice(0, 50)}…". Shorten it.`, 'warn');
    // Body words per slide: no headings, no SVG text, no mono labels.
    const monoBlock = isMono(block, computed(block));
    if (!isHead && !block.inSvg && !monoBlock) words.set(slide, (words.get(slide) || 0) + (text.match(/[\p{L}\p{N}][\p{L}\p{N}'’.-]*/gu) || []).length);
  }
  for (const [slide, n] of words) if (n > L.wordsPerSlide) rep.add('copy.word-count', file, deck.slides[slide - 1].startLine, `Slide ${slide} has ${n} body words (limit ${L.wordsPerSlide}). Cut to one job.`, 'warn');

  // Figures.
  const plotRe = new RegExp(rules.plotLabelPattern, 'i');
  const label = n => [n.attrs.class, n.attrs.id, n.attrs['aria-label'], n.attrs.role, n.attrs['data-kind']].filter(Boolean).join(' ');
  for (const n of nodes) {
    if (n.tag === 'path' && n.inSvg && /[CcSsQqTt]/.test(n.attrs.d || '')) {
      const chain = []; for (let a = n; a; a = a.parent) { chain.push(a); if (a.tag === 'svg') break; }
      const svgEl = chain[chain.length - 1];
      const plotty = chain.some(a => plotRe.test(label(a))) || (svgEl.parent && plotRe.test(label(svgEl.parent)));
      if (plotty && !chain.some(a => a.attrs['data-source'] !== undefined)) rep.add('figure.fake-plot', file, n.line, `Hand-placed bezier curve (d="${(n.attrs.d || '').slice(0, 28)}…") inside a plot (slide ${n.slide}). Compute the points from data, draw them, and add data-source="data/file.csv".`);
    }
    if (n.attrs['data-source'] && !/^https?:/.test(n.attrs['data-source'])) {
      const ds = n.attrs['data-source'], cands = [path.join(dir, ds), path.join(dir, 'public', ds)];
      if (!cands.some(f => fs.existsSync(f))) rep.add('figure.missing-data', file, n.line, `data-source="${ds}" not found next to the deck.`);
    }
    if (n.tag === 'text' && n.inSvg) {
      // Text placed outside the viewBox is clipped in the render.
      let svgEl = n.parent, tx = 0, ty = 0;
      for (let a = n; a && a.tag !== 'svg'; a = a.parent) { const tr = (a.attrs.transform || '').match(/translate\(\s*(-?[\d.]+)(?:[\s,]+(-?[\d.]+))?/); if (tr) { tx += +tr[1]; ty += +(tr[2] || 0); } svgEl = a.parent; }
      const vb = svgEl && (svgEl.attrs.viewbox || '').trim().split(/[\s,]+/).map(Number);
      const x = parseFloat(n.attrs.x || '0') + parseFloat(n.attrs.dx || '0') + tx, y = parseFloat(n.attrs.y || '0') + parseFloat(n.attrs.dy || '0') + ty;
      const fsz = parseFloat(n.attrs['font-size'] || '16');
      if (vb && vb.length === 4 && !/rotate/.test(n.attrs.transform || '') && (y > vb[1] + vb[3] + 1 || y - fsz * 0.7 < vb[1] - 1 || x < vb[0] - 1 || x > vb[0] + vb[2] + 1))
        rep.add('figure.text-outside-viewbox', file, n.line, `SVG text at (${Math.round(x)}, ${Math.round(y)}) is outside viewBox "${svgEl.attrs.viewbox}" on slide ${n.slide}, so it is clipped. Move it inside or enlarge the viewBox.`);
    }
    if (n.tag === 'svg' && (plotRe.test(label(n)) || (n.parent && plotRe.test(label(n.parent))))) {
      const nums = [];
      for (const t of texts) {
        if (t.node.tag !== 'text' && t.node.tag !== 'tspan') continue;
        let inside = false, tx = 0, ty = 0;
        for (let a = t.node; a; a = a.parent) {
          const tr = (a.attrs.transform || '').match(/translate\(\s*(-?[\d.]+)[\s,]+(-?[\d.]+)/); if (tr && a !== t.node) { tx += +tr[1]; ty += +tr[2]; }
          if (a === n) { inside = true; break; }
        }
        if (!inside || !/^[−–-]?\d+(?:[.,]\d+)?(?:e[−-]?\d+)?\s*%?$/i.test(t.raw.trim())) continue;
        const el = t.node.tag === 'tspan' && t.node.attrs.x === undefined ? t.node.parent : t.node;
        nums.push({ x: parseFloat(el.attrs.x) + parseFloat(el.attrs.dx || '0') + tx, y: parseFloat(el.attrs.y) + parseFloat(el.attrs.dy || '0') + ty });
      }
      const column = nums.some(a => nums.filter(b => Math.abs(b.x - a.x) <= 8 && Math.abs(b.y - a.y) > 4).length >= 1);
      const row = nums.some(a => nums.filter(b => Math.abs(b.y - a.y) <= 8 && Math.abs(b.x - a.x) > 4).length >= 1);
      if (!column) rep.add('figure.no-y-ticks', file, n.line, `Plot on slide ${n.slide} has no numeric y-axis tick labels. Readers cannot read a value off it.`);
      if (!row) rep.add('figure.no-x-ticks', file, n.line, `Plot on slide ${n.slide} has no numeric x-axis tick labels.`);
    }
  }

  // Project: logo, wordmark.
  const logo = rules.logo;
  if (logo && logo.official) {
    let first = null, count = 0;
    const nameRe = new RegExp(logo.logoNamePattern || '(logo|mark|symbol)', 'i');
    for (const n of nodes) {
      const ref = n.tag === 'img' ? n.attrs.src : n.tag === 'image' ? (n.attrs.href || n.attrs['xlink:href']) : null;
      if (!ref) continue;
      if (path.basename(ref) === logo.official) { count++; first ||= { n, ref }; }
      else if (nameRe.test(path.basename(ref))) rep.add('logo.unofficial', file, n.line, `"${ref}" looks like a logo but is not the official asset ${logo.official}.`, 'warn');
    }
    if (first) {
      const cands = [path.join(dir, 'public', first.ref), path.join(dir, first.ref), rules._overlay && logo.master ? path.join(path.dirname(rules._overlay), logo.master) : null].filter(Boolean);
      const f = cands.find(c => fs.existsSync(c));
      let msg = null;
      if (f) {
        try {
          const c = dominantColor(readPng(f)), nb = c && nearestBanned(c, rules);
          if (nb) msg = `Official logo ${logo.official} measures ${hex(c)}, CIEDE2000 ${nb.d.toFixed(1)} from banned ${nb.hex}: ${logo.status || 'colour non-compliant'}. List it as "colour non-compliant" in your report until the logo is recoloured (${logo.rule || ''}). ${count} reference(s).`;
        } catch (e) { msg = `Could not measure ${f}: ${e.message}. Status on file: ${logo.status || 'unknown'}.`; }
      } else msg = `Logo file for ${first.ref} not found to measure. Status on file: ${logo.status || 'unknown'}.`;
      if (msg) rep.add('logo.colour-non-compliant', file, first.n.line, msg, 'warn');
    }
  }
  const wm = rules.wordmark;
  if (wm && wm.class) {
    const wt = texts.find(t => { for (let a = t.node; a; a = a.parent) if (a.classes.has(wm.class)) return true; return false; });
    const tt = texts.find(t => t.node.tag === (wm.title || 'h1'));
    if (wt && tt) {
      const a = firstFamily(computed(wt.node)['font-family']), b = firstFamily(computed(tt.node)['font-family']);
      if (a === b) rep.add('brand.wordmark-font', file, wt.line, `Wordmark and ${wm.title || 'h1'} both use "${a}". The wordmark needs its own lettering (design rules §3.1).`);
    }
  }
  return { slides: deck.slides.length };
}

// Declaration-level checks on every author stylesheet rule (works without a deck too).
function rawCssChecks(sheet, vars, rules, rep) {
  const L = rules.limits, serif = new Set(rules.serifFamilies), mono = new Set(rules.monoFamilies), mathRe = new RegExp(rules.mathExemptPattern, 'i');
  const monoRe = new RegExp(rules.monoTextPattern || '(mono|courier)', 'i'), pageRe = new RegExp(rules.pageNumberClassPattern || '(page|count)', 'i');
  const banned = new Set((rules.bannedFonts || []).map(f => f.toLowerCase()));
  const allowed = ((rules.palette || {}).allowed || []).map(parseColor).filter(Boolean);
  for (const r of sheet) {
    const get = p => { const d = r.decls.filter(x => x.prop === p).pop(); return d ? { ...d, v: resolveVars(d.value, vars) } : null; };
    const sels = r.selectors.join(', ');
    const headingSel = r.selectors.some(s => { const last = parseSelector(s).pop() || {}; return /^h[1-6]$/.test(last.tag || '') || (last.classes || []).some(c => TITLE_CLASS.test(c)); });
    const textSel = r.selectors.some(s => { const last = parseSelector(s).pop() || {}; return /^(p|h[1-6]|li|span|a|td|th|blockquote|figcaption|label|small|b|strong|em|text|tspan)$/.test(last.tag || ''); }) || r.decls.some(d => /^(font|color|line-height|letter-spacing)/.test(d.prop));
    const ff = get('font-family') || get('font');
    const famOf = (d, v) => firstFamily(d.prop === 'font' ? v.replace(/^.*?[\d.]+(px|rem|em|%|pt)\s*(\/\s*\S+\s*)?/, '') : v);
    const isMono = ff && mono.has(famOf(ff, ff.v));
    const ordinarySel = r.selectors.some(s => { const last = parseSelector(s).pop() || {}; return /^(p|h[1-3]|li)$/.test(last.tag || '') || (last.classes || []).some(c => pageRe.test(c)); });
    for (const d of r.decls) {
      const v = resolveVars(d.value, vars);
      if ((d.prop === 'font-family' || d.prop === 'font') && ordinarySel && r.type === 'rule') { const fam = famOf(d, v); if (mono.has(fam) || monoRe.test(fam)) rep.add('type.mono-text', d.file, d.line, `Monospace "${fam}" in \`${sels}\` (ordinary text). Use the sans; mono belongs in code blocks only.`); }
      if (d.prop === 'font-family' || d.prop === 'font') for (const fam of v.split(',')) { const name = fam.trim().replace(/^["']|["']$/g, '').toLowerCase(); if (banned.has(name)) rep.add('type.banned-font', d.file, d.line, `Banned font "${fam.trim()}" in \`${sels || '@font-face'}\`.`); }
      if (r.type !== 'rule') continue;
      if (d.prop === 'letter-spacing') { const m = v.match(/^(-?[\d.]+)em$/); if (m && +m[1] < L.letterSpacingMinEm - 1e-9) rep.add('type.letter-spacing', d.file, d.line, `letter-spacing ${m[1]}em < ${L.letterSpacingMinEm}em in \`${sels}\`.`); }
      if (d.prop === 'font-weight' && headingSel) { const w = { bold: 700, bolder: 700 }[v] ?? parseFloat(v); if (w > L.headingWeightMax) rep.add('type.heading-weight', d.file, d.line, `font-weight ${v} > ${L.headingWeightMax} in heading rule \`${sels}\`.`); }
      if (d.prop === 'opacity' && textSel && parseFloat(v) < 1) rep.add('type.opacity', d.file, d.line, `opacity ${v} on text rule \`${sels}\`.`);
      if (d.prop === 'text-transform' && /uppercase/i.test(v) && !isMono) rep.add('type.uppercase', d.file, d.line, `text-transform: uppercase in \`${sels}\` (not a mono label).`);
      if (d.prop === 'font-family' && (rules.fonts || {}).noSerif && !d.prop.startsWith('--') && serif.has(firstFamily(v)) && !r.selectors.some(s => mathRe.test(s))) rep.add('type.serif', d.file, d.line, `Serif "${firstFamily(v)}" in \`${sels}\`. Slides use the sans.`);
      for (const tok of d.value.match(COLOR_TOKEN) || []) {
        const c = parseColor(tok); if (!c) continue;
        const nb = nearestBanned(c, rules);
        if (nb) rep.add('palette.banned', d.file, d.line, `${tok} is CIEDE2000 ${nb.d.toFixed(1)} from banned ${nb.hex}${nb.why ? ' (' + nb.why + ')' : ''}.`);
        else if (allowed.length && !allowed.some(a => de2000(a, c) < ((rules.palette || {}).allowedDeltaE ?? 2))) rep.add('palette.off-palette', d.file, d.line, `${tok} is not in the project palette.`, 'warn');
      }
    }
  }
}
function headmatterChecks(deck, file, rules, rep) {
  const banned = new Set((rules.bannedFonts || []).map(f => f.toLowerCase()));
  for (const { t, n } of deck.head._raw || []) {
    const m = t.match(/^\s+(sans|serif|mono|local)\s*:\s*(.*)$/);
    if (m) for (const fam of m[2].split(',')) if (banned.has(fam.trim().replace(/^["']|["']$/g, '').toLowerCase())) rep.add('type.banned-font', file, n, `Banned font "${fam.trim()}" in headmatter fonts.`);
  }
  const allowed = ((rules.palette || {}).allowed || []).map(parseColor).filter(Boolean);
  // Colours in SVG attributes and inline styles.
  deck.lines.forEach((ln, i) => {
    for (const m of ln.matchAll(/\b(?:fill|stroke|stop-color|color|flood-color|background)\s*[=:]\s*["']?(#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\))/g)) {
      const c = parseColor(m[1]); if (!c) continue;
      const nb = nearestBanned(c, rules);
      if (nb) rep.add('palette.banned', file, i + 1, `${m[1]} is CIEDE2000 ${nb.d.toFixed(1)} from banned ${nb.hex}.`);
      else if (allowed.length && !allowed.some(a => de2000(a, c) < ((rules.palette || {}).allowedDeltaE ?? 2))) rep.add('palette.off-palette', file, i + 1, `${m[1]} is not in the project palette.`, 'warn');
    }
  });
}

// Rendered PNG checks (after `slidev export --format png`).
function lintPngs(dir, deckFile, slideCount, rules, rep) {
  const pngs = fs.readdirSync(dir).filter(f => /^\d+\.png$/.test(f)).sort((a, b) => parseInt(a) - parseInt(b));
  if (slideCount && pngs.length !== slideCount) rep.add('render.count', path.join(dir, '.'), 0, `${pngs.length} PNGs for ${slideCount} slides.`, 'warn');
  // Rendered pixels: only tight matches (ΔE < renderDeltaE) over a solid 2x2 patch count, so
  // anti-aliased edges of other colours do not trigger it.
  const banned = bannedList(rules), lim = (rules.palette || {}).renderDeltaE ?? 5, cache = new Map();
  for (const f of pngs) {
    const fp = path.join(dir, f), img = readPng(fp), step = 3;
    const isBanned = (x, y) => {
      const o = (y * img.w + x) * 4, k = img.data[o] << 16 | img.data[o + 1] << 8 | img.data[o + 2];
      let b = cache.get(k);
      if (b === undefined) { const c = { r: img.data[o], g: img.data[o + 1], b: img.data[o + 2] }; b = banned.some(z => de2000(c, z.c) < lim); cache.set(k, b); }
      return b;
    };
    const counts = new Map(); let total = 0, hit = 0, x0 = 1e9, x1 = -1, y0 = 1e9, y1 = -1;
    for (let y = 0; y < img.h - 1; y += step) for (let x = 0; x < img.w - 1; x += step) {
      const o = (y * img.w + x) * 4, k = img.data[o] << 16 | img.data[o + 1] << 8 | img.data[o + 2];
      counts.set(k, (counts.get(k) || 0) + 1); total++;
      if (banned.length && isBanned(x, y) && isBanned(x + 1, y) && isBanned(x, y + 1) && isBanned(x + 1, y + 1)) {
        hit++; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y);
      }
    }
    let bgK = 0, bgN = 0; for (const [k, n] of counts) if (n > bgN) { bgN = n; bgK = k; }
    const bg = { r: bgK >> 16, g: (bgK >> 8) & 255, b: bgK & 255 };
    let near = 0; for (const [k, n] of counts) { const c = { r: k >> 16, g: (k >> 8) & 255, b: k & 255 }; if (Math.abs(c.r - bg.r) + Math.abs(c.g - bg.g) + Math.abs(c.b - bg.b) < 12) near += n; }
    if (near / total > 0.995) rep.add('render.blank', fp, 0, `Slide ${parseInt(f)} is ${(100 * near / total).toFixed(1)}% one colour (${hex(bg)}). Rendering probably failed.`);
    let edge = 0, edgeN = 0; const m = 6;
    for (let y = 0; y < img.h; y++) for (let x = 0; x < img.w; x++) {
      if (y >= m && y < img.h - m && x >= m && x < img.w - m) { x = img.w - m - 1; continue; }
      const o = (y * img.w + x) * 4; edgeN++;
      if (Math.abs(img.data[o] - bg.r) + Math.abs(img.data[o + 1] - bg.g) + Math.abs(img.data[o + 2] - bg.b) > 90) edge++;
    }
    if (edge / edgeN > 0.01) rep.add('render.edge', fp, 0, `Slide ${parseInt(f)}: ${(100 * edge / edgeN).toFixed(1)}% of the outer ${m}px frame is ink. Something touches or overflows the edge.`, 'warn');
    const pct = (v, n) => Math.round(100 * v / n);
    if (hit >= 8) rep.add('render.banned-colour', fp, 0, `Slide ${parseInt(f)}: about ${hit * step * step} px in a banned colour inside x ${pct(x0, img.w)}–${pct(x1, img.w)}%, y ${pct(y0, img.h)}–${pct(y1, img.h)}% of the slide (logo?).`, 'warn');
  }
  return pngs.map(f => path.join(dir, f));
}

// ---------------------------------------------------------------- targets
// Rulebooks hold BAD examples on purpose, so they are never linted (harvest.md, PLAN.md, *rules*.md, SKILL.md, ...).
const RULEBOOK = /^(readme|plan|harvest|skill|claude|agents|changelog|license|contributing|todo)\.(md|markdown)$|rules/i;
const DOC_NAME = /research|notes/i;
const rel = (cwd, f) => { const r = path.relative(cwd, f); return !r || r.startsWith('..') ? f : r; };
function isDeck(file) {
  if (!/\.(md|markdown)$/i.test(file) || !fs.existsSync(file)) return false;
  const base = path.basename(file);
  if (RULEBOOK.test(base)) return false;
  const head = fs.readFileSync(file, 'utf8').slice(0, 30000);
  if (/<!--\s*slide-guard:\s*off\s*-->/i.test(head)) return false;
  const fm = head.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (fm && /^(theme|layout)\s*:/m.test(fm[1])) return true;
  if (DOC_NAME.test(base)) return false;
  if (/slides?/i.test(base)) return true;
  const inSlidesDir = path.dirname(path.resolve(file)).split(path.sep).includes('slides');
  return inSlidesDir && (/^---\s*$/m.test(head) || /^layout\s*:/m.test(head) || /<section\b/.test(head));
}
function decksFor(file) {
  file = path.resolve(file);
  if (/\.css$/i.test(file)) {
    const dirs = [path.dirname(file)];
    if (path.basename(path.dirname(file)) === 'styles') dirs.push(path.dirname(path.dirname(file)));
    return dirs.flatMap(d => fs.existsSync(d) ? fs.readdirSync(d).filter(f => /\.md$/i.test(f)).map(f => path.join(d, f)) : []).filter(isDeck);
  }
  return isDeck(file) ? [file] : [];
}

function run(targets, opts) {
  const all = [];
  for (const t of targets) {
    const rules = loadRules(t, opts.overlay);
    const rep = new Report(rules);
    let decks = decksFor(t);
    if (!decks.length && /\.md$/i.test(t) && opts.force) decks = [path.resolve(t)];
    let info = {};
    if (decks.length) for (const d of decks) info = lintDeck(d, rules, rep, opts);
    else if (/\.css$/i.test(t)) { const sheet = parseCss(fs.readFileSync(t, 'utf8'), path.resolve(t)); const vars = {}; for (const r of sheet) for (const d of r.decls) if (d.prop.startsWith('--')) vars[d.prop] = d.value; rawCssChecks(sheet, vars, rules, rep); rep.notes.push(`${t}: no Slidev deck next to this CSS, so only declaration checks ran.`); }
    else { rep.notes.push(`${t}: not a slide deck (no theme:/layout: headmatter, not *slides*.md, not in a slides/ dir). Use --force to lint anyway.`); }
    if (opts.png && decks.length) rep.pngs = lintPngs(opts.png, decks[0], info.slides, rules, rep);
    rep.overlay = rules._overlay; rep.target = t;
    all.push(rep);
  }
  return all;
}
function format(reps, cwd = process.cwd(), max = Infinity, errorsOnly = false) {
  const out = []; let e = 0, w = 0;
  for (const rep of reps) {
    for (const n of rep.notes) out.push(n);
    const items = [...rep.items].filter(i => !errorsOnly || i.sev === 'error').sort((a, b) => (a.sev === b.sev ? 0 : a.sev === 'error' ? -1 : 1) || a.file.localeCompare(b.file) || a.line - b.line);
    for (const i of items) out.push(`${rel(cwd, i.file)}:${i.line}  ${i.sev === 'error' ? 'error' : 'warn '}  ${i.id}  ${i.msg}`);
    e += rep.errors.length; w += rep.warns.length;
  }
  const shown = out.length > max ? [...out.slice(0, max), `… ${out.length - max} more lines`] : out;
  return { text: shown.join('\n'), errors: e, warnings: w };
}

// ---------------------------------------------------------------- main
const argv = process.argv.slice(2);
if (argv.includes('--list')) { for (const [k, v] of Object.entries(RULE_DOC)) console.log(`${k.padEnd(28)} ${v}`); process.exit(0); }
if (argv.includes('--hook')) {
  // PostToolUse hook. Exit 0 with no output when the file is not a deck or the deck has no errors.
  try {
    const input = JSON.parse(fs.readFileSync(0, 'utf8') || '{}');
    const fp = input.tool_input && (input.tool_input.file_path || input.tool_input.path);
    if (!fp) process.exit(0);
    const abs = path.resolve(input.cwd || process.cwd(), fp);
    const decks = decksFor(abs);
    if (!decks.length) process.exit(0);
    const reps = run(decks, {});
    const r = format(reps, input.cwd || process.cwd(), 25, true);
    if (!r.errors) process.exit(0);
    process.stderr.write(`slide-guard: ${r.errors} error(s) in ${decks.map(d => rel(input.cwd || process.cwd(), d)).join(', ')} (plus ${r.warnings} warning(s): node ${path.join(HERE, 'lint.mjs')} <deck> shows them)\n${r.text}\nFix every error, then run ${path.join(HERE, 'check.sh')} <deck.md>, look at the PNGs and answer the checklist in ${path.join(HERE, 'SKILL.md')}.\n`);
    process.exit(2);
  } catch (e) { process.stderr.write(`slide-guard hook internal error: ${e.stack}\n`); process.exit(0); }
}
const opts = { overlay: null, png: null, json: argv.includes('--json'), force: argv.includes('--force') };
const targets = [];
for (let i = 0; i < argv.length; i++) {
  if (argv[i] === '--overlay') opts.overlay = path.resolve(argv[++i]);
  else if (argv[i] === '--png') opts.png = path.resolve(argv[++i]);
  else if (!argv[i].startsWith('--')) targets.push(argv[i]);
}
if (!targets.length) { console.error('usage: node lint.mjs <deck.md|style.css> [...] [--overlay f.json] [--png dir] [--json] [--force] | --hook | --list'); process.exit(2); }
const reps = run(targets, opts);
if (opts.json) console.log(JSON.stringify(reps.map(r => ({ target: r.target, overlay: r.overlay, items: r.items, notes: r.notes, pngs: r.pngs })), null, 1));
else {
  const r = format(reps);
  if (r.text) console.log(r.text);
  const ov = reps.map(x => x.overlay).filter(Boolean);
  console.log(`slide-guard: ${r.errors} error(s), ${r.warnings} warning(s)${ov.length ? ` (overlay ${[...new Set(ov)].join(', ')})` : ''}`);
}
process.exit(reps.some(r => r.errors.length) ? 1 : 0);
