import React from 'react';
import { AbsoluteFill, Composition, Easing, Freeze, Sequence, continueRender, delayRender, interpolate, registerRoot, staticFile, useCurrentFrame } from 'remotion';
import { Art, At, Bubble, C, Cursor, Desert, Hand, Note, Phone, Seller, Stall, Sweep, Tourist, Wave, Word, clamp, ease, sans, serif, usePop } from './parts';
import tl from './tl.json';
import box from '../public/box.json';

const b = box as any;
const wait = delayRender('font');
Promise.all(['latin', 'arabic'].map((n) => new FontFace('Readex', `url(${staticFile(`readex-${n}.woff2`)})`, { weight: '300 700', ...(n === 'arabic' ? { unicodeRange: 'U+0600-06FF, U+0750-077F, U+FB50-FDFF, U+FE70-FEFC' } : {}) }).load().then((f) => (document.fonts as any).add(f)))).then(() => continueRender(wait));

const Bg: React.FC<{ c: string; glow?: string }> = ({ c, glow = '#ffffff55' }) => <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 45%, ${glow}, transparent 60%), ${c}` }} />;
// Where a point on the app screen lands in the frame, for a phone centred at px, py.
const on = (p: number[], px: number, py: number, k: number) => [px + (p[0] - 195) * k, py + (p[1] - 422) * k];

const freezeBubbles: [string, number, number, number, number, string, string][] = [
  ['How much?', 1500, 330, 62, 92, '#fff', C.ink], ['Can I taste it?', 420, 300, 58, 108, C.ink, '#fff'], ['Is it sweet?', 1250, 190, 54, 120, C.gold, C.ink],
  ['Do you have change?', 520, 560, 58, 130, '#fff', C.ink], ['Combien ça coûte ?', 1420, 560, 60, 138, '#2b6cff', '#fff'], ['Any discount?', 760, 170, 56, 145, '#fff', C.ink],
  ['I have a nut allergy', 1330, 760, 62, 151, C.ink, '#fff'], ['Wie viel kostet das?', 480, 800, 58, 157, C.gold, C.ink], ['Where is it from?', 960, 900, 62, 162, '#fff', C.ink],
  ['¿Cuánto cuesta?', 980, 380, 64, 167, '#0c8a50', '#fff'], ['How much?', 1650, 930, 70, 171, '#fff', C.ink], ['How much?', 300, 130, 74, 174, '#2b6cff', '#fff'], ['HOW MUCH?', 960, 640, 120, 178, C.ink, '#fff']
];

const Freezes = () => {
  const f = useCurrentFrame(); const pop = usePop();
  const drop = pop(40, 9, 120); const squash = interpolate(f, [47, 51, 58], [0, 0.22, 0], clamp);
  const zoom = ease(f, 100, 182, 1, 1.5); const walk = ease(f, 52, 92, 2150, 1600, Easing.out(Easing.quad));
  return <AbsoluteFill style={{ transform: `scale(${zoom}) rotate(${ease(f, 120, 182, 0, -2)}deg)`, transformOrigin: '50% 42%' }}>
    <Desert up={pop(0, 14, 90)} sun={pop(6, 13, 70)} pan={f / 60} />
    <div style={{ position: 'absolute', left: 460, top: 250 + (1 - pop(10, 12, 110)) * 900 }}>
      <Stall open={pop(22, 8, 130)}><div style={{ position: 'absolute', left: 0, top: -200, width: 1000, height: 730, overflow: 'hidden' }}><div style={{ position: 'absolute', left: 310, top: 328 + (1 - pop(28, 12)) * 420 }}><Seller mood={f > 104 ? 'freeze' : f > 70 ? 'ok' : 'happy'} look={f > 70 ? 1 : 0} /></div></div></Stall>
      <div style={{ position: 'absolute', left: 690, top: 320 - (1 - drop) * 900, transform: `scale(${1 + squash}, ${1 - squash})`, transformOrigin: '50% 90%' }}><Art n="pineapple" w={230} /></div>
      <div style={{ position: 'absolute', left: 90, top: 372 - (1 - pop(46, 9, 120)) * 900 }}><Art n="honey" w={170} /></div>
    </div>
    <At x={walk} y={810} s={1.12}><Tourist walk={f < 92 ? f : 0} talk={f > 88} flip /></At>
    {freezeBubbles.map(([text, x, y, size, at, bg, color], i) => f < at ? null : <At key={i} x={960 + (x - 960) / zoom + Math.sin(f * 0.1 + i) * 5} y={450 + (y - 450) / zoom + Math.cos(f * 0.12 + i) * 5} s={pop(at, 10, 220) / zoom} r={Math.sin(i * 2.3) * 7}><Bubble text={text} size={size} bg={bg} color={color} tail={i % 2 ? 'left' : 'right'} /></At>)}
  </AbsoluteFill>;
};

const Slam = () => {
  const f = useCurrentFrame(); const pop = usePop(); const p = pop(8, 13, 90, 0.9);
  const tap = on(b['p-photo'], 960, 540, 1.04);
  return <AbsoluteFill><Bg c={C.clay} glow="#ffb34788" />
    <svg width="1920" height="1080" style={{ position: 'absolute' }}><g transform={`translate(960 540) rotate(${f * 0.5})`}>{Array.from({ length: 28 }, (_, i) => { const g = ease(f, 8, 30, 0, 1, Easing.out(Easing.cubic)); return <rect key={i} x={-7} y={-1200 * g} width={14} height={Math.max(0, 520 * g * (1 - ease(f, 18, 40, 0, 1)))} rx={7} fill="#fff" transform={`rotate(${i * 12.86})`} />; })}</g></svg>
    {freezeBubbles.slice(0, 11).map(([text, x, y, size, , bg, color], i) => { const q = ease(f, i * 0.7, 13 + i * 0.7, 0, 1, Easing.in(Easing.cubic)); return q < 1 ? <At key={i} x={x + (960 - x) * q} y={y + (540 - y) * q} s={1 - q * 0.95} r={q * 160}><Bubble text={text} size={size} bg={bg} color={color} tail="none" /></At> : null; })}
    <div style={{ position: 'absolute', right: 1250, top: 400 }}><Word text="Lux" at={20} size={290} color="#fff" /></div><div style={{ position: 'absolute', left: 1250, top: 400 }}><Word text="Liwa" at={25} size={290} color="#fff" /></div>
    <At x={960} y={540 + (1 - p) * 900} s={(0.4 + p * 0.6)}><Phone k={1.04} ry={(1 - p) * 540 + Math.sin(f * 0.05) * 7} rx={(1 - p) * 30} screens={[{ src: 'p-photo', at: 0 }]} /></At>
    {f > 44 && <Hand x={ease(f, 44, 62, 1500, tap[0], Easing.out(Easing.cubic))} y={ease(f, 44, 62, 1300, tap[1], Easing.out(Easing.cubic))} taps={[72]} />}
  </AbsoluteFill>;
};

const Table: React.FC<{ x?: number; w?: number; n?: string; scale?: number }> = ({ x = 50, w = 500, n = 'pineapple' }) => <AbsoluteFill style={{ background: 'linear-gradient(#ffb347,#ffdc8c)' }}>
  <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: '27%', background: '#c4521f', borderTop: '14px solid #8f3712' }} />
  <div style={{ position: 'absolute', left: `${x}%`, bottom: '18%', width: w * 0.8, height: 36, marginLeft: -w * 0.4, borderRadius: '50%', background: '#0003' }} />
  <div style={{ position: 'absolute', left: `${x}%`, bottom: '17%', marginLeft: -w / 2 }}><Art n={n} w={w} style={{ filter: 'none' }} /></div>
</AbsoluteFill>;

const Photo = () => {
  const f = useCurrentFrame(); const pop = usePop();
  const x = f < 70 ? 960 + (1 - pop(4, 14, 90)) * 1300 : ease(f, 74, 98, 960, 560); const k = 1.06; const lock = pop(34, 10, 190); const made = on(b['p-check'], 560, 540, k);
  const flash = interpolate(f, [60, 62, 74], [0, 1, 0], clamp);
  return <AbsoluteFill><div style={{ position: 'absolute', inset: 0, transform: `scale(${ease(f, 0, 60, 1, 1.08)})`, filter: `blur(${ease(f, 70, 90, 0, 14)}px)` }}><Table w={640} /></div>
    <At x={x} y={540} r={(1 - pop(4, 14, 90)) * 14 + ease(f, 74, 98, 0, -4)}><Phone k={k} ry={ease(f, 74, 98, 0, 14)} screens={[{ src: 'p-check', at: 64 }]} over={<AbsoluteFill style={{ background: '#fff', opacity: flash }} />}>
      <Table w={400} />
      <svg width="100%" height="100%" viewBox="0 0 390 844" style={{ position: 'absolute' }}><g transform={`translate(195 500) scale(${1.5 - lock * 0.5})`} stroke={lock > 0.6 ? '#fff' : '#fff9'} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round">{[0, 90, 180, 270].map((r) => <path key={r} d="M-165 -120 V-165 H-120" transform={`rotate(${r})`} />)}</g><rect y={714} width={390} height={130} fill="#0a0a0a" /><circle cx={195} cy={776} r={40} fill="none" stroke="#fff" strokeWidth={5} /><circle cx={195} cy={776} r={interpolate(f, [54, 58, 62], [32, 25, 32], clamp)} fill="#fff" /></svg>
    </Phone></At>
    <div style={{ position: 'absolute', left: 930, top: 250 }}><Word text="Pineapple" at={84} size={188} /></div>
    <div style={{ position: 'absolute', left: 936, top: 470, font: `600 150px/1.2 ${serif}`, color: C.ink, transform: `scale(${pop(98)})`, transformOrigin: '0 50%' }}>أناناس</div>
    <At x={1120} y={745} s={pop(112, 8, 200)} r={-6}><div style={{ background: C.ink, color: '#fff', font: `600 84px/1 ${serif}`, padding: '30px 46px', borderRadius: 30 }}>AED 15</div></At>
    {f < 78 && f > 34 && <Hand x={ease(f, 34, 52, 1500, 960, Easing.out(Easing.cubic)) + ease(f, 66, 78, 0, 900)} y={ease(f, 34, 52, 1350, 540 + (776 - 422) * k, Easing.out(Easing.cubic)) + ease(f, 66, 78, 0, 500)} taps={[59]} r={-24} />}
    {f > 122 && <Hand x={ease(f, 122, 140, 1300, made[0] + 60, Easing.out(Easing.cubic))} y={ease(f, 122, 140, 1400, made[1], Easing.out(Easing.cubic))} taps={[148]} />}
  </AbsoluteFill>;
};

const panels = [{ n: 'pineapple', word: 'Taste it.', bg: '#ffc61a', ink: C.ink, at: 0, why: 'p' }, { n: 'shoe', word: 'Fit it.', bg: '#2b6cff', ink: '#fff', at: 54, why: 'shoe' }, { n: 'honey', word: 'Trust it.', bg: '#0c8a50', ink: '#fff', at: 112, why: 'honey' }];
const Ways = () => {
  const f = useCurrentFrame(); const pop = usePop();
  const g = panels.map((p, i) => i === 0 ? 1 : pop(p.at, 15, 120)); const sum = g[0] + g[1] + g[2]; let left = 0; const up = 186;
  return <AbsoluteFill style={{ background: C.ink, overflow: 'hidden' }}>{panels.map((p, i) => {
    const w = 1920 * g[i] / sum; const x = left; left += w; const c = x + w / 2; const l = f - p.at; if (w < 2) return null;
    const s = interpolate(w, [640, 960, 1920], [0.82, 1, 1.35], clamp); const rise = pop(up + i * 7, 13, 110); const out = ease(f, up - 6, up + 10, 0, 1); const tap = up + 34 + i * 20;
    const at = on(b[`${p.why}-way`], w / 2, 560, 0.98);
    const bite = i === 0 && l > 34;
    return <div key={p.n} style={{ position: 'absolute', left: x, top: 0, width: w + 1, height: 1080, background: `radial-gradient(circle at 50% 38%, #ffffff66, transparent 58%), ${p.bg}`, overflow: 'hidden' }}>
      <At x={w / 2} y={420 - out * 120} s={s * pop(p.at + 4, 10, 150) * (1 - out)} r={Math.sin(f * 0.07 + i) * 4 - (i === 1 ? 4 : 0)}>
        <div style={{ position: 'relative', width: 560, height: 560 }}>
          <Art n={p.n} w={560} style={bite ? { WebkitMaskImage: 'radial-gradient(circle 92px at 88% 58%, transparent 97%, #000 100%)', maskImage: 'radial-gradient(circle 92px at 88% 58%, transparent 97%, #000 100%)' } : {}} />
          {bite && Array.from({ length: 9 }, (_, d) => { const q = interpolate(l, [34, 58], [0, 1], clamp); const a = -1.6 + d * 0.36; return <div key={d} style={{ position: 'absolute', left: 490 + Math.cos(a) * 250 * q, top: 320 + Math.sin(a) * 250 * q + q * q * 190, width: 26 - d % 3 * 6, height: 26 - d % 3 * 6, borderRadius: 99, background: '#fff6b8', opacity: 1 - q }} />; })}
          {i === 1 && l > 12 && <><div style={{ position: 'absolute', left: -60 + (1 - pop(p.at + 14, 12)) * -700, top: 470, width: 690 * pop(p.at + 14, 14), height: 86, background: '#ffc61a', borderRadius: 16, boxShadow: '0 16px 26px #0003', overflow: 'hidden' }}>{Array.from({ length: 24 }, (_, k) => <div key={k} style={{ position: 'absolute', left: 18 + k * 29, top: 0, width: 5, height: k % 4 ? 26 : 48, background: C.ink }} />)}</div>
            <At x={500} y={90} s={pop(p.at + 20, 9, 190)}><div style={{ width: 170, height: 130, overflow: 'hidden', background: '#fff', borderRadius: 34, color: C.ink, font: `700 84px/130px ${serif}`, textAlign: 'center' }}><div style={{ transform: `translateY(${-130 * 4 * ease(l, 22, 46, 0, 1, Easing.out(Easing.back(1.3)))}px)` }}>{[38, 39, 40, 41, 42].map((v) => <div key={v}>{v}</div>)}</div></div></At></>}
          {i === 2 && l > 12 && (() => { const mx = 290 + Math.sin(l * 0.085) * 130, my = 300 + Math.cos(l * 0.06) * 70; return <svg width={560} height={560} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }}><g transform={`translate(${mx} ${my}) scale(${pop(p.at + 12, 10)})`}><defs><clipPath id="lens"><circle r={112} /></clipPath></defs><g clipPath="url(#lens)"><rect x={-120} y={-120} width={240} height={240} fill="#0c8a50" /><image href={staticFile('honey.svg')} x={-mx * 1.6} y={-my * 1.6} width={896} height={896} /></g><circle r={112} fill="#ffffff22" stroke={C.ink} strokeWidth={20} /><path d="M82 82 L178 178" stroke={C.ink} strokeWidth={34} strokeLinecap="round" /></g></svg>; })()}
        </div>
      </At>
      {i === 0 && l > 12 && l < 58 && <Hand x={w / 2 + 560 * 0.5 * s + ease(l, 12, 30, 700, 0, Easing.out(Easing.cubic)) + ease(l, 38, 56, 0, 800, Easing.in(Easing.quad))} y={470 + ease(l, 12, 30, 600, 0, Easing.out(Easing.cubic)) + ease(l, 38, 56, 0, 300)} r={-62} w={380} taps={[34]} />}
      <div style={{ position: 'absolute', left: 0, width: w, top: 780, display: 'flex', justifyContent: 'center', opacity: 1 - out }}><div style={{ transform: `scale(${s})` }}><Word text={p.word} at={p.at + 8} size={150} color={p.ink} /></div></div>
      <At x={w / 2} y={560 + (1 - rise) * 1100}><Phone k={0.98} ry={[9, 4, -9][i] * rise} screens={[{ src: `${p.why}-way`, at: 0 }, { src: `${p.why}-why`, at: tap + 2, cut: true }]} /></At>
      <At x={w / 2 + (i === 1 ? -225 : 225)} y={190} s={pop(up + 20 + i * 7, 9, 160)} r={Math.sin(f * 0.1 + i) * 8}><Art n={p.n} w={210} /></At>
      {f > up + 14 + i * 20 && f < tap + 26 && <Hand x={at[0] + 70 + ease(f, up + 14 + i * 20, tap - 5, 420, 0, Easing.out(Easing.cubic)) + ease(f, tap + 7, tap + 24, 0, 500)} y={at[1] + 8 + ease(f, up + 14 + i * 20, tap - 5, 900, 0, Easing.out(Easing.cubic)) + ease(f, tap + 7, tap + 24, 0, 900)} w={260} taps={[tap]} />}
    </div>;
  })}</AbsoluteFill>;
};

const Practice = () => {
  const f = useCurrentFrame(); const pop = usePop(); const list = (b['p-list'] as string[][]).slice(1, 5); const hear = on(b['p-words'], 960, 540, 1.06); const send = on(b['p-ask'], 1080, 540, 1.06);
  const px = ease(f, 92, 112, 960, 1080); const spots = [[360, 290, -7], [1560, 310, 6], [370, 760, 5], [1550, 780, -5]];
  return <AbsoluteFill><Bg c={C.gold} glow="#ffffff77" />
    {list.map(([en, ar], i) => { const at = 30 + i * 13; const q = ease(f, 90 + i * 2, 102 + i * 2, 0, 1, Easing.in(Easing.cubic)); const p = pop(at, 12, 130); const [x, y, r] = spots[i]; return f < at ? null : <At key={en} x={960 + (x - 960) * p + (x < 960 ? -900 : 900) * q} y={540 + (y - 540) * p + Math.sin(f * 0.09 + i * 2) * 8} s={p} r={r * p}><div style={{ background: '#fff', borderRadius: 44, padding: '34px 54px', boxShadow: '0 34px 60px #7a3b0d44', textAlign: 'center', whiteSpace: 'nowrap', color: C.ink, font: `600 ${en.length > 9 ? 64 : 84}px/1.2 ${serif}` }}>{en}<div style={{ font: `500 70px/1.35 ${serif}` }}>{ar}</div><div style={{ display: 'flex', justifyContent: 'center' }}><Wave h={56} on={interpolate(f, [at + 4, at + 10, at + 34], [0, 1, 0], clamp)} /></div></div></At>; })}
    {f > 100 && <><At x={330} y={800 + (1 - pop(102, 13)) * 800} s={1.15}><Tourist talk={f > 112 && f < 140} /></At><At x={470} y={280} s={pop(112, 10, 190)} r={-3}><Bubble text="I have a nut allergy. Is it safe?" width={420} size={54} /></At></>}
    <At x={px} y={540 + (1 - pop(0, 14, 110)) * 1000}><Phone k={1.06} ry={ease(f, 0, 90, -24, 18) * (f < 92 ? 1 : ease(f, 92, 112, 1, -0.5))} rx={4} screens={[{ src: 'p-words', at: 0 }, { src: 'p-ask', at: 96 }, { src: 'p-coach', at: 154 }]} /></At>
    {f > 8 && f < 50 && <Hand x={hear[0] + ease(f, 8, 22, 500, 0, Easing.out(Easing.cubic)) + ease(f, 34, 50, 0, 600)} y={hear[1] + ease(f, 8, 22, 900, 0, Easing.out(Easing.cubic)) + ease(f, 34, 50, 0, 800)} taps={[27]} />}
    {f > 126 && f < 172 && <Hand x={send[0] + ease(f, 126, 142, 400, 0, Easing.out(Easing.cubic)) + ease(f, 154, 172, 0, 500)} y={send[1] + ease(f, 126, 142, 700, 0, Easing.out(Easing.cubic)) + ease(f, 154, 172, 0, 800)} taps={[148]} />}
    <At x={1620} y={360} s={pop(162, 10, 180)} r={4}><Bubble text="Let me check the ingredients." width={430} size={58} bg="#0c8a50" color="#fff" tail="left" /></At>
  </AbsoluteFill>;
};

const Live = () => {
  const f = useCurrentFrame(); const pop = usePop(); const k = 1.08; const mic = on(b['p-live'], 960, 540, k), play = on(b['p-reply'], 960, 540, k); const lines = String(b['p-text']).split('\n').filter(Boolean);
  const ar = lines[1], reply = lines[3]; const beam = (a: number, z: number) => interpolate(f, [a, a + 8, z - 8, z], [0, 1, 1, 0], clamp);
  return <AbsoluteFill><div style={{ position: 'absolute', inset: 0, transform: `scale(${ease(f, 0, 300, 1.05, 1.16)})` }}><Desert pan={f / 80} /></div>
    <At x={340 - (1 - pop(4, 14)) * 800} y={790} s={1.3}><Tourist talk={f > 34 && f < 96} happy={f > 214} /></At>
    <At x={1590 + (1 - pop(9, 14)) * 800} y={850} s={1.35}><Seller mood={f > 120 ? 'happy' : 'ok'} look={-1} arm={f > 224 ? 40 + Math.sin(f * 0.4) * 16 : 0} /></At>
    <At x={700} y={420} r={12} o={beam(34, 98)}><Wave n={17} h={190} color={C.ink} /></At>
    <At x={1240} y={420} r={-12} o={beam(112, 150)}><Wave n={15} h={150} color="#0c8a50" /></At>
    <At x={700} y={420} r={12} o={beam(184, 240)}><Wave n={17} h={190} color="#0c8a50" /></At>
    <At x={960} y={540 + (1 - pop(0, 13, 100)) * 1100} s={1 + 0.02 * Math.sin(f * 0.1)}><Phone k={k} ry={interpolate(f, [0, 100, 130, 180, 210, 300], [-8, -12, 14, 14, -12, -4], clamp)} screens={[{ src: 'p-live', at: 0 }, { src: 'p-listen', at: 30, cut: true }, { src: 'p-reply', at: 104 }]} /></At>
    <At x={370} y={230} s={pop(40, 10, 180) * (1 - ease(f, 172, 182, 0, 1))} r={-3}><Bubble text="How much is the pineapple, and can I taste it first?" width={500} size={50} /></At>
    <At x={1560} y={260} s={pop(114, 10, 170)} r={3}><Bubble text={ar} width={470} size={54} rtl bg="#0c8a50" color="#fff" tail="right" /></At>
    <At x={370} y={220} s={pop(188, 10, 180)} r={-2}><Bubble text={reply} width={520} size={44} bg={C.ink} color="#fff" tail="right" /></At>
    {f > 10 && f < 60 && <Hand x={mic[0] + ease(f, 10, 24, 500, 0, Easing.out(Easing.cubic)) + ease(f, 42, 60, 0, 700)} y={mic[1] + ease(f, 10, 24, 700, 0, Easing.out(Easing.cubic)) + ease(f, 42, 60, 0, 600)} taps={[28]} />}
    {f > 154 && f < 210 && <Hand x={play[0] + ease(f, 154, 172, 500, 0, Easing.out(Easing.cubic)) + ease(f, 192, 210, 0, 700)} y={play[1] + ease(f, 154, 172, 800, 0, Easing.out(Easing.cubic)) + ease(f, 192, 210, 0, 800)} taps={[180]} />}
  </AbsoluteFill>;
};

const Change = () => {
  const f = useCurrentFrame(); const pop = usePop(); const k = 1.06; const tap = on(b['p-till'], 700, 540, k);
  const fly = ease(f, 6, 34, 0, 1, Easing.inOut(Easing.cubic));
  return <AbsoluteFill><Bg c="#0c8a50" glow="#ffffff44" />
    <At x={700} y={540 + (1 - pop(0, 14, 110)) * 1000} r={-3}><Phone k={k} ry={ease(f, 0, 150, 18, -6)} screens={[{ src: 'p-till', at: 0 }, { src: 'p-change', at: 46, cut: true }]} /></At>
    {f < 36 && <At x={-200 + 900 * fly} y={300 + 250 * fly - Math.sin(fly * 3.14) * 220} r={-30 + fly * 40} s={1.5 - fly * 1.2}><Note v={100} w={420} /></At>}
    {f > 20 && <Hand x={tap[0] + ease(f, 20, 38, 600, 0, Easing.out(Easing.cubic)) + ease(f, 54, 74, 0, 500)} y={tap[1] + ease(f, 20, 38, 900, 0, Easing.out(Easing.cubic)) + ease(f, 54, 74, 0, 900)} taps={[44]} />}
    <div style={{ position: 'absolute', left: 1060, top: 330 }}><Word text="2 pineapples" at={4} out={48} size={104} color="#fff" /><Word text="AED 30" at={14} out={50} size={210} color="#fff" /></div>
    <div style={{ position: 'absolute', left: 1060, top: 130 }}><Word text="Give back" at={58} size={120} color="#fff" /></div>
    <div style={{ position: 'absolute', left: 1046, top: 250, transform: `scale(${pop(66, 8, 170)})`, transformOrigin: '20% 60%', font: `700 400px/1 ${serif}`, color: '#fff', letterSpacing: '-.04em' }}>70</div>
    {[[50, 84, 1240, 790, -9], [20, 96, 1560, 850, 7]].map(([v, at, x, y, r]) => { const p = pop(at, 12, 110); return f < at ? null : <At key={v} x={700 + (x - 700) * p} y={540 + (y - 540) * p - Math.sin(Math.min(1, p) * 3.14) * 160 + Math.sin(f * 0.08 + v) * 6} r={r - (1 - p) * 120} s={0.3 + p * 0.7}><Note v={v} w={430} /></At>; })}
  </AbsoluteFill>;
};

const Laptop = () => {
  const f = useCurrentFrame(); const pop = usePop(); const W = 1180, H = W * 0.625; const lid = pop(6, 14, 80); const k = W / 1440;
  const way = b['d-way'], why = b['d-why']; const ox = 960 - W / 2, oy = 90;
  const ax = ox + way[0] * k, ay = oy + way[1] * k, bx = ox + why[0] * k, by = oy + why[1] * k;
  const cx = interpolate(f, [26, 50, 70, 88], [1500, ax, ax, bx], { ...clamp, easing: Easing.inOut(Easing.cubic) }), cy = interpolate(f, [26, 50, 70, 88], [980, ay, ay, by], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const src = f < 58 ? 'd-way' : f < 96 ? 'd-why' : 'd-words';
  return <AbsoluteFill><Bg c="#2b6cff" glow="#ffffff55" /><div style={{ position: 'absolute', inset: 0, transform: `translateY(${(1 - pop(0, 14, 110)) * 900}px) scale(${ease(f, 34, 70, 0.98, 1.2)})`, transformOrigin: '74% 52%' }}>
    <div style={{ position: 'absolute', left: ox - 22, top: oy - 22, perspective: 2200 }}><div style={{ width: W + 44, height: H + 44, background: '#0a0a0a', borderRadius: 34, transformOrigin: '50% 100%', transform: `rotateX(${(1 - lid) * -88}deg)`, overflow: 'hidden', boxShadow: '0 0 0 3px #4b5563' }}><img src={staticFile(`${src}.png`)} style={{ position: 'absolute', left: 22, top: 22, width: W, height: H, borderRadius: 14 }} /></div></div>
    <div style={{ position: 'absolute', left: ox - 140, top: oy + H + 20, width: W + 280, height: 46, background: 'linear-gradient(#eef1f5,#aab2be)', borderRadius: '10px 10px 40px 40px', boxShadow: '0 50px 70px #0a1e5a88' }}><div style={{ margin: '0 auto', width: 220, height: 16, borderRadius: '0 0 16px 16px', background: '#97a0ad' }} /></div>
    {f > 22 && <Cursor x={cx} y={cy} clicks={[56, 94]} s={1.1} />}
    <At x={1700 + (cx - 1100) * 0.16} y={880 + (cy - 540) * 0.12 + (1 - pop(16, 13)) * 400} s={1 - 0.05 * Math.max(interpolate(f, [53, 56, 61], [0, 1, 0], clamp), interpolate(f, [91, 94, 99], [0, 1, 0], clamp))}><Art n="mouse" w={230} /></At>
  </div></AbsoluteFill>;
};

const End = () => {
  const f = useCurrentFrame(); const pop = usePop();
  return <AbsoluteFill><div style={{ position: 'absolute', inset: 0, transform: `scale(${ease(f, 0, 210, 1.12, 1)})`, transformOrigin: '70% 60%' }}><Desert sun={1} pan={f / 100} />
    <div style={{ position: 'absolute', left: 990, top: 300 + (1 - pop(2, 13, 100)) * 900, transform: 'scale(.94)' }}><Stall open={pop(10, 8, 130)}><div style={{ position: 'absolute', left: 190, top: 128 }}><Seller mood="happy" look={-1} arm={48 + Math.sin(f * 0.32) * 18} /></div></Stall>
      {(['pineapple', 'honey', 'shoe'] as const).map((n, i) => <div key={n} style={{ position: 'absolute', left: [570, 735, 860][i], top: [330, 362, 400][i] - (1 - pop(18 + i * 6, 9, 130)) * 900 }}><Art n={n} w={[215, 175, 130][i]} /></div>)}</div>
    <At x={930} y={850 + (1 - pop(16, 13)) * 700} s={1.02}><div style={{ position: 'relative' }}><Tourist happy slice />{f > 24 && <div style={{ position: 'absolute', left: 232, top: 130, transform: `rotate(${Math.sin(f * 0.2) * 8}deg)` }}><svg width={120} height={110}><path d="M8 20 Q60 -8 112 20 L60 104Z" fill="#ffd633" stroke="#e39a12" strokeWidth={9} strokeLinejoin="round" /></svg></div>}</div></At></div>
    <div style={{ position: 'absolute', left: 110, top: 190 }}><Word text="Lux Liwa" at={26} size={176} /></div>
    <div style={{ position: 'absolute', left: 120, top: 430, font: `500 58px/1.3 ${serif}`, color: C.ink, width: 640, transform: `translateY(${(1 - pop(44, 14)) * 60}px)`, opacity: Math.min(1, pop(44, 14)) }}>Take a photo. Learn how to sell it.</div>
    <div style={{ position: 'absolute', left: 120, top: 640, transform: `scale(${pop(62, 9, 170)})`, transformOrigin: '0 50%', background: C.ink, color: '#fff', font: `600 54px/1 ${serif}`, padding: '32px 46px', borderRadius: 34 }}>lux-liwa.pages.dev</div>
  </AbsoluteFill>;
};

const scenes = [Freezes, Slam, Photo, Ways, Practice, Live, Change, Laptop, End];
// Each scene can be stretched to match the voice without touching its own timing.
const Stretch: React.FC<{ i: number }> = ({ i }) => { const f = useCurrentFrame(); const S = scenes[i]; return <Freeze frame={interpolate(f / 2, (tl as any).maps[i][0], (tl as any).maps[i][1], clamp)}><S /></Freeze>; };
const Ad = () => <AbsoluteFill style={{ background: C.ink, fontFamily: sans }}>
  {scenes.map((_, i) => <Sequence key={i} from={tl.starts[i] * 2} durationInFrames={tl.durations[i] * 2}><Stretch i={i} /></Sequence>)}
  {tl.starts.slice(1).map((s, i) => i === 0 ? null : <Sweep key={s} at={s} color={['', C.ink, C.clay, C.ink, C.clay, C.ink, C.clay, C.ink][i]} />)}
</AbsoluteFill>;
registerRoot(() => <Composition id="Ad" component={Ad} durationInFrames={tl.end * 2} fps={60} width={1920} height={1080} />);
