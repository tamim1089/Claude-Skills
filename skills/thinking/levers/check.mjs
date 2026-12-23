// Checks the levers skill and runs made with it.
//   node check.mjs levers               120 levers in order, rules of 8 words or fewer, example and source present
//   node check.mjs orchestrator         six stages in order, divergence quotas stated as numbers
//   node check.mjs refs                 every lever number in the orchestrator tables exists; rows name 2 or more
//   node check.mjs selftest             broken copies of the skill are rejected
//   node check.mjs example <RESULTS.md> worked-example numbers appear in the measurement file
//   node check.mjs run <run.md>         a report made with the orchestrator follows its rules
// Prints a VERIFIED line and exits 0 only when every assertion passes.
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const LEVER_COUNT = 120;
const SKILL = readFileSync(join(here, 'SKILL.md'), 'utf8');

// Lines outside fenced code blocks.
function prose(text) {
  const out = [];
  let fence = null;
  for (const line of text.split('\n')) {
    const m = /^ {0,3}(`{3,}|~{3,})/.exec(line);
    if (m) { if (!fence) fence = m[1]; else if (m[1][0] === fence[0] && m[1].length >= fence.length) fence = null; continue; }
    if (!fence) out.push(line);
  }
  return out;
}
const cells = row => row.split('|').slice(1, -1).map(c => c.trim());
const words = s => s.split(/\s+/).filter(Boolean).length;
const nums = s => (s.match(/\b\d+\b/g) || []).map(Number);

function checkLevers(text) {
  const errs = [];
  const rows = prose(text).filter(l => /^\| \d+ \|/.test(l)).map(cells);
  const ids = rows.map(r => Number(r[0]));
  if (rows.length !== LEVER_COUNT) errs.push(`expected ${LEVER_COUNT} lever rows, found ${rows.length}`);
  ids.forEach((n, i) => { if (n !== i + 1) errs.push(`row ${i + 1} is numbered ${n}`); });
  for (const r of rows) {
    if (r.length !== 5) { errs.push(`lever ${r[0]} has ${r.length} columns`); continue; }
    if (words(r[2]) > 8) errs.push(`lever ${r[0]} rule has ${words(r[2])} words: "${r[2]}"`);
    if (!r[1]) errs.push(`lever ${r[0]} has no name`);
    if (!r[3]) errs.push(`lever ${r[0]} has no example`);
    if (!r[4]) errs.push(`lever ${r[0]} has no source`);
  }
  return errs;
}

function orchestratorSection(text) {
  const a = text.indexOf('\n## Orchestrator');
  if (a < 0) return null;
  const b = text.indexOf('\n## ', a + 5);
  return text.slice(a, b < 0 ? undefined : b);
}

const STAGES = ['### 1. Frame', '### 2. Fingerprint', '### 3. Diverge', '### 4. Converge', '### 5. Prove', '### 6. Report'];
const QUOTAS = ['at least 3 of the 5 generators', 'at least 8 candidates', 'at least 2 of them from fields far', 'at least 4 fields'];
const GENERATORS = ['`fingerprint`', '`move`', '`lens:<field>`', '`combo`', '`random`'];

function checkOrchestrator(text) {
  const sec = orchestratorSection(text);
  if (!sec) return ['no "## Orchestrator" section'];
  const errs = [];
  let at = -1;
  for (const s of STAGES) {
    const i = sec.indexOf('\n' + s);
    if (i < 0) errs.push(`missing stage "${s}"`);
    else if (i < at) errs.push(`stage "${s}" is out of order`);
    else at = i;
  }
  for (const q of QUOTAS) if (!sec.includes(q)) errs.push(`quota not stated: "${q}"`);
  for (const g of GENERATORS) if (!sec.includes(g)) errs.push(`generator tag not named: ${g}`);
  return errs;
}

// Tables inside the orchestrator: returns { header, rows } for each.
function tables(sec) {
  const out = [];
  let cur = null;
  for (const line of prose(sec)) {
    if (/^\|/.test(line)) {
      if (!cur) { cur = { header: cells(line), rows: [] }; out.push(cur); }
      else if (!/^\|\s*-/.test(line)) cur.rows.push(cells(line));
    } else cur = null;
  }
  return out;
}

function checkRefs(text) {
  const sec = orchestratorSection(text);
  if (!sec) return ['no "## Orchestrator" section'];
  const errs = [];
  const tbs = tables(sec);
  const lensT = tbs.find(t => t.header[0] === 'Field');
  const moveT = tbs.find(t => t.header[0] === 'Move');
  const probeT = tbs.find(t => t.header[0] === 'Probe');
  if (!probeT) errs.push('no fingerprint table');
  if (!moveT) errs.push('no six-moves table');
  if (!lensT) errs.push('no lens table');
  if (moveT && moveT.rows.length !== 6) errs.push(`six-moves table has ${moveT.rows.length} rows`);
  if (lensT && lensT.rows.length < 14) errs.push(`lens table has ${lensT.rows.length} fields, needs 14`);
  for (const t of [probeT, moveT, lensT].filter(Boolean)) {
    for (const r of t.rows) {
      const ls = nums(r[r.length - 1]);
      if (ls.length < 2) errs.push(`row "${r[0]}" names ${ls.length} lever(s)`);
      for (const n of ls) if (n < 1 || n > LEVER_COUNT) errs.push(`row "${r[0]}" names lever ${n}, which does not exist`);
    }
  }
  for (const m of sec.matchAll(/\b(\d+) \+ (\d+)\b/g)) {
    for (const n of [Number(m[1]), Number(m[2])]) if (n < 1 || n > LEVER_COUNT) errs.push(`combination names lever ${n}`);
  }
  return errs;
}

function checkExample(text, results) {
  const sec = orchestratorSection(text) || '';
  const a = sec.indexOf('### Worked example');
  if (a < 0) return ['no worked example'];
  const ex = sec.slice(a);
  const errs = [];
  for (const [label, re] of [['full solve time', /(\d+\.\d+) s per question/], ['lookup time', /(\d+\.\d+) us per question/], ['error', /error (\d+(?:\.\d+)?e-\d+)/]]) {
    const m = re.exec(ex);
    if (!m) { errs.push(`worked example gives no ${label}`); continue; }
    if (!results.includes(m[1])) errs.push(`worked example ${label} ${m[1]} is not in the measurement file`);
  }
  return errs;
}

function checkRun(run) {
  const errs = [];
  const lines = run.split("\n"); // the template puts the report in a code block, so read every line
  const need = ['Job:', 'Cost now:', 'Ideal result:', 'Fingerprint yes:', 'Picked:', 'Limit:'];
  for (const k of need) if (!lines.some(l => l.trim().startsWith(k))) errs.push(`run has no "${k}" line`);
  const cost = lines.find(l => l.trim().startsWith('Cost now:')) || '';
  if (!/\d/.test(cost)) errs.push('"Cost now:" has no number');
  const rows = lines.filter(l => /^\|\s*\d+\s*\|/.test(l)).map(cells);
  if (rows.length < 8) errs.push(`run has ${rows.length} candidates, needs 8`);
  const kinds = new Set(), lenses = new Set();
  for (const r of rows) {
    if (r.length < 7) { errs.push(`candidate ${r[0]} has ${r.length} columns, needs 7`); continue; }
    const g = r[2].replace(/`/g, '').trim();
    const kind = g.startsWith('lens:') ? 'lens' : g;
    if (!['fingerprint', 'move', 'lens', 'combo', 'random'].includes(kind)) errs.push(`candidate ${r[0]} has unknown generator "${g}"`);
    kinds.add(kind);
    if (kind === 'lens') lenses.add(g.slice(5).trim().toLowerCase());
    const ls = nums(r[3]);
    if (!ls.length && !/\bnew:\s*\S/.test(r[3])) errs.push(`candidate ${r[0]} names no lever and no "new: <name>"`);
    for (const n of ls) if (n < 1 || n > LEVER_COUNT) errs.push(`candidate ${r[0]} names lever ${n}`);
  }
  if (kinds.size < 3) errs.push(`run uses ${kinds.size} generator kinds, needs 3`);
  if (lenses.size < 2) errs.push(`run uses ${lenses.size} lens fields, needs 2`);
  return errs;
}

function report(errs, ok) {
  if (errs.length) { for (const e of errs) console.log('FAIL ' + e); process.exit(1); }
  console.log(ok);
}

const [mode, arg] = process.argv.slice(2);
if (mode === 'levers') report(checkLevers(SKILL), `LEVERS VERIFIED ${LEVER_COUNT}`);
else if (mode === 'orchestrator') report(checkOrchestrator(SKILL), 'ORCHESTRATOR VERIFIED');
else if (mode === 'refs') report(checkRefs(SKILL), 'REFS VERIFIED');
else if (mode === 'example') report(checkExample(SKILL, readFileSync(arg, 'utf8')), 'EXAMPLE VERIFIED');
else if (mode === 'run') report(checkRun(readFileSync(arg, 'utf8')), 'RUN VERIFIED');
else if (mode === 'selftest') {
  // Each broken copy must be rejected by the check that guards it; the real skill must pass all of them.
  const base = [...checkLevers(SKILL), ...checkOrchestrator(SKILL), ...checkRefs(SKILL)];
  if (base.length) report(base.map(e => 'real skill fails: ' + e), '');
  const broken = [
    ['9-word rule', SKILL.replace('| Save the formula that draws the world. |', '| Save the one formula that draws the whole world. |'), checkLevers],
    ['lever 121', SKILL.replace('| 110, 111, 112, 113, 120 |', '| 110, 111, 112, 113, 121 |'), checkRefs],
    ['lever 140', SKILL.replace('| 51, 22 |', '| 51, 140 |'), checkRefs],
    ['missing stage', SKILL.replace('### 4. Converge', '### Converge'), checkOrchestrator],
    ['missing lever row', SKILL.replace(/^\| 50 \|.*\n/m, ''), checkLevers],
  ];
  const errs = [];
  let rejected = 0;
  for (const [name, text, fn] of broken) {
    if (text === SKILL) { errs.push(`broken copy "${name}" did not change the text`); continue; }
    if (fn(text).length) rejected++; else errs.push(`broken copy "${name}" was accepted`);
  }
  report(errs, `SELFTEST VERIFIED ${rejected} of ${broken.length} broken copies rejected`);
} else { console.log('usage: node check.mjs levers|orchestrator|refs|selftest|example <file>|run <file>'); process.exit(2); }
