import React from 'react';
import { Img, interpolate, spring, staticFile, useCurrentFrame, Easing } from 'remotion';

export const C = { sand: '#ffffff', sand2: '#f2f2f4', dune: '#f26a2a', dune2: '#d4481a', ink: '#0a0a0a', clay: '#ff5310', sky: '#ffab3d', green: '#4f6b4b', cream: '#ffffff', wood: '#b0441a', wood2: '#7a2c0f', gold: '#ffc61a' };
export const serif = 'Readex, sans-serif';
export const sans = 'Readex, sans-serif';

export const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
export const ease = (f: number, a: number, b: number, from: number, to: number, e = Easing.inOut(Easing.cubic)) =>
  interpolate(f, [a, b], [from, to], { ...clamp, easing: e });
export const usePop = () => {
  const f = useCurrentFrame(); const fps = 30;
  return (at: number, damping = 11, stiffness = 170, mass = 0.7) => f < at ? 0 : spring({ frame: f - at, fps, config: { damping, stiffness, mass } });
};

export const At: React.FC<{ x: number; y: number; s?: number; r?: number; o?: number; z?: number; origin?: string; children: React.ReactNode }> =
  ({ x, y, s = 1, r = 0, o = 1, z, origin = 'center', children }) =>
    <div style={{ position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) rotate(${r}deg) scale(${s})`, transformOrigin: origin, opacity: o, zIndex: z }}>{children}</div>;

export const Art: React.FC<{ n: string; w: number; style?: React.CSSProperties }> = ({ n, w, style }) =>
  <Img src={staticFile(`${n}.svg`)} style={{ width: w, height: w, display: 'block', filter: 'drop-shadow(0 22px 16px #5a35184d)', ...style }} />;

// The sun, dunes and sky. `up` slides everything in, `pan` moves the layers at different speeds.
export const Desert: React.FC<{ up?: number; pan?: number; sun?: number }> = ({ up = 1, pan = 0, sun = 1 }) => {
  const f = useCurrentFrame();
  return <div style={{ position: 'absolute', inset: 0, overflow: 'hidden', background: `linear-gradient(${C.sky}, #ffe2a0 70%)` }}>
    <svg width="1920" height="1080" style={{ position: 'absolute' }}>
      <g transform={`translate(${1500 - pan * 20} ${300 + (1 - sun) * 620})`}>
        {Array.from({ length: 16 }, (_, i) => <rect key={i} x={-5} y={-236} width={10} height={44} rx={5} fill={C.gold} transform={`rotate(${i * 22.5 + f * 0.35})`} />)}
        <circle r={150} fill={C.gold} />
      </g>
      <path transform={`translate(${-pan * 60} ${(1 - up) * 520})`} d="M-200 760 C150 560 420 640 700 720 S1300 560 1600 660 S2100 640 2400 720 V1200 H-200Z" fill={C.dune} />
      <path transform={`translate(${-pan * 130} ${(1 - up) * 760})`} d="M-200 900 C200 720 500 820 860 870 S1500 720 1800 800 S2200 840 2500 800 V1200 H-200Z" fill={C.dune2} />
    </svg>
  </div>;
};

export const Seller: React.FC<{ mood?: 'ok' | 'freeze' | 'happy'; look?: number; arm?: number }> = ({ mood = 'ok', look = 0, arm = 0 }) => {
  const f = useCurrentFrame(); const blink = f % 78 < 4 && mood !== 'freeze' ? 0.12 : 1; const shake = mood === 'freeze' ? Math.sin(f * 2.1) * 2.5 : 0;
  return <svg width={380} height={520} viewBox="0 0 380 520" style={{ overflow: 'visible' }}>
    <g transform={`rotate(${-arm} 310 285)`}><path d="M300 290 Q345 340 352 420" stroke="#fff" strokeWidth={54} strokeLinecap="round" fill="none" /><circle cx={353} cy={440} r={25} fill="#b9805c" /></g>
    <path d="M60 520 V330 Q62 235 150 228 H230 Q318 235 320 330 V520Z" fill="#fff" /><path d="M190 235 V350" stroke="#ddd4c4" strokeWidth={5} /><circle cx={190} cy={275} r={5} fill="#c9bda9" /><circle cx={190} cy={310} r={5} fill="#c9bda9" />
    <path d="M62 340 Q40 400 46 470" stroke="#f2ebdf" strokeWidth={50} strokeLinecap="round" fill="none" />
    <g transform={`translate(${shake} 0)`}>
      <path d="M92 130 Q84 40 190 34 Q296 40 288 130 L306 262 Q262 250 250 214 L130 214 Q118 250 74 262Z" fill="#fff" />
      <path d="M110 196 H270 V262 H110Z" fill="#fff" /><rect x={160} y={190} width={60} height={55} rx={24} fill="#a87250" />
      <ellipse cx={190} cy={142} rx={70} ry={82} fill="#b9805c" />
      <path d="M112 128 Q116 62 190 58 Q264 62 268 128 Q230 92 190 92 Q150 92 112 128Z" fill="#fff" />
      <path d="M106 92 Q190 46 274 92" stroke={C.ink} strokeWidth={13} fill="none" strokeLinecap="round" /><path d="M110 74 Q190 30 270 74" stroke={C.ink} strokeWidth={11} fill="none" strokeLinecap="round" />
      {mood === 'freeze'
        ? <><circle cx={164} cy={140} r={17} fill="#fff" /><circle cx={216} cy={140} r={17} fill="#fff" /><circle cx={164 + look * 6} cy={140} r={6} fill={C.ink} /><circle cx={216 + look * 6} cy={140} r={6} fill={C.ink} /><ellipse cx={190} cy={190} rx={10} ry={13} fill="#5b2d1f" />
          <path d="M262 108 q14 20 0 30 q-14 -10 0 -30" fill="#7cc4e8" transform={`translate(0 ${(f * 2) % 40})`} /></>
        : <><ellipse cx={166 + look * 5} cy={142} rx={8} ry={10 * blink} fill={C.ink} /><ellipse cx={214 + look * 5} cy={142} rx={8} ry={10 * blink} fill={C.ink} />
          {mood === 'happy' ? <path d="M160 174 Q190 216 220 174Z" fill="#fff" stroke="#5b2d1f" strokeWidth={5} strokeLinejoin="round" /> : <path d="M168 182 Q190 196 212 182" stroke="#5b2d1f" strokeWidth={6} fill="none" strokeLinecap="round" />}</>}
      <path d="M146 116 q18 -10 34 -2 M200 114 q18 -8 34 2" stroke="#3a2419" strokeWidth={7} fill="none" strokeLinecap="round" transform={mood === 'freeze' ? 'translate(0 -10)' : ''} />
    </g>
  </svg>;
};

export const Tourist: React.FC<{ talk?: boolean; happy?: boolean; walk?: number; flip?: boolean; slice?: boolean }> = ({ talk, happy, walk = 0, flip, slice }) => {
  const f = useCurrentFrame(); const m = talk ? 6 + Math.abs(Math.sin(f * 0.75)) * 16 : 0; const bob = Math.abs(Math.sin(walk * 0.42)) * -16;
  return <svg width={380} height={560} viewBox="0 0 380 560" style={{ overflow: 'visible', transform: flip ? 'scaleX(-1)' : undefined }}>
    <g transform={`translate(0 ${bob}) rotate(${Math.sin(walk * 0.42) * 3} 190 500)`}>
      <path d="M66 560 V350 Q68 258 152 250 H228 Q312 258 314 350 V560Z" fill="#2f7d7a" />{[300, 360, 420, 480, 540].map((y) => <path key={y} d={`M68 ${y} H312`} stroke="#f4d9a8" strokeWidth={14} />)}
      <path d="M130 255 L190 400 L250 255" stroke={C.ink} strokeWidth={9} fill="none" /><rect x={142} y={385} width={96} height={66} rx={12} fill={C.ink} /><circle cx={190} cy={418} r={23} fill="#8aa6a0" /><circle cx={190} cy={418} r={12} fill="#16211c" />
      <path d={slice ? 'M300 330 Q350 330 300 240' : 'M306 340 Q342 400 320 470'} stroke="#2f7d7a" strokeWidth={50} strokeLinecap="round" fill="none" />{slice && <circle cx={292} cy={224} r={25} fill="#e9b692" />}
      <rect x={162} y={205} width={56} height={60} rx={24} fill="#d79f79" /><path d="M110 120 Q100 250 140 262 L132 120Z M270 120 Q280 250 240 262 L248 120Z" fill="#8a4a24" />
      <ellipse cx={190} cy={156} rx={68} ry={80} fill="#e9b692" />
      <ellipse cx={190} cy={96} rx={150} ry={28} fill="#d8a458" /><path d="M112 94 Q118 14 190 12 Q262 14 268 94Z" fill="#e6b86c" /><path d="M112 94 Q190 112 268 94 L266 74 Q190 92 114 74Z" fill={C.clay} />
      <rect x={130} y={134} width={54} height={36} rx={16} fill={C.ink} /><rect x={196} y={134} width={54} height={36} rx={16} fill={C.ink} /><path d="M182 148 H198" stroke={C.ink} strokeWidth={7} /><path d="M140 142 l14 0" stroke="#fff8" strokeWidth={5} strokeLinecap="round" /><path d="M206 142 l14 0" stroke="#fff8" strokeWidth={5} strokeLinecap="round" />
      {talk ? <ellipse cx={190} cy={202} rx={15} ry={m * 0.75} fill="#6b2a1e" /> : happy ? <path d="M160 190 Q190 230 220 190Z" fill="#fff" stroke="#6b2a1e" strokeWidth={5} strokeLinejoin="round" /> : <path d="M170 202 Q190 212 210 202" stroke="#6b2a1e" strokeWidth={6} fill="none" strokeLinecap="round" />}
    </g>
  </svg>;
};

// `open` unrolls the awning.
export const Stall: React.FC<{ open?: number; front?: boolean; children?: React.ReactNode }> = ({ open = 1, children }) => {
  const f = useCurrentFrame(); const n = 10, w = 1000 / n;
  return <div style={{ position: 'absolute', left: 0, top: 0, width: 1000, height: 760 }}>
    <svg width={1000} height={760} style={{ position: 'absolute', overflow: 'visible' }}><rect x={40} y={60} width={26} height={700} fill={C.wood2} /><rect x={934} y={60} width={26} height={700} fill={C.wood2} /></svg>
    {children}
    <svg width={1060} height={760} style={{ position: 'absolute', left: -30, overflow: 'visible' }}>
      <rect x={0} y={520} width={1060} height={36} rx={10} fill={C.wood2} /><rect x={24} y={548} width={1012} height={260} fill={C.wood} />{[200, 400, 600, 800].map((x) => <rect key={x} x={x} y={548} width={6} height={260} fill="#8f3712" />)}
      <g transform={`translate(30 0) scale(1 ${open})`}>{Array.from({ length: n }, (_, i) => { const d = Math.sin(f * 0.09 + i * 0.7) * 5; return <path key={i} d={`M${i * w} 0 H${(i + 1) * w} V${150 + d} A${w / 2} ${w / 2} 0 0 1 ${i * w} ${150 + d}Z`} fill={i % 2 ? C.cream : C.clay} />; })}<rect x={-18} y={-14} width={1036} height={26} rx={13} fill={C.wood2} /></g>
    </svg>
  </div>;
};

export const Bubble: React.FC<{ text: string; size?: number; tail?: 'left' | 'right' | 'none'; bg?: string; color?: string; width?: number; rtl?: boolean }> = ({ text, size = 46, tail = 'left', bg = '#fff', color = C.ink, width, rtl }) =>
  <div style={{ position: 'relative', background: bg, color, font: `500 ${size}px/1.3 ${rtl ? sans : serif}`, padding: `${size * 0.5}px ${size * 0.8}px`, borderRadius: size * 0.75, whiteSpace: width ? 'normal' : 'nowrap', width, direction: rtl ? 'rtl' : 'ltr', boxShadow: '0 18px 40px #5a351833' }}>{text}
    {tail !== 'none' && <svg width={46} height={40} style={{ position: 'absolute', bottom: -28, [tail]: size * 0.9 }}><path d={tail === 'left' ? 'M4 0 H44 Q34 24 6 38 Q14 18 4 0' : 'M42 0 H2 Q12 24 40 38 Q32 18 42 0'} fill={bg} /></svg>}
  </div>;

export const Wave: React.FC<{ n?: number; h?: number; color?: string; on?: number }> = ({ n = 13, h = 110, color = C.clay, on = 1 }) => {
  const f = useCurrentFrame();
  return <div style={{ display: 'flex', gap: 9, alignItems: 'center', height: h }}>{Array.from({ length: n }, (_, i) => <div key={i} style={{ width: 11, borderRadius: 6, background: color, height: 12 + on * h * 0.85 * Math.abs(Math.sin(f * 0.31 + i * 0.9) * Math.cos(f * 0.17 + i * 1.7)) * Math.sin(Math.PI * (i + 1) / (n + 1)) }} />)}</div>;
};

// Screens change by sliding in. Each screen is a real capture from the live site.
export type Screen = { src: string; at: number; cut?: boolean };
export const Phone: React.FC<{ screens: Screen[]; k?: number; rx?: number; ry?: number; rz?: number; children?: React.ReactNode; over?: React.ReactNode }> = ({ screens, k = 1, rx = 0, ry = 0, rz = 0, children, over }) => {
  const f = useCurrentFrame();
  return <div style={{ perspective: 1900 }}><div style={{ position: 'relative', width: 418 * k, height: 872 * k, transform: `rotateX(${rx}deg) rotateY(${ry}deg) rotateZ(${rz}deg)`, transformStyle: 'preserve-3d' }}>
    <div style={{ position: 'absolute', inset: 0, borderRadius: 62 * k, background: '#15201b', boxShadow: `${-ry * 1.4}px 46px 80px #3c210f66, inset 0 0 0 ${3 * k}px #53635b` }} />
    <div style={{ position: 'absolute', left: 14 * k, top: 14 * k, width: 390 * k, height: 844 * k, borderRadius: 48 * k, overflow: 'hidden', background: C.sand }}>
      {children}
      {screens.map((s, i) => { if (f < s.at) return null; const p = s.cut || i === 0 ? 1 : ease(f, s.at, s.at + 11, 0, 1, Easing.out(Easing.cubic)); return <Img key={s.src + i} src={staticFile(`${s.src}.png`)} style={{ position: 'absolute', left: 0, top: 0, width: '100%', height: '100%', transform: `translateX(${(1 - p) * 100}%)`, boxShadow: p < 1 ? '-20px 0 40px #0003' : undefined }} />; })}
      {over}
      <div style={{ position: 'absolute', inset: 0, background: `linear-gradient(115deg, transparent 40%, #ffffff${ry ? '2e' : '12'} 50%, transparent 60%)`, transform: `translateX(${ry * 14}px)` }} />
    </div>
  </div></div>;
};

// A hand in a white sleeve. x and y are the fingertip. It presses at each frame in `taps`.
export const Hand: React.FC<{ x: number; y: number; w?: number; r?: number; taps?: number[]; flip?: boolean }> = ({ x, y, w = 330, r = -18, taps = [], flip }) => {
  const f = useCurrentFrame();
  const press = taps.reduce((m, t) => Math.max(m, interpolate(f, [t - 5, t, t + 6], [0, 1, 0], clamp)), 0);
  return <>
    {taps.map((t) => { const p = interpolate(f, [t, t + 16], [0, 1], clamp); return p > 0 && p < 1 ? <div key={t} style={{ position: 'absolute', left: x, top: y, width: 190, height: 190, marginLeft: -95, marginTop: -95, borderRadius: 999, border: `${10 * (1 - p)}px solid ${C.clay}`, transform: `scale(${0.2 + p})`, opacity: 1 - p }} /> : null; })}
    <div style={{ position: 'absolute', left: x - w * 0.38, top: y - w * 0.11 + (1 - press) * 16, width: w, height: w, transformOrigin: '38% 11%', transform: `${flip ? 'scaleX(-1)' : ''} rotate(${r}deg) scale(${1.06 - press * 0.1})` }}>
      <svg width={w} height={w * 4.4} viewBox="0 0 260 1144" style={{ position: 'absolute', top: 0, left: 0, overflow: 'visible' }}>
        <path d="M78 214 H216 V262 H78Z" fill="#8d5f50" /><path d="M58 236 Q146 214 236 236 L286 1144 H20Z" fill="#fff" /><path d="M58 236 Q146 214 236 236 L239 268 Q146 246 56 268Z" fill="#ece3d3" /><path d="M210 290 Q232 700 250 1144 H286 L236 236Z" fill="#eee6d8" />
      </svg>
      <Img src={staticFile('hand.svg')} style={{ position: 'absolute', width: w, height: w, filter: 'drop-shadow(0 16px 12px #3c210f55)' }} />
    </div>
  </>;
};

export const Cursor: React.FC<{ x: number; y: number; clicks: number[]; s?: number }> = ({ x, y, clicks, s = 1 }) => {
  const f = useCurrentFrame(); const press = clicks.reduce((m, t) => Math.max(m, interpolate(f, [t - 3, t, t + 5], [0, 1, 0], clamp)), 0);
  return <>{clicks.map((t) => { const p = interpolate(f, [t, t + 14], [0, 1], clamp); return p > 0 && p < 1 ? <div key={t} style={{ position: 'absolute', left: x - 70, top: y - 70, width: 140, height: 140, borderRadius: 999, border: `${8 * (1 - p)}px solid ${C.clay}`, transform: `scale(${0.2 + p})`, opacity: 1 - p }} /> : null; })}
    <svg width={70 * s} height={90 * s} viewBox="0 0 35 45" style={{ position: 'absolute', left: x, top: y, transform: `scale(${1 - press * 0.18})`, transformOrigin: '0 0', filter: 'drop-shadow(0 8px 8px #0005)' }}><path d="M2 2 L2 34 L10 27 L16 41 L22 38 L16 25 L27 25Z" fill={C.ink} stroke="#fff" strokeWidth={3} strokeLinejoin="round" /></svg></>;
};

export const Note: React.FC<{ v: number; w?: number }> = ({ v, w = 300 }) => {
  const bg = v === 100 ? '#c9705a' : v === 50 ? '#8a6aa8' : '#4f88a8';
  return <div style={{ width: w, height: w * 0.48, borderRadius: w * 0.05, background: bg, border: `${w * 0.02}px solid #fff`, boxShadow: '0 20px 34px #3c210f55', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: `0 ${w * 0.08}px`, boxSizing: 'border-box', color: '#fff', font: `600 ${w * 0.27}px/1 ${serif}` }}>{v}<div style={{ width: w * 0.25, height: w * 0.25, borderRadius: 999, border: `${w * 0.02}px solid #fff9` }} /></div>;
};

// Kinetic word: letters jump up one after another and leave the same way.
export const Word: React.FC<{ text: string; at: number; out?: number; size: number; color?: string }> = ({ text, at, out = 1e6, size, color = C.ink }) => {
  const f = useCurrentFrame(); const fps = 30;
  return <div style={{ display: 'flex', font: `700 ${size}px/1.05 ${serif}`, color, whiteSpace: 'pre', letterSpacing: '-.03em' }}>{[...text].map((ch, i) => {
    const p = f < at + i * 1.3 ? 0 : spring({ frame: f - at - i * 1.3, fps, config: { damping: 11, stiffness: 190, mass: 0.6 } }); const q = interpolate(f, [out + i, out + i + 7], [0, 1], clamp);
    return <span key={i} style={{ overflow: 'visible', display: 'inline-block', opacity: Math.min(1, p * 3) * (1 - q), transform: `translateY(${(1 - p) * size * 0.9 - q * size * 0.6}px) rotate(${(1 - p) * 14}deg)` }}>{ch}</span>;
  })}</div>;
};

// A dune sweeps over the frame to hide each scene change.
export const Sweep: React.FC<{ at: number; color?: string }> = ({ at, color = C.clay }) => {
  const f = useCurrentFrame() / 2; if (f < at - 11 || f > at + 12) return null;
  const x = ease(f, at - 11, at + 12, -2700, 2700, Easing.inOut(Easing.quad));
  return <svg width="1920" height="1080" style={{ position: 'absolute', inset: 0, overflow: 'visible', zIndex: 50 }}><g transform={`translate(${x} 0)`}>
    <path d="M-380 1100 Q-100 560 -300 -20 H2100 Q2360 520 2060 1100Z" fill={color} /><path d="M2100 -20 Q2360 520 2060 1100 H2190 Q2490 520 2230 -20Z" fill={C.gold} /></g></svg>;
};
