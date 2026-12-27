import React from 'react';
import { AbsoluteFill, Img, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';

/**
 * AstraTopic — concept beats for "GPT Astra: Can It Replace Us?" (ai-explainer, claude-hai). Every component lays itself
 * out for 16:9 (1920x1080) or 9:16 (1080x1920) from useVideoConfig, so one component backs the landscape and *916 ids.
 *
 *   AstraSenses    an AI that watches and listens: tennis court, sound ticks, ball path in 3D; a 24-hour dial it runs past
 *   AstraCodeCity  code lines build a small 3D city (towers, lights, camera turn), then the loop Write, Run, Watch, Fix
 *   AstraGames     two drawn game panels: a night street with a crosshair; a block city knocked down, with a play counter
 *   AstraVideo     three panels: a music edit cut on the beat; a football breakdown with a wrong line; a lost building rebuilt
 *   AstraUpdates   one prompt dot, then a grid of 561 update dots; what a person did on the launch film
 *   AstraLimits    a parrot modelled only inside the camera frame (no legs); two bars for ignoring a stop
 *   AstraIndex     240 dots, one per freelance project: 6 pass, then 127 pass; what the test leaves out
 *   AstraJobs      young workers' employment against the expected level (19% lower); substitutes vs helps
 *   AstraFrontier  questions ordered from easy to check to hard to check, with advancing shading; a quote card
 *
 * All pictures are drawings in code, never footage. Reveals follow `cues` (seconds), placed on the spoken phrases by the
 * reel's make_sheet.py. Claude fidelity palette; terracotta is the one accent. Type floor: landscape sans >= 40,
 * serif >= 50; portrait sans 72, serif 92. Portrait content stays inside y 420-1660.
 */

const SERIF = CLAUDE_FONT.serif;
const SANS = CLAUDE_FONT.ui;
const OK = '#3F7D4E';
const WARN = '#A44A32';

const base = {
  handle: z.string().default('@HumanitariansAI'),
  icons: z.record(z.string(), z.string()).default({}),
  logos: z.record(z.string(), z.string()).default({}),
  title: z.string().default(''),
  titleP: z.string().default(''),
  source: z.string().default(''),
  sourceP: z.string().default(''),
  cues: z.array(z.number()).default([]),
  durationSeconds: z.number().optional(),
};
type Base = { handle: string; icons: Record<string, string>; logos: Record<string, string>; title: string; titleP: string;
  source: string; sourceP: string; cues: number[] };

const Ctx = React.createContext<{ handle: string; icons: Record<string, string>; logos: Record<string, string> }>({ handle: '@HumanitariansAI', icons: {}, logos: {} });

function useClock() {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const portrait = height > width;
  const t = frame / fps;
  const reveal = (at: number | undefined, soft = false) =>
    at === undefined ? 1 : Math.min(1, spring({ frame: frame - Math.round(at * fps), fps,
      config: soft ? { damping: 30, stiffness: 80, mass: 1 } : { damping: 22, stiffness: 140, mass: 0.7 } }));
  const ramp = (a?: number, b?: number) => { const u = Number.isFinite(a) ? (a as number) : 0, v = Number.isFinite(b) ? (b as number) : u + 1;
    return interpolate(t, [u, Math.max(v, u + 0.01)], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }); };
  return { frame, fps, width, height, portrait, t, reveal, ramp };
}

const Ico: React.FC<{ n: string; size: number; color?: string; sw?: number; style?: React.CSSProperties }> = ({ n, size, color = CLAUDE.INK, sw = 2, style }) => {
  const { icons } = React.useContext(Ctx);
  return <svg viewBox="0 0 24 24" width={size} height={size} fill="none" stroke={color} strokeWidth={sw} strokeLinecap="round"
    strokeLinejoin="round" style={{ flexShrink: 0, ...style }} dangerouslySetInnerHTML={{ __html: icons[n] ?? '' }} />;
};

const Logo: React.FC<{ n: string; w: number; h: number; style?: React.CSSProperties }> = ({ n, w, h, style }) => {
  const { logos } = React.useContext(Ctx);
  return logos[n] ? <Img src={logos[n]} style={{ width: w, height: h, objectFit: 'contain', flexShrink: 0, ...style }} /> : null;
};

const cardStyle: React.CSSProperties = { background: CLAUDE.CARD, border: `2px solid ${CLAUDE.BORDER}`, borderRadius: 22,
  boxShadow: '0 8px 24px rgba(61,57,41,0.08)', boxSizing: 'border-box' };

const Handle: React.FC = () => {
  const { handle } = React.useContext(Ctx);
  const { portrait } = useClock();
  return <div style={{ position: 'absolute', fontFamily: SERIF, color: CLAUDE.INK, lineHeight: 1, whiteSpace: 'nowrap',
    ...(portrait ? { left: 54, top: 100, fontSize: 86 } : { right: 96, bottom: 62, fontSize: 36 }) }}>{handle}</div>;
};

// Source line: lower left on 16:9 (beside the handle), bottom row on 9:16.
const Source: React.FC<{ text: string; textP?: string; o?: number }> = ({ text, textP, o = 1 }) => {
  const { portrait } = useClock();
  const s = portrait ? (textP || '') : text;
  if (!s) return null;
  return <div style={{ position: 'absolute', opacity: o, fontFamily: SANS, color: CLAUDE.INK_SOFT, lineHeight: 1.15,
    ...(portrait ? { left: 54, right: 54, top: 1690, fontSize: 52, letterSpacing: 2, textAlign: 'center' } : { left: 96, right: 560, bottom: 60, fontSize: 40 }) }}>{s}</div>;
};

const Stage: React.FC<{ title: string; titleP?: string; source?: string; sourceP?: string; srcO?: number; children?: React.ReactNode }> = ({ title, titleP, source = '', sourceP = '', srcO = 1, children }) => {
  const { portrait, reveal } = useClock();
  const o = reveal(0);
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      {portrait
        ? <div style={{ position: 'absolute', left: 54, right: 54, top: 236, opacity: o, fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK,
            lineHeight: 1.04, textAlign: 'center' }}>{titleP || title}</div>
        : <div style={{ position: 'absolute', left: 96, right: 96, top: 66, opacity: o, fontFamily: SERIF, fontSize: 64, color: CLAUDE.INK,
            lineHeight: 1.1 }}>{title}</div>}
      {children}
      <Source text={source} textP={sourceP} o={srcO} />
      <Handle />
    </AbsoluteFill>
  );
};

const withCtx = <T extends Base>(Inner: React.FC<T>): React.FC<T> => (props) => (
  <Ctx.Provider value={{ handle: props.handle ?? '@HumanitariansAI', icons: props.icons ?? {}, logos: props.logos ?? {} }}>
    <Inner {...props} />
  </Ctx.Provider>
);

const rise = (o: number, dy = 24): React.CSSProperties => ({ opacity: o, transform: `translateY(${(1 - o) * dy}px)` });


type Box = { x: number; y: number; w: number; h: number };
const at = (b: Box): React.CSSProperties => ({ position: 'absolute', left: b.x, top: b.y, width: b.w, height: b.h });
const Card: React.FC<{ b: Box; o?: number; children?: React.ReactNode; style?: React.CSSProperties }> = ({ b, o = 1, children, style }) =>
  <div style={{ ...cardStyle, ...at(b), overflow: 'hidden', ...rise(o), ...style }}>{children}</div>;
const T: React.FC<{ x: number; y: number; w?: number; size: number; serif?: boolean; soft?: boolean; bold?: boolean; color?: string; o?: number; align?: 'left' | 'center' | 'right'; children: React.ReactNode }> =
  ({ x, y, w, size, serif, soft, bold, color, o = 1, align = 'left', children }) =>
    <div style={{ position: 'absolute', left: x, top: y, width: w, fontFamily: serif ? SERIF : SANS, fontSize: size, lineHeight: 1.12, textAlign: align,
      fontWeight: bold ? 600 : 400, color: color ?? (soft ? CLAUDE.INK_SOFT : CLAUDE.INK), whiteSpace: w ? 'normal' : 'nowrap', ...rise(o, 14) }}>{children}</div>;
const clamp01 = (v: number) => Math.max(0, Math.min(1, v));
const fmt = (n: number) => Math.round(n).toLocaleString('en-US');
const NIGHT = '#3D3929';

// ── 1. AstraSenses — cues: [release, watch, hits, path, persist]
export const astraSensesSchema = z.object({ ...base });
const HITS = [[150, 330], [650, 170], [250, 350], [600, 185]];
const SensesInner: React.FC<z.infer<typeof astraSensesSchema>> = ({ title, titleP, source, sourceP, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const A: Box = pv ? { x: 54, y: 440, w: 972, h: 720 } : { x: 96, y: 270, w: 1060, h: 670 };
  const B: Box = pv ? { x: 54, y: 1190, w: 972, h: 450 } : { x: 1196, y: 270, w: 628, h: 670 };
  const hit = ramp(cues[2], cues[2] + 1.8), path = ramp(cues[3], cues[3] + 2.2);
  const day = ramp((cues[4] ?? 0) + 0.3, (cues[4] ?? 0) + 4.2) * 1.2;
  const lab = pv ? 72 : 46;
  const arc = (i: number) => { const [x1, y1] = HITS[i], [x2, y2] = HITS[i + 1]; return `M${x1},${y1} Q${(x1 + x2) / 2},${Math.min(y1, y2) - 150} ${x2},${y2}`; };
  const R = pv ? 150 : 170;
  const cx = pv ? 210 : B.w / 2, cy = pv ? 225 : 240;
  const ang = day * Math.PI * 2 - Math.PI / 2;
  return (
    <Stage title={title} titleP={titleP} source={source} sourceP={sourceP}>
      <div style={{ position: 'absolute', display: 'flex', alignItems: 'center', gap: 20, fontFamily: SANS, color: CLAUDE.INK, whiteSpace: 'nowrap',
        ...(pv ? { left: 54, right: 54, top: 346, justifyContent: 'center', fontSize: 72 } : { left: 96, top: 172, fontSize: 48 }), ...rise(reveal(cues[0])) }}>
        <Logo n="openai" w={pv ? 70 : 56} h={pv ? 70 : 56} />{pv ? 'GPT-6.3 Astra' : 'GPT-6.3 Astra · released 11 December 2026'}
      </div>
      <Card b={A} o={reveal(cues[1])}>
        <svg viewBox="0 0 800 430" width="100%" height={pv ? 510 : 490} style={{ position: 'absolute', left: 0, top: 6 }}>
          <path d="M60,410 L740,410 L590,130 L210,130 Z" fill="#E9EFE6" stroke={CLAUDE.INK} strokeWidth={4} />
          <path d="M400,410 L400,130 M118,300 L682,300 M178,190 L622,190" stroke={CLAUDE.INK} strokeOpacity={0.45} strokeWidth={3} fill="none" />
          <path d="M130,262 L670,262 L670,226 L130,226 Z" fill={CLAUDE.CARD} fillOpacity={0.75} stroke={CLAUDE.INK} strokeWidth={4} />
          {[0, 1, 2].map(i => <path key={i} d={arc(i)} pathLength={1} fill="none" stroke={CLAUDE.SPARK} strokeWidth={8} strokeLinecap="round"
            strokeDasharray="1 1" strokeDashoffset={1 - clamp01(path * 3 - i)} opacity={path * 3 > i ? 1 : 0} />)}
          {HITS.map(([x, y], i) => { const k = clamp01(hit * 4 - i); return <g key={i} opacity={k}>
            <circle cx={x} cy={y} r={14} fill={CLAUDE.INK} /><circle cx={x} cy={y} r={14 + 30 * k} fill="none" stroke={CLAUDE.INK} strokeWidth={4} opacity={0.4} /></g>; })}
        </svg>
        <svg viewBox="0 0 800 70" width="100%" height={pv ? 86 : 62} preserveAspectRatio="none" style={{ position: 'absolute', left: 0, top: pv ? 528 : 512 }}>
          {Array.from({ length: 80 }, (_, i) => { const d = Math.min(...[10, 30, 50, 70].map(h => Math.abs(h - i)));
            const h = 6 + (d < 4 ? (4 - d) * 14 : 4 * Math.abs(Math.sin(i * 1.7))); return i / 80 < hit ? <rect key={i} x={i * 10 + 2} y={35 - h / 2} width={6} height={h} fill={CLAUDE.INK} /> : null; })}
        </svg>
        <div style={{ position: 'absolute', left: 36, right: 36, bottom: pv ? 26 : 26, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 20, fontFamily: SANS, fontSize: lab, color: CLAUDE.INK }}>
          <Ico n="eye" size={lab * 1.15} /><Ico n="ear" size={lab * 1.15} />{pv ? 'Watches and listens' : 'Watches and listens: path rebuilt in 3D'}
        </div>
      </Card>
      <Card b={B} o={reveal(cues[4])}>
        <svg width={B.w} height={B.h} style={{ position: 'absolute', inset: 0 }}>
          <circle cx={cx} cy={cy} r={R} fill={CLAUDE.FOOTER} stroke={CLAUDE.INK} strokeWidth={6} />
          <circle cx={cx} cy={cy} r={R - 24} fill="none" stroke={CLAUDE.SPARK} strokeWidth={24} pathLength={1} strokeDasharray={`${Math.min(1, day)} 1`} transform={`rotate(-90 ${cx} ${cy})`} />
          {Array.from({ length: 24 }, (_, i) => { const a = i / 24 * Math.PI * 2; return <line key={i} x1={cx + Math.cos(a) * (R - 6)} y1={cy + Math.sin(a) * (R - 6)} x2={cx + Math.cos(a) * (R - 22)} y2={cy + Math.sin(a) * (R - 22)} stroke={CLAUDE.INK} strokeWidth={3} />; })}
          <line x1={cx} y1={cy} x2={cx + Math.cos(ang) * (R - 50)} y2={cy + Math.sin(ang) * (R - 50)} stroke={CLAUDE.INK} strokeWidth={8} strokeLinecap="round" />
          <circle cx={cx} cy={cy} r={11} fill={CLAUDE.INK} />
        </svg>
        {pv ? <T x={400} y={84} w={550} size={72}>Keeps working for hours, even over a day</T>
          : <T x={24} y={460} w={B.w - 48} size={50} align="center">Keeps working for hours, <br />sometimes over a day</T>}
      </Card>
    </Stage>
  );
};
export const AstraSenses = withCtx(SensesInner);

// ── 2. AstraCodeCity — cues: [code, build, lights, camera, run, watch, fix, loop]
export const astraCodeCitySchema = z.object({ ...base });
const TOWERS = [[-3, -3, 2.6], [-1, -3, 4.4], [1, -3, 3.2], [3, -3, 5.2], [-3, -1, 3.6], [-1, -1, 2.2], [1, -1, 5.8], [3, -1, 2.8],
  [-3, 1, 1.8], [-1, 1, 3.8], [1, 1, 2.0], [3, 1, 3.4], [-3, 3, 2.8], [-1, 3, 1.5], [1, 3, 2.6], [3, 3, 1.7]];
const City: React.FC<{ w: number; h: number; build: number; lights: number; angle: number; s: number }> = ({ w, h, build, lights, angle, s }) => {
  const c = Math.cos(angle), sn = Math.sin(angle);
  const P = (x: number, y: number, zz: number) => { const X = x * c - y * sn, Y = x * sn + y * c; return [w / 2 + X * s, h * 0.66 + Y * s * 0.48 - zz * s * 0.86, Y] as const; };
  const poly = (pts: (readonly [number, number, number])[]) => pts.map(p => `${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(' ');
  const towers = TOWERS.map((t, i) => ({ t, i, d: P(t[0], t[1], 0)[2] })).sort((a, b) => a.d - b.d);
  return <svg width={w} height={h} style={{ position: 'absolute', left: 0, top: 0 }}>
    <polygon points={poly([P(-4.3, -4.3, 0), P(4.3, -4.3, 0), P(4.3, 4.3, 0), P(-4.3, 4.3, 0)])} fill={CLAUDE.PILL} stroke={CLAUDE.INK} strokeWidth={3} />
    {towers.map(({ t: [x, y, H], i }) => {
      const k = clamp01(build * 2.2 - i * 0.075); if (k <= 0) return null;
      const hh = H * k, r = 0.72; const q = [[-r, -r], [r, -r], [r, r], [-r, r]].map(([a, b]) => [x + a, y + b]);
      const faces = [0, 1, 2, 3].map(j => { const a = q[j], b = q[(j + 1) % 4]; const m = P((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0)[2]; return { a, b, m, j }; })
        .filter(f => f.m > P(x, y, 0)[2] + 0.001).sort((u, v) => u.m - v.m);
      return <g key={i} stroke={CLAUDE.INK} strokeWidth={2.5} strokeLinejoin="round">
        {faces.map(f => <g key={f.j}><polygon points={poly([P(f.a[0], f.a[1], 0), P(f.b[0], f.b[1], 0), P(f.b[0], f.b[1], hh), P(f.a[0], f.a[1], hh)])} fill={f.j % 2 ? '#CFC9B8' : '#B9B29E'} />
          {k > 0.98 && Array.from({ length: Math.floor(H / 0.75) }, (_, n) => [0.28, 0.72].map(u => { const wx = f.a[0] + (f.b[0] - f.a[0]) * u, wy = f.a[1] + (f.b[1] - f.a[1]) * u; const dx = (f.b[0] - f.a[0]) * 0.13, dy = (f.b[1] - f.a[1]) * 0.13; const z0 = 0.28 + n * 0.72;
            const lit = lights * 1.5 > ((i * 7 + n * 3 + f.j * 5 + (u > 0.5 ? 4 : 0)) % 13) / 13;
            return <polygon key={`${n}${u}`} strokeWidth={0} points={poly([P(wx - dx, wy - dy, z0), P(wx + dx, wy + dy, z0), P(wx + dx, wy + dy, z0 + 0.36), P(wx - dx, wy - dy, z0 + 0.36)])} fill={lit ? '#F6D58A' : '#8F8873'} />; }))}</g>)}
        <polygon points={poly(q.map(a => P(a[0], a[1], hh)))} fill="#E8E4D8" />
      </g>; })}
  </svg>;
};
const CODE = ['buildTowers(16)', 'addLights(windows)', 'turnCamera(40)', 'render(film)'];
const CodeCityInner: React.FC<z.infer<typeof astraCodeCitySchema>> = ({ title, titleP, source, sourceP, cues }) => {
  const { portrait: pv, reveal, ramp, t } = useClock();
  const V: Box = pv ? { x: 54, y: 780, w: 972, h: 640 } : { x: 820, y: 190, w: 1004, h: 590 };
  const K: Box = pv ? { x: 54, y: 372, w: 972, h: 384 } : { x: 96, y: 190, w: 690, h: 590 };
  const cs = pv ? 72 : 54;
  const starts = [cues[1], cues[2], cues[3], cues[4]];
  const steps = [['code', 'Write'], ['player-play', 'Run'], ['eye', 'Watch'], ['refresh', 'Fix']];
  const on = [(cues[7] ?? 0), (cues[7] ?? 0) + 0.45, (cues[7] ?? 0) + 0.9, (cues[7] ?? 0) + 1.35];
  const first = [cues[0], cues[4], cues[5], cues[6]];
  const angle = 0.42 + 0.72 * ramp(cues[3], (cues[3] ?? 0) + 6) + 0.012 * Math.max(0, t - (cues[3] ?? 0) - 6);
  return (
    <Stage title={title} titleP={titleP} source={source} sourceP={sourceP}>
      <Card b={K} o={reveal(cues[0])} style={{ background: NIGHT }}>
        {CODE.map((l, i) => { const n = Math.floor(l.length * ramp((starts[i] ?? 0) - 0.4, (starts[i] ?? 0) + 0.5));
          return <div key={i} style={{ position: 'absolute', left: pv ? 40 : 44, top: pv ? 28 + i * 86 : 66 + i * 124, fontFamily: CLAUDE_FONT.mono, fontSize: cs, lineHeight: 1.1, color: '#FAF9F5', whiteSpace: 'pre' }}>{l.slice(0, n)}</div>; })}
      </Card>
      <Card b={V} o={reveal(cues[0])}>
        <City w={V.w} h={V.h} build={ramp(cues[1], cues[1] + 2)} lights={ramp(cues[2], cues[2] + 1.2)} angle={angle} s={pv ? 62 : 57} />
      </Card>
      <div style={{ position: 'absolute', display: 'flex', ...(pv ? { left: 54, right: 54, top: 1450, gap: 16 } : { left: 96, right: 96, top: 812, gap: 28 }) }}>
        {steps.map(([ic, l], i) => { const o = reveal(first[i]); const hot = t >= on[i] && t < on[i] + (i === 3 ? 99 : 0.45);
          return <div key={i} style={{ ...cardStyle, flex: 1, height: pv ? 190 : 124, display: 'flex', flexDirection: pv ? 'column' : 'row', alignItems: 'center', justifyContent: 'center', gap: pv ? 6 : 20,
            fontFamily: SANS, fontSize: pv ? 72 : 54, color: CLAUDE.INK, borderColor: hot ? CLAUDE.SPARK : CLAUDE.BORDER, borderWidth: hot ? 6 : 2, ...rise(o) }}><Ico n={ic} size={pv ? 72 : 58} sw={2.4} />{l}</div>; })}
      </div>
    </Stage>
  );
};
export const AstraCodeCity = withCtx(CodeCityInner);

// ── 3. AstraGames — cues: [shooter, minutes, models, aftershock, knock, plays]
export const astraGamesSchema = z.object({ ...base });
const BLOCKS = Array.from({ length: 5 }, (_, b) => Array.from({ length: [5, 7, 4, 6, 5][b] * 3 }, (_, i) => ({ b, c: i % 3, r: Math.floor(i / 3), s: (b * 31 + i * 17) % 23 }))).flat();
const GamesInner: React.FC<z.infer<typeof astraGamesSchema>> = ({ title, titleP, source, sourceP, cues }) => {
  const { portrait: pv, reveal, ramp, t } = useClock();
  const A: Box = pv ? { x: 54, y: 400, w: 972, h: 610 } : { x: 96, y: 190, w: 844, h: 740 };
  const B: Box = pv ? { x: 54, y: 1040, w: 972, h: 610 } : { x: 980, y: 190, w: 844, h: 740 };
  const pic = pv ? 390 : 470;
  const cxp = 400 + 210 * Math.sin((t - (cues[0] ?? 0)) * 1.1), cyp = 250 + 30 * Math.cos(t * 1.7);
  const fall = (cues[4] ?? 0) + 0.2;
  const plays = 1309783 * (1 - Math.pow(1 - ramp((cues[5] ?? 0) - 0.6, (cues[5] ?? 0) + 1.6), 3));
  const cap = pv ? 72 : 50;
  return (
    <Stage title={title} titleP={titleP} source={source} sourceP={sourceP}>
      <Card b={A} o={reveal(cues[0])}>
        <svg viewBox="0 0 840 470" width={A.w} height={pic} preserveAspectRatio="xMidYMid slice" style={{ position: 'absolute', left: 0, top: 0 }}>
          <rect width="840" height="470" fill="#57523F" />
          <circle cx="660" cy="90" r="44" fill="#EDE6CF" />
          {[[0, 130, 170], [170, 60, 110], [560, 80, 120], [680, 150, 160]].map(([x, y, w], i) => <g key={i}><rect x={x} y={y} width={w} height={300 - y + 40} fill="#2F2B1F" />
            {[0, 1, 2, 3].map(k => <rect key={k} x={x + 20 + (k % 2) * (w / 2)} y={y + 30 + Math.floor(k / 2) * 60} width="24" height="30" fill={(k + i) % 3 ? '#4A4534' : '#F6D58A'} />)}</g>)}
          <path d="M0,470 L0,360 L330,300 L510,300 L840,360 L840,470 Z" fill="#403B2B" />
          <path d="M420,310 L400,470 L440,470 Z" fill="#8F8873" opacity="0.6" />
          {[[250, 330, 1.1], [430, 300, 0.75], [590, 340, 1.25]].map(([x, y, s], i) => { const w = Math.sin(t * 2.4 + i * 2) * 5; return <g key={i} transform={`translate(${x + w},${y}) scale(${s})`} fill="#A9B08C" stroke="#1F1C13" strokeWidth="4" strokeLinejoin="round">
            <rect x="-20" y="-10" width="40" height="54" rx="6" fill="#6F7558" /><rect x="-17" y="-48" width="34" height="34" rx="8" /><path d={`M18,-2 L${56},${-8 + w} L56,${4 + w} L18,12 Z`} /><path d="M18,14 L50,18 L50,30 L18,26 Z" />
            <path d="M-16,44 L-18,82 L-4,82 L0,44 Z M4,44 L8,82 L22,82 L18,44 Z" fill="#4A4534" /><circle cx="6" cy="-34" r="4" fill="#1F1C13" /></g>; })}
          <g stroke="#FAF9F5" strokeWidth="5" fill="none" transform={`translate(${cxp},${cyp + 50})`}><circle r="36" /><path d="M-54,0 H-20 M20,0 H54 M0,-54 V-20 M0,20 V54" /></g>
        </svg>
        <T x={36} y={pic + 24} size={cap} bold>Zombie shooter</T>
        {pv ? <T x={36} y={pic + 112} size={72} o={reveal(cues[1])}>50 min · 80 models</T>
          : <><T x={36} y={pic + 98} size={46} o={reveal(cues[1])}>50 minutes, says its author</T><T x={36} y={pic + 166} size={46} o={reveal(cues[2])}>80 3D models, made from code</T></>}
      </Card>
      <Card b={B} o={reveal(cues[3])}>
        <svg viewBox="0 0 840 470" width={B.w} height={pic} preserveAspectRatio="xMidYMid slice" style={{ position: 'absolute', left: 0, top: 0 }}>
          <rect width="840" height="470" fill="#EFE9DA" /><rect y="410" width="840" height="60" fill="#CFC9B8" />
          {BLOCKS.map((k, i) => { const x0 = 60 + k.b * 152 + k.c * 40, y0 = 372 - k.r * 40; const dt = Math.max(0, t - fall - k.b * 0.32 - (6 - k.r) * 0.06);
            const gone = k.r > 0 && dt > 0; const vx = (k.s - 11) * 9, floor = 388 - (k.s % 3) * 14;
            const y = gone ? Math.min(floor, y0 - 60 * dt + 420 * dt * dt) : y0; const tt = gone ? Math.min(dt, 1.1) : 0;
            return <rect key={i} x={x0 + vx * tt} y={y} width="38" height="38" fill={['#B9B29E', '#A79F88', '#CFC9B8'][k.s % 3]} stroke={CLAUDE.INK} strokeWidth="3" transform={`rotate(${gone ? (k.s - 11) * 14 * tt : 0} ${x0 + vx * tt + 19} ${y + 19})`} />; })}
          {t > fall && t < fall + 1.6 && [0, 1, 2, 3, 4].map(b => { const d = t - fall - b * 0.32; return d > 0 && d < 0.35 ? <circle key={b} cx={120 + b * 152} cy={330} r={30 + d * 260} fill={CLAUDE.SPARK} opacity={0.55 * (1 - d / 0.35)} /> : null; })}
        </svg>
        <T x={36} y={pic + 24} size={cap} bold>Aftershock</T>
        {pv ? <T x={36} y={pic + 112} size={72} o={reveal((cues[5] ?? 0) - 0.6)}>{fmt(plays)} plays</T>
          : <><T x={36} y={pic + 98} size={46} o={reveal(cues[4])}>Knock down a city, in a browser</T><T x={36} y={pic + 166} size={46} o={reveal((cues[5] ?? 0) - 0.6)}>{fmt(plays)} plays</T></>}
      </Card>
    </Stage>
  );
};
export const AstraGames = withCtx(GamesInner);

// ── 4. AstraVideo — cues: [music, goal, wrong, rebuild, fire]
export const astraVideoSchema = z.object({ ...base });
const VideoInner: React.FC<z.infer<typeof astraVideoSchema>> = ({ title, titleP, source, sourceP, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const bx = (i: number): Box => pv ? { x: 54, y: 400 + i * 420, w: 972, h: 396 } : { x: 96 + i * 588, y: 190, w: 552, h: 740 };
  const S: React.CSSProperties = pv ? { position: 'absolute', left: 0, top: 0, width: 440, height: 396 } : { position: 'absolute', left: 0, top: 0, width: 552, height: 440 };
  const cut = ramp((cues[0] ?? 0) + 0.6, (cues[0] ?? 0) + 3.2), run = ramp((cues[1] ?? 0) + 0.6, (cues[1] ?? 0) + 3), solid = ramp((cues[3] ?? 0) + 1.2, (cues[4] ?? 0) + 0.8);
  const wrong = reveal(cues[2]);
  const words = [['Edits to the melody', 'A whole music video, cut on the beat', 'Cuts to the beat'],
    ['Explains a goal', '30 minutes, with narration. Some lines were wrong.', 'Explains a goal, with errors'], ['Rebuilds lost places', 'The Sutro Baths, destroyed by fire in 1966', 'Rebuilds the lost Sutro Baths']];
  const pics = [
    <svg key="a" viewBox="0 0 440 396" style={S} preserveAspectRatio="xMidYMid slice"><rect width="440" height="396" fill={NIGHT} />
      {[[0, 92, '#B9B29E'], [98, 70, '#8F8873'], [174, 116, '#CFC9B8'], [296, 100, '#A79F88']].map(([x, w, f], i) => { const k = clamp01(cut * 4 - i); return <rect key={i} x={24 + (x as number)} y={70 - (1 - k) * 60} width={(w as number)} height="96" rx="8" fill={f as string} opacity={k} />; })}
      {Array.from({ length: 49 }, (_, i) => { const h = 16 + 70 * Math.abs(Math.sin(i * 0.52) * Math.cos(i * 0.21)); return <rect key={i} x={24 + i * 8} y={262 - h / 2} width="5" height={h} rx="2" fill={i / 49 < cut ? '#FAF9F5' : '#73705F'} />; })}
      <path d="M24,350 C90,310 130,370 190,330 S310,300 416,342" pathLength={1} fill="none" stroke="#A9A491" strokeWidth="5" strokeDasharray="1 1" strokeDashoffset={1 - cut} />
      <rect x={22 + cut * 392} y="44" width="6" height="318" fill={CLAUDE.SPARK} /></svg>,
    <svg key="b" viewBox="0 0 440 396" style={S} preserveAspectRatio="xMidYMid slice"><rect width="440" height="396" fill="#DDE7D8" />
      <g fill="none" stroke="#FFFFFF" strokeWidth="7"><rect x="60" y="26" width="320" height="420" /><rect x="130" y="26" width="180" height="90" /><rect x="180" y="26" width="80" height="34" /><path d="M170,116 A56,56 0 0 0 270,116" /></g>
      {[[110, 330, 160, 210, 200, 150], [330, 340, 330, 220, 250, 160], [220, 350, 235, 260, 225, 190]].map(([x, y, a, b, c, d], i) => { const bad = i === 1; return <g key={i}>
        <path d={`M${x},${y} Q${a},${b} ${c},${d}`} pathLength={bad && wrong > 0.5 ? undefined : 1} fill="none" stroke={bad && wrong > 0.5 ? WARN : CLAUDE.INK} strokeWidth="8" strokeLinecap="round" strokeDasharray={bad && wrong > 0.5 ? '16 16' : '1 1'} strokeDashoffset={bad && wrong > 0.5 ? 0 : 1 - run} />
        <circle cx={x} cy={y} r="17" fill={CLAUDE.INK} /></g>; })}
      <circle cx="290" cy="262" r="17" fill="none" stroke={WARN} strokeWidth="6" opacity={wrong} />
      <g stroke={WARN} strokeWidth="11" strokeLinecap="round" opacity={wrong}><path d="M356,150 L396,190 M396,150 L356,190" /></g>
      <circle cx="220" cy={150 - 100 * run} r="11" fill="#FFFFFF" stroke={CLAUDE.INK} strokeWidth="5" /></svg>,
    <svg key="c" viewBox="0 0 440 396" style={S} preserveAspectRatio="xMidYMid slice"><rect width="440" height="396" fill="#EFE9DA" /><rect y="318" width="440" height="78" fill="#C9D6D8" />
      {[[46, 120, 150], [166, 108, 208], [274, 120, 150]].map(([x, w, h], i) => { const y = 318 - h; const d = `M${x},318 V${y + 40} Q${x + w / 2},${y - 34} ${x + w},${y + 40} V318 Z`; return <g key={i}>
        <path d={d} fill="#DCE6E4" stroke="none" opacity={solid} /><path d={d} fill="none" stroke={CLAUDE.INK} strokeWidth="6" strokeDasharray={solid > 0.95 ? undefined : '12 10'} />
        {[0.25, 0.5, 0.75].map(u => <line key={u} x1={x + w * u} x2={x + w * u} y1={y + 26} y2="318" stroke={CLAUDE.INK} strokeWidth="3" opacity={0.25 + 0.5 * solid} />)}
        <line x1={x} x2={x + w} y1={y + 78} y2={y + 78} stroke={CLAUDE.INK} strokeWidth="3" opacity={0.25 + 0.5 * solid} /></g>; })}
      <path d="M40,350 H180 M230,366 H400" stroke="#FFFFFF" strokeWidth="6" opacity={solid} /></svg>];
  return (
    <Stage title={title} titleP={titleP} source={source} sourceP={sourceP}>
      {[cues[0], cues[1], cues[3]].map((c, i) => <Card key={i} b={bx(i)} o={reveal(c)}>{pics[i]}
        {pv ? <div style={{ position: 'absolute', left: 476, right: 24, top: 0, bottom: 0, display: 'flex', alignItems: 'center', fontFamily: SANS, fontSize: 72, lineHeight: 1.1, color: CLAUDE.INK }}>{words[i][2]}</div>
          : <><T x={32} y={466} size={50} bold>{words[i][0]}</T><T x={32} y={540} w={492} size={44}>{words[i][1]}</T></>}</Card>)}
    </Stage>
  );
};
export const AstraVideo = withCtx(VideoInner);

// ── 5. AstraUpdates — cues: [first, updates, film, idea, refs, redirect]
export const astraUpdatesSchema = z.object({ ...base });
const UpdatesInner: React.FC<z.infer<typeof astraUpdatesSchema>> = ({ title, titleP, source, sourceP, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const A: Box = pv ? { x: 54, y: 400, w: 972, h: 736 } : { x: 96, y: 190, w: 1000, h: 740 };
  const B: Box = pv ? { x: 54, y: 1160, w: 972, h: 494 } : { x: 1136, y: 190, w: 688, h: 740 };
  const n = 561 * ramp(cues[1], (cues[1] ?? 0) + 2.4);
  const one = reveal(cues[0]);
  const step = pv ? 28 : 28;   // 33 x 17 = 561
  const rows: [string, string][] = [['bulb', 'Chose the ideas'], ['photo', pv ? 'Gave references' : 'Supplied references'], ['refresh', pv ? 'Redid the shots' : 'Redirected the shots']];
  return (
    <Stage title={title} titleP={titleP} source={source} sourceP={sourceP}>
      <Card b={A} o={reveal(0.2)}>
        <T x={36} y={28} size={pv ? 72 : 54} bold>Aftershock</T>
        <svg width={A.w} height={A.h} style={{ position: 'absolute', inset: 0 }}>
          {Array.from({ length: 561 }, (_, i) => { const x = 36 + (i % 33) * step + 10, y = (pv ? 146 : 134) + Math.floor(i / 33) * step + 10; return <circle key={i} cx={x} cy={y} r={10} fill={i < n ? CLAUDE.INK : CLAUDE.PILL} opacity={i < n ? 1 : 0.9} />; })}
          <circle cx={46} cy={(pv ? 156 : 144)} r={10 + 8 * one * (1 - clamp01(n / 20))} fill={CLAUDE.SPARK} opacity={one} />
        </svg>
        <T x={36} y={pv ? 638 : 640} size={pv ? 72 : 54}>{n < 1 ? <span style={{ opacity: one }}>1 prompt</span> : <>1 prompt, then {fmt(n)} updates</>}</T>
      </Card>
      <Card b={B} o={reveal(cues[2])}>
        <T x={36} y={28} w={B.w - 60} size={pv ? 72 : 54} bold>{pv ? 'The launch film' : 'OpenAI’s launch film'}</T>
        {!pv && <T x={36} y={104} size={44} soft>Made with Astra. A person:</T>}
        {rows.map(([ic, l], i) => <div key={i} style={{ position: 'absolute', left: 36, right: 36, top: pv ? 128 + i * 116 : 212 + i * 164, display: 'flex', alignItems: 'center', gap: 26, fontFamily: SANS, fontSize: pv ? 72 : 50, color: CLAUDE.INK, whiteSpace: 'nowrap', ...rise(reveal(cues[3 + i])) }}>
          <Ico n={ic} size={pv ? 84 : 80} sw={2} />{l}</div>)}
      </Card>
    </Stage>
  );
};
export const AstraUpdates = withCtx(UpdatesInner);

// ── 6. AstraLimits — cues: [parrot, built, nolegs, test, now, before]
export const astraLimitsSchema = z.object({ ...base });
const LimitsInner: React.FC<z.infer<typeof astraLimitsSchema>> = ({ title, titleP, source, sourceP, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const A: Box = pv ? { x: 54, y: 400, w: 972, h: 620 } : { x: 96, y: 190, w: 800, h: 740 };
  const B: Box = pv ? { x: 54, y: 1050, w: 972, h: 600 } : { x: 936, y: 190, w: 888, h: 740 };
  const out = ramp((cues[1] ?? 0) + 0.8, (cues[2] ?? 0) + 0.3);
  const legs = reveal(cues[2]);
  const W = 1.55 - 0.55 * out;
  const barW = pv ? 640 : 610;
  const bar = (v: number, c?: number) => barW * v / 30 * ramp(c, (c ?? 0) + 1);
  const rowY = pv ? [210, 390] : [260, 480];
  return (
    <Stage title={title} titleP={titleP} source={source} sourceP={sourceP}>
      <Card b={A} o={reveal(cues[0])} style={{ background: '#E9EFE6' }}>
        <svg viewBox="0 0 800 560" width={A.w} height={pv ? 510 : 600} preserveAspectRatio="xMidYMid meet" style={{ position: 'absolute', left: 0, top: 0 }}>
          <g transform={`translate(400 ${250 - 30 * out}) scale(${W}) translate(-400 -210)`} stroke={CLAUDE.INK} strokeWidth="6" strokeLinejoin="round" strokeLinecap="round">
            <path d="M300,350 C270,210 320,80 410,80 C500,80 530,210 505,350 Z" fill="#8FA66B" />
            <path d="M318,350 C300,270 330,190 372,180 C392,240 380,310 366,350 Z" fill="#74894F" />
            {[[430, 230], [470, 260], [425, 290], [465, 320], [410, 330]].map(([x, y], i) => <path key={i} d={`M${x - 14},${y} q14,16 28,0`} fill="none" strokeWidth="5" />)}
            <circle cx="425" cy="146" r="38" fill="#C6D19F" /><circle cx="428" cy="146" r="13" fill={CLAUDE.INK} /><circle cx="433" cy="141" r="4" fill="#FFF" stroke="none" />
            <path d="M478,140 C520,136 528,170 500,194 C492,178 480,172 468,172 Z" fill="#CFC9B8" />
            <g opacity={legs} strokeDasharray="10 10" fill="none" stroke={WARN}><path d="M372,362 V430 M348,446 L372,430 L396,446 M440,362 V430 M416,446 L440,430 L464,446" /></g>
            <rect x="222" y="52" width="356" height="298" rx="6" fill="none" stroke={CLAUDE.SPARK} strokeWidth="7" opacity={out} />
          </g>
        </svg>
        <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: pv ? 126 : 150, background: CLAUDE.CARD, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontSize: pv ? 72 : 48, color: CLAUDE.INK, whiteSpace: 'nowrap' }}>
          {pv ? (legs > 0.5 ? 'Out of shot: no legs' : 'A 3D parrot') : (legs > 0.5 ? 'Outside the shot: no legs' : 'Asked for: a realistic 3D parrot')}</div>
      </Card>
      <Card b={B} o={reveal(cues[3])}>
        <T x={40} y={32} w={B.w - 70} size={pv ? 72 : 54} bold>{pv ? 'Blocked, but kept going' : 'Blocked, and should have stopped. How often it kept going:'}</T>
        {([['GPT-6.3 Astra', 29.3, cues[4], true], ['GPT-6.2 Astra', 17.4, cues[5], false]] as [string, number, number | undefined, boolean][]).map(([l, v, c, hot], i) => <div key={i} style={{ position: 'absolute', left: 40, top: rowY[i] }}>
          {!pv && <div style={{ fontFamily: SANS, fontSize: 46, color: CLAUDE.INK, marginBottom: 12 }}>{l}</div>}
          <div style={{ display: 'flex', alignItems: 'center', gap: 22 }}>
            {pv && <div style={{ width: 130, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK }}>{l.slice(4, 7)}</div>}
            <div style={{ width: barW * (pv ? 0.78 : 1), height: pv ? 110 : 100, background: CLAUDE.FOOTER, borderRadius: 10 }}><div style={{ width: bar(v, c) * (pv ? 0.78 : 1), height: '100%', background: hot ? CLAUDE.SPARK : CLAUDE.GHOST, borderRadius: 10 }} /></div>
            <div style={{ fontFamily: SANS, fontSize: pv ? 80 : 64, color: CLAUDE.INK, fontWeight: 600, opacity: reveal(c) }}>{v}%</div></div></div>)}
      </Card>
    </Stage>
  );
};
export const AstraLimits = withCtx(LimitsInner);

// ── 7. AstraIndex — cues: [projects, oct, now, astra, excluded]
export const astraIndexSchema = z.object({ ...base });
const IndexInner: React.FC<z.infer<typeof astraIndexSchema>> = ({ title, titleP, source, sourceP, cues }) => {
  const { portrait: pv, reveal, ramp, t } = useClock();
  const cols = pv ? 20 : 20, step = pv ? 47 : 53, r = pv ? 18 : 20;
  const G: Box = pv ? { x: 54, y: 410, w: 972, h: 12 * 47 + 40 } : { x: 96, y: 210, w: 20 * 53 + 40, h: 12 * 53 + 44 };
  const show = 240 * ramp((cues[0] ?? 0) - 0.3, (cues[0] ?? 0) + 1.2);
  const six = 6 * ramp(cues[1], (cues[1] ?? 0) + 1), more = 121 * ramp(cues[2], (cues[2] ?? 0) + 2.2);
  const n = six + more, late = t >= (cues[2] ?? 1e9);
  const RX = 1250, rw = 574;
  const pct = late ? 2.5 + 50.42 * ramp(cues[2], (cues[2] ?? 0) + 2.2) : 2.5;
  return (
    <Stage title={title} titleP={titleP} source={source} sourceP={sourceP}>
      <Card b={G}><svg width={G.w} height={G.h}>{Array.from({ length: 240 }, (_, i) => i < show ? <circle key={i} cx={(pv ? 20 : 22) + (i % cols) * step + step / 2 - 1} cy={22 + Math.floor(i / cols) * step + step / 2} r={r} fill={i < n ? CLAUDE.SPARK : CLAUDE.PILL} stroke={i < n ? 'none' : '#CFC9B8'} strokeWidth={2} /> : null)}</svg></Card>
      {!pv && <T x={96} y={912} size={44} o={reveal(cues[0])}>One dot is one real project. Filled: a client would accept it.</T>}
      {pv ? <>
        <T x={54} y={1040} size={150} serif o={reveal(cues[1])}>{pct.toFixed(late ? 2 : 1)}%</T>
        <T x={610} y={1064} w={430} size={72} o={reveal(cues[1])}>{late ? <>Claude<br />Opus 5.6</> : <>Best AI,<br />Oct 2025</>}</T>
        <T x={54} y={1254} size={72} o={reveal(cues[3])}>Older Astra: 20.83%</T>
        <T x={54} y={1342} size={72} o={reveal(cues[3])}>Newest: not listed yet</T>
        <T x={54} y={1470} w={972} size={72} o={reveal(cues[4])}>Not tested: physical work, dealing with clients</T>
      </> : <>
        <T x={RX} y={196} size={150} serif o={reveal(cues[1])}>{pct.toFixed(late ? 2 : 1)}%</T>
        <div style={{ position: 'absolute', left: RX, top: 372, display: 'flex', alignItems: 'center', gap: 16, fontFamily: SANS, fontSize: 46, color: CLAUDE.INK, whiteSpace: 'nowrap', ...rise(reveal(cues[1])) }}>
          {late ? <><Logo n="claude" w={52} h={52} />Claude Opus 5.6, now</> : 'Best AI, October 2025'}</div>
        <div style={{ position: 'absolute', left: RX, top: 478, width: rw, ...rise(reveal(cues[3])) }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 16, fontFamily: SANS, fontSize: 46, color: CLAUDE.INK, whiteSpace: 'nowrap' }}><Logo n="openai" w={48} h={48} />GPT-6 Astra: 20.83%</div>
          <div style={{ fontFamily: SANS, fontSize: 46, color: CLAUDE.INK, marginTop: 14, whiteSpace: 'nowrap' }}>GPT-6.3 Astra: not listed</div></div>
        <div style={{ ...cardStyle, position: 'absolute', left: RX, top: 670, width: rw, padding: '24px 30px', fontFamily: SANS, fontSize: 46, lineHeight: 1.2, color: CLAUDE.INK, ...rise(reveal(cues[4])) }}>
          <b style={{ fontWeight: 600 }}>Not tested:</b> physical work, or dealing with clients directly</div>
      </>}
    </Stage>
  );
};
export const AstraIndex = withCtx(IndexInner);

// ── 8. AstraJobs — cues: [noloss, young, nineteen, hiring, helps]
export const astraJobsSchema = z.object({ ...base });
const JobsInner: React.FC<z.infer<typeof astraJobsSchema>> = ({ title, titleP, source, sourceP, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const A: Box = pv ? { x: 54, y: 550, w: 972, h: 680 } : { x: 96, y: 310, w: 1010, h: 620 };
  const base0 = pv ? 520 : 500, H = pv ? 380 : 370;
  const drop = 0.19 * ramp(cues[2], (cues[2] ?? 0) + 1.2);
  const up = ramp(cues[1], (cues[1] ?? 0) + 1);
  const x1 = pv ? 60 : 80, x2 = pv ? 340 : 360, bw = pv ? 240 : 220;
  const top = base0 - H * up, top2 = base0 - H * up * (1 - drop);
  return (
    <Stage title={title} titleP={titleP} source={source} sourceP={sourceP}>
      <div style={{ position: 'absolute', display: 'flex', alignItems: 'center', gap: 22, fontFamily: SANS, color: CLAUDE.INK, whiteSpace: 'nowrap', ...(pv ? { left: 54, top: 420, fontSize: 72 } : { left: 96, top: 186, fontSize: 60 }), ...rise(reveal(cues[0])) }}>
        <Ico n="circle-check" size={pv ? 80 : 68} color={OK} sw={3} />{pv ? 'No widespread job loss' : 'No sign of widespread, economy-wide job loss'}</div>
      <Card b={A} o={reveal(cues[1])}>
        <svg width={A.w} height={A.h} style={{ position: 'absolute', inset: 0 }}>
          <rect x={x1} y={top} width={bw} height={base0 - top} rx={8} fill="#CFC9B8" />
          <rect x={x2} y={top2} width={bw} height={base0 - top2} rx={8} fill={CLAUDE.INK_SOFT} />
          <rect x={x2} y={top} width={bw} height={Math.max(0, top2 - top)} rx={4} fill={CLAUDE.SPARK} fillOpacity={0.3} stroke={CLAUDE.SPARK} strokeWidth={5} opacity={drop > 0.01 ? 1 : 0} />
          <line x1={x1 - 20} x2={x2 + bw + 20} y1={base0} y2={base0} stroke={CLAUDE.INK} strokeWidth={5} />
        </svg>
        <T x={x1 - 30} y={base0 + 20} w={bw + 60} size={pv ? 72 : 44} align="center">{pv ? 'Peers' : 'Expected'}</T>
        <T x={x2 - 30} y={base0 + 20} w={bw + 60} size={pv ? 72 : 44} align="center">Actual</T>
        <T x={pv ? 620 : 640} y={pv ? 96 : 96} size={pv ? 130 : 130} serif o={reveal(cues[2])}>−19%</T>
        <T x={pv ? 620 : 640} y={pv ? 260 : 256} w={pv ? 340 : 350} size={pv ? 72 : 46}>{pv ? <>ages<br />22–25</> : 'ages 22 to 25, in the jobs most exposed to AI'}</T>
        <T x={pv ? 620 : 640} y={pv ? 440 : 452} w={pv ? 340 : 350} size={pv ? 72 : 46} bold o={reveal(cues[3])}>{pv ? 'Fewer hired' : 'Mostly fewer people hired'}</T>
      </Card>
      {([['trending-down', pv ? 'AI replaces tasks: down' : 'AI substitutes for tasks', 'Fewer jobs', WARN, cues[3]], ['trending-up', pv ? 'AI helps: flat or up' : 'AI helps people', 'Flat or growing', OK, cues[4]]] as [string, string, string, string, number | undefined][]).map(([ic, a, b, c, q], i) =>
        <Card key={i} b={pv ? { x: 54, y: 1260 + i * 200, w: 972, h: 180 } : { x: 1146, y: 310 + i * 320, w: 678, h: 300 }} o={reveal(q)}>
          <div style={{ position: 'absolute', inset: 0, padding: pv ? '0 30px' : '0 44px', display: 'flex', alignItems: 'center', gap: pv ? 24 : 34, fontFamily: SANS, color: CLAUDE.INK }}>
            <Ico n={ic} size={pv ? 92 : 116} color={c} sw={2.6} />
            {pv ? <div style={{ fontSize: 72, whiteSpace: 'nowrap', letterSpacing: -1 }}>{a}</div> : <div><div style={{ fontSize: 46, color: CLAUDE.INK_SOFT }}>{a}</div><div style={{ fontSize: 62, fontWeight: 600, marginTop: 8 }}>{b}</div></div>}</div></Card>)}
    </Stage>
  );
};
export const AstraJobs = withCtx(JobsInner);

// ── 9. AstraFrontier — cues: [pattern, q1..q5, later, quote]
export const astraFrontierSchema = z.object({ ...base, steps: z.array(z.string()).default([]), quote: z.string().default(''), by: z.string().default('') });
const FrontierInner: React.FC<z.infer<typeof astraFrontierSchema>> = ({ title, titleP, source, sourceP, steps, quote, by, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const n = steps.length || 1;
  const q = ramp((cues[2] ?? 0) - 1, cues[2]) * 0.4 + ramp(cues[6], (cues[6] ?? 0) + 1.6) * 0.14;
  const gx = 96, gw = 1728, cw = (gw - (n - 1) * 24) / n;
  const rowH = 118, gy = 500;
  return (
    <Stage title={title} titleP={titleP} source={source} sourceP={sourceP}>
      {pv ? <>
        <T x={54} y={410} size={72} soft o={reveal(cues[0])}>Easy to check</T>
        <div style={{ position: 'absolute', left: 54, width: 972, top: gy, height: n * (rowH + 14) * q * 1.0, background: CLAUDE.SPARK, opacity: 0.26, borderRadius: 20 }} />
        {steps.map((s, i) => <div key={i} style={{ position: 'absolute', left: 74, width: 932, top: gy + 7 + i * (rowH + 14), height: rowH, ...cardStyle, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, whiteSpace: 'nowrap', ...rise(reveal(cues[1 + i])) }}>{s}</div>)}
        <T x={54} y={gy + n * (rowH + 14) + 10} w={972} size={72} soft align="right" o={reveal(cues[0])}>Hard to check</T>
        <div style={{ ...cardStyle, position: 'absolute', left: 54, width: 972, top: 1270, height: 390, padding: '24px 36px', fontFamily: SERIF, fontSize: 92, lineHeight: 1.02, color: CLAUDE.INK, display: 'flex', alignItems: 'center', ...rise(reveal(cues[7])) }}>
          <div>{quote}</div></div>
      </> : <>
        <T x={gx} y={196} size={50} o={reveal(cues[0])}>Easy to check: AI gets there first</T>
        <T x={gx} y={196} w={gw} size={50} align="right" o={reveal(cues[0])}>Hard to check: later</T>
        <div style={{ position: 'absolute', left: gx, top: 286, height: 300, width: gw * q, background: CLAUDE.SPARK, opacity: 0.26, borderRadius: 24 }} />
        {steps.map((s, i) => <div key={i} style={{ position: 'absolute', left: gx + i * (cw + 24), width: cw, top: 316, height: 240, ...cardStyle, padding: 20, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', fontFamily: SERIF, fontSize: 60, lineHeight: 1.08, color: CLAUDE.INK, ...rise(reveal(cues[1 + i])) }}>{s}</div>)}
        <div style={{ ...cardStyle, position: 'absolute', left: gx, width: gw, top: 634, height: 296, padding: '0 60px', display: 'flex', flexDirection: 'column', justifyContent: 'center', ...rise(reveal(cues[7])) }}>
          <div style={{ fontFamily: SERIF, fontSize: 76, lineHeight: 1.08, color: CLAUDE.INK, textWrap: 'balance' }}>{quote}</div>
          <div style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.INK_SOFT, marginTop: 18 }}>{by}</div></div>
      </>}
    </Stage>
  );
};
export const AstraFrontier = withCtx(FrontierInner);
