/**
 * Yolo.tsx — reel-local, DUAL-ASPECT Remotion components for
 * claude-hai-yolo ("YOLO: How AI Spots Every Object in Real Time", @HumanitariansAI).
 *
 * Same contract as Gans.tsx (stage helpers from JevExplainer.tsx): each component lays out natively
 * for 16:9 (<Name>) and 9:16 (<Name>916) — never a crop — and every motion is a pure function of
 * progress, conformed via `durationSeconds`. Every computed number and every box on screen comes from
 * ./yoloData.ts, GENERATED from the reel's evidence/yolo_toy.json (seeded numpy run of YOLO v1's
 * bookkeeping: grid, toy detections, IoU, non-max suppression, a flock of birds, ms per frame).
 * Cited numbers (≈2,000 R-CNN regions, 45 / 155 fps) are labelled with their source.
 * The street and the birds are DRAWINGS: people are faceless silhouettes.
 *
 *   YoHook   — drawn street; the five kept boxes snap on; a 30 fps frame counter
 *   YoOld    — R-CNN: ≈2,000 proposed regions, checked one at a time
 *   YoIdea   — the 2015 paper; whole image → one network → every box, one pass
 *   YoGrid   — 7 × 7 grid, responsible cells, what one cell predicts, 7 × 7 × 30 = 1,470
 *   YoNms    — 21 toy detections → IoU → non-max suppression → 5 kept, 16 dropped
 *   YoSpeed  — 45 and 155 fps against a 30 fps live-video line; ms per frame
 *   YoCatch  — a flock of 14 birds in 4 cells, at most 8 findable; where YOLO is used
 *   YoClose  — 2020: Redmon steps away; who is watching?
 */
import React from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame } from 'remotion';
import { z } from 'zod';
import { CLAUDE } from './tokens/claude';
import { SERIF, SANS, MONO, ACC_TEXT, ramp, ease, useStage, durMeta, Bug, Title, Spark, Card } from './JevExplainer';
import { YO } from './yoloData';

const W = (P: boolean) => (P ? 1080 : 1920);
const H = (P: boolean) => (P ? 1920 : 1080);
const fmtInt = (n: number) => Math.round(n).toLocaleString('en-US');

type Box = readonly [number, number, number, number];
type Det = { id: number; obj: number; label: string; box: Box; conf: number; kept: boolean; iou_gt: number };
const IMG = YO.img as number;
const GRID = YO.S as number;
const CELL = YO.cell as number;
const DETS = YO.detections as unknown as Det[];
const KEPT = DETS.filter((d) => d.kept);
const OBJ = YO.objects as unknown as { label: string; box: Box }[];
const RESP = YO.responsible as unknown as { label: string; cell: [number, number] }[];
const BIRDS = YO.birds as unknown as [number, number][];
const FLOCK = YO.flock_cells as unknown as { row: number; col: number; birds: number }[];
const DROPPED = YO.dropped as unknown as { id: number; by: number; iou: number }[];

// scene palette (drawn street; mid tones so the boxes and labels stay the strongest marks)
// GATE T reads anything within 48 RGB of INK or MUTE as text, so the drawing stays out of that band:
// road lighter than MUTE, line art in a warm brown (> 48 from both), people in browns.
const SKY = '#FFFFFF', BLD = '#A39B86', WIN = '#DCD6C6', WALK = '#D8D2C2', ROAD = '#888273', LINE = '#8A4A2E';

const hash = (s: number) => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

const Pill: React.FC<{ text: string; size: number; a?: number; accent?: boolean; fill?: string; style?: React.CSSProperties }> = ({ text, size, a = 1, accent, fill, style }) => (
  <span style={{
    display: 'inline-block', padding: `${size * 0.16}px ${size * 0.42}px`, borderRadius: size, boxSizing: 'border-box',
    background: fill ?? (accent ? ACC_TEXT : CLAUDE.INK),
    fontFamily: SANS, fontSize: size, lineHeight: 1.1, color: CLAUDE.CARD, opacity: a, whiteSpace: 'nowrap', ...style,
  }}>{text}</span>
);

const Label: React.FC<{ text: string; size: number; style?: React.CSSProperties; color?: string; serif?: boolean }> = ({ text, size, style, color, serif }) => (
  <div style={{ position: 'absolute', fontFamily: serif ? SERIF : SANS, fontSize: size, lineHeight: 1.15, color: color ?? CLAUDE.INK, ...style }}>{text}</div>
);

const Arrow: React.FC<{ size?: number; color?: string }> = ({ size = 1, color }) => (
  <svg viewBox="0 0 20 16" style={{ width: `${size}em`, height: `${size * 0.8}em`, verticalAlign: '-0.05em', overflow: 'visible', color: color ?? CLAUDE.INK, flex: 'none' }}>
    <path d="M1 8H18M11 1.5L18 8L11 14.5" fill="none" stroke="currentColor" strokeWidth={2} strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

// structured fraction (MATH-TYPESETTING: a real stacked fraction, not a slash string)
const Frac: React.FC<{ num: string; den: string; size: number; color?: string }> = ({ num, den, size, color }) => (
  <span style={{ display: 'inline-flex', flexDirection: 'column', alignItems: 'center', verticalAlign: 'middle', fontFamily: SERIF, fontSize: size, lineHeight: 1.1, color: color ?? CLAUDE.INK, margin: '0 0.2em' }}>
    <span style={{ padding: '0 0.15em' }}>{num}</span>
    <span style={{ alignSelf: 'stretch', borderTop: `${Math.max(3, size * 0.05)}px solid ${color ?? CLAUDE.INK}` }} />
    <span style={{ padding: '0 0.15em' }}>{den}</span>
  </span>
);

// ---------------------------------------------------------------------------
// drawn objects (image coordinates, 448 × 448)
// ---------------------------------------------------------------------------
const Car: React.FC<{ b: Box; fill: string }> = ({ b, fill }) => {
  const [x1, y1, x2, y2] = b; const w = x2 - x1, h = y2 - y1;
  const wy = y2 - h * 0.16, wr = h * 0.16;
  return (
    <g>
      <path d={`M${x1 + w * 0.2} ${y1 + h * 0.4} L${x1 + w * 0.3} ${y1 + 4} Q${x1 + w * 0.32} ${y1} ${x1 + w * 0.36} ${y1} L${x2 - w * 0.3} ${y1} Q${x2 - w * 0.26} ${y1} ${x2 - w * 0.24} ${y1 + 4} L${x2 - w * 0.14} ${y1 + h * 0.4}Z`} fill={fill} stroke={LINE} strokeWidth={2.5} />
      <rect x={x1 + w * 0.33} y={y1 + h * 0.08} width={w * 0.15} height={h * 0.26} rx={3} fill={BLD} />
      <rect x={x1 + w * 0.51} y={y1 + h * 0.08} width={w * 0.16} height={h * 0.26} rx={3} fill={BLD} />
      <rect x={x1} y={y1 + h * 0.38} width={w} height={h * 0.46} rx={12} fill={fill} stroke={LINE} strokeWidth={2.5} />
      <rect x={x2 - 14} y={y1 + h * 0.48} width={10} height={8} rx={2} fill={ACC_TEXT} />
      {[x1 + w * 0.22, x2 - w * 0.22].map((cx) => (
        <g key={cx}><circle cx={cx} cy={wy} r={wr} fill={LINE} /><circle cx={cx} cy={wy} r={wr * 0.4} fill={CLAUDE.GHOST} /></g>
      ))}
    </g>
  );
};

// a faceless silhouette — never a face
const Person: React.FC<{ b: Box; fill: string }> = ({ b, fill }) => {
  const [x1, y1, x2, y2] = b; const w = x2 - x1, h = y2 - y1; const cx = (x1 + x2) / 2;
  const r = Math.min(w * 0.36, h * 0.085);
  return (
    <g fill={fill}>
      <circle cx={cx} cy={y1 + r + 1} r={r} />
      <rect x={x1 + w * 0.12} y={y1 + r * 2 + 4} width={w * 0.76} height={h * 0.42} rx={w * 0.3} />
      <rect x={cx - w * 0.3} y={y1 + h * 0.55} width={w * 0.24} height={h * 0.45} rx={w * 0.1} />
      <rect x={cx + w * 0.06} y={y1 + h * 0.55} width={w * 0.24} height={h * 0.45} rx={w * 0.1} />
    </g>
  );
};

const Bike: React.FC<{ b: Box }> = ({ b }) => {
  const [x1, y1, x2, y2] = b; const w = x2 - x1, h = y2 - y1;
  const r = h * 0.3, ly = y2 - r - 2, lx = x1 + r + 2, rx = x2 - r - 2, my = y1 + h * 0.3;
  return (
    <g fill="none" stroke={LINE} strokeWidth={4} strokeLinecap="round" strokeLinejoin="round">
      <circle cx={lx} cy={ly} r={r} /><circle cx={rx} cy={ly} r={r} />
      <path d={`M${lx} ${ly} L${x1 + w * 0.42} ${my} L${x1 + w * 0.7} ${my} L${rx} ${ly} M${x1 + w * 0.42} ${my} L${x1 + w * 0.52} ${ly} L${x1 + w * 0.7} ${my} M${x1 + w * 0.38} ${y1 + h * 0.16} L${x1 + w * 0.48} ${y1 + h * 0.16} M${x1 + w * 0.7} ${my} L${x1 + w * 0.74} ${y1 + 4}`} />
    </g>
  );
};

const StreetArt: React.FC = () => (
  <g>
    <rect width={IMG} height={IMG} fill={SKY} />
    {[[0, 70, 90], [94, 34, 106], [204, 96, 96], [304, 52, 144]].map(([x, top, w], i) => (
      <g key={i}>
        <rect x={x} y={top} width={w} height={215 - top} fill={BLD} />
        {Array.from({ length: Math.floor((200 - top) / 30) }, (_, r) => Array.from({ length: Math.floor(w / 28) }, (_, c) => (
          <rect key={`${r}-${c}`} x={x + 10 + c * 28} y={top + 12 + r * 30} width={14} height={16} fill={WIN} />
        )))}
      </g>
    ))}
    <rect y={215} width={IMG} height={47} fill={WALK} />
    <rect y={262} width={IMG} height={IMG - 262} fill={ROAD} />
    {Array.from({ length: 8 }, (_, i) => <rect key={i} x={i * 58 + 10} y={414} width={30} height={6} fill={WIN} />)}
    <Bike b={OBJ[4].box} />
    <Person b={OBJ[2].box} fill="#8A4A2E" />
    <Person b={OBJ[3].box} fill="#B0643F" />
    <Car b={OBJ[0].box} fill="#F2EEE3" />
    <Car b={OBJ[1].box} fill="#C9BFA8" />
  </g>
);

const bird = (x: number, y: number, k: number) =>
  `M${x - 6} ${y - 1 + (k % 2)} Q${x - 3} ${y - 5} ${x} ${y} Q${x + 3} ${y - 5} ${x + 6} ${y - 1 + (k % 2)}`;
const SkyArt: React.FC = () => (
  <g>
    <rect width={IMG} height={IMG} fill={SKY} />
    {[[0, 330, 70], [74, 300, 60], [138, 350, 90], [232, 310, 70], [306, 340, 60], [370, 290, 78]].map(([x, top, w], i) => (
      <rect key={i} x={x} y={top} width={w} height={IMG - top} fill={BLD} />
    ))}
    <rect y={420} width={IMG} height={28} fill={ROAD} />
    {BIRDS.map(([x, y], k) => <path key={k} d={bird(x, y, k)} fill="none" stroke={CLAUDE.INK} strokeWidth={2.6} strokeLinecap="round" />)}
  </g>
);

// the 448 × 448 image placed on the stage; children draw in image coordinates
const Frame: React.FC<{ x: number; y: number; size: number; a?: number; sky?: boolean; children?: React.ReactNode; id: string }> = ({ x, y, size, a = 1, sky, children, id }) => (
  <svg viewBox={`0 0 ${IMG} ${IMG}`} width={size} height={size} style={{ position: 'absolute', left: x, top: y, opacity: a, overflow: 'visible' }}>
    <defs><clipPath id={id}><rect width={IMG} height={IMG} rx={10} /></clipPath></defs>
    <g clipPath={`url(#${id})`}>{sky ? <SkyArt /> : <StreetArt />}</g>
    <rect width={IMG} height={IMG} rx={10} fill="none" stroke={CLAUDE.BORDER} strokeWidth={3} />
    {children}
  </svg>
);

const BoxMark: React.FC<{ b: Box; sw: number; color?: string; a?: number; label?: string; fs?: number; scale?: number; inside?: boolean }> = ({ b, sw, color, a = 1, label, fs = 16, scale = 1, inside }) => {
  const [x1, y1, x2, y2] = b;
  const cx = (x1 + x2) / 2, cy = (y1 + y2) / 2;
  const lw = label ? label.length * fs * 0.56 + fs * 0.7 : 0;
  // cars carry their label INSIDE the box: above it, the bike's box would cover it
  const ly = inside || y1 - fs * 1.4 < 2 ? y1 + sw / 2 + 1 : y1 - fs * 1.4;
  const lx = Math.min(Math.max(x1 - sw / 2, 2), IMG - lw - 2);
  return (
    <g opacity={a} transform={`translate(${cx} ${cy}) scale(${scale}) translate(${-cx} ${-cy})`}>
      <rect x={x1} y={y1} width={x2 - x1} height={y2 - y1} fill="none" stroke={color ?? ACC_TEXT} strokeWidth={sw} />
      {label && <g>
        <rect x={lx} y={ly} width={lw} height={fs * 1.4} rx={3} fill={ACC_TEXT} />
        <text x={lx + fs * 0.35} y={ly + fs * 1.05} fontFamily={SANS} fontSize={fs} fill={CLAUDE.CARD}>{label}</text>
      </g>}
    </g>
  );
};

const GridLines: React.FC<{ a: number; sw?: number; color?: string }> = ({ a, sw = 1.6, color }) => (
  <g opacity={a} stroke={color ?? CLAUDE.INK} strokeWidth={sw}>
    {Array.from({ length: GRID - 1 }, (_, i) => (i + 1) * CELL).map((v) => (
      <React.Fragment key={v}><line x1={v} y1={0} x2={v} y2={IMG} /><line x1={0} y1={v} x2={IMG} y2={v} /></React.Fragment>
    ))}
  </g>
);

const detLabel = (d: Det) => `${d.label} ${d.conf.toFixed(2)}`;
const tally = () => {
  const c: Record<string, number> = {};
  KEPT.forEach((d) => { c[d.label] = (c[d.label] ?? 0) + 1; });
  return c;
};

// shared layout: the image on the left (16:9) or on top (9:16), a panel beside / below
const layout = (P: boolean, S: { x: number; w: number; r: number }, sz16 = 700, sz916 = 800, top16 = 200, top916 = 290) => {
  const size = P ? sz916 : sz16;
  const fx = P ? S.x + (S.w - size) / 2 : S.x, fy = P ? top916 : top16;
  const px = P ? S.x : S.x + size + 70, pw = P ? S.w : S.r - px;
  const py = P ? fy + size + 30 : top16;
  return { size, fx, fy, px, pw, py };
};

// ===========================================================================
// YoHook — B02
// ===========================================================================
export const yoHookSchema = z.object({
  title: z.string().default('Every object, every frame'),
  rate: z.string().default('30 frames every second'),
  question: z.string().default('How so fast?'),
  note: z.string().default('drawn scene · boxes from our toy run'),
  sparkLine: z.string().default('Every object, every frame.'),
  durationSeconds: z.number().optional(),
});
export const yoHookMeta = durMeta(3.95);
export const YoHook: React.FC<z.infer<typeof yoHookSchema>> = ({ title, rate, question, note, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const frame = useCurrentFrame();
  const L = layout(P, S, 720, 760, 190, 280);
  const order = [...KEPT].sort((a, b) => a.box[0] - b.box[0]);
  const snap = (i: number) => ramp(t, 0.1 + i * 0.06, 0.16 + i * 0.06);
  const cIn = ease(ramp(t, 0.36, 0.44));
  const qIn = ease(ramp(t, 0.62, 0.7));
  const tl = tally();
  const counts = [`${tl.car ?? 0} cars`, `${tl.person ?? 0} people`, `${tl.bike ?? 0} bike`];
  const fs = P ? 20 : 19;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Frame id="hk" x={L.fx} y={L.fy} size={L.size} a={ease(ramp(t, 0, 0.08))}>
        {order.map((d, i) => {
          const s = snap(i);
          return <BoxMark key={d.id} b={d.box} sw={4} a={s > 0 ? 1 : 0} scale={1 + (1 - ease(s)) * 0.25} label={detLabel(d)} fs={fs} inside={d.label === 'car'} />;
        })}
      </Frame>
      <div style={{ position: 'absolute', left: L.px, top: L.py + (P ? 0 : 20), width: L.pw, display: 'flex', flexDirection: 'column', gap: P ? 14 : 44, alignItems: P ? 'center' : 'flex-start' }}>
        <div style={{ display: 'flex', gap: 18, flexWrap: 'wrap', justifyContent: P ? 'center' : 'flex-start' }}>
          {counts.map((c, i) => <Pill key={c} text={c} size={P ? 46 : 60} a={ease(ramp(t, 0.16 + i * 0.08, 0.22 + i * 0.08))} />)}
        </div>
        <div style={{ opacity: cIn, display: 'flex', alignItems: 'baseline', gap: 24, flexDirection: P ? 'row' : 'column' }}>
          <span style={{ fontFamily: MONO, fontSize: P ? 64 : 120, color: CLAUDE.INK, whiteSpace: 'nowrap', minWidth: P ? 380 : 0 }}>frame {fmtInt(frame + 1)}</span>
          <span style={{ fontFamily: SANS, fontSize: P ? 40 : 56, color: CLAUDE.INK }}>{rate}</span>
        </div>
        {!P && <div style={{ fontFamily: SERIF, fontSize: 180, lineHeight: 1, color: ACC_TEXT, opacity: qIn }}>{question}</div>}
      </div>
      {P && <Label text={question} size={84} serif color={ACC_TEXT} style={{ left: S.x, width: S.w, top: L.py + 148, textAlign: 'center', opacity: qIn }} />}
      <Label text={note} size={P ? 32 : 30} color={CLAUDE.INK_SOFT} style={{ left: L.fx, width: L.size, top: L.fy + L.size + 10, textAlign: P ? 'center' : 'left', opacity: ease(ramp(t, 0.1, 0.2)), display: P ? 'none' : 'block' }} />
      <Spark st={st} text={sparkLine} at={0.8} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// YoOld — B03: R-CNN's ≈2,000 region proposals, checked one at a time
// ===========================================================================
const N_PROP = 2000;
const PROPS: Box[] = Array.from({ length: N_PROP }, (_, i) => {
  const w = 20 + hash(i * 4 + 1) ** 1.6 * 240, h = 20 + hash(i * 4 + 2) ** 1.6 * 220;
  const x = hash(i * 4 + 3) * (IMG - w), y = hash(i * 4 + 4) * (IMG - h);
  return [x, y, x + w, y + h] as const;
});
export const yoOldSchema = z.object({
  title: z.string().default('Before 2015: R-CNN'),
  cite: z.string().default('R-CNN · Girshick et al. · 2014'),
  proposed: z.string().default('regions per image (about)'),
  checked: z.string().default('checked one at a time'),
  cnn: z.string().default('CNN'),
  guess: z.string().default('car? person?'),
  good: z.string().default('accurate'),
  bad: z.string().default('too slow for live video'),
  note: z.string().default('illustration: 2,000 random regions'),
  sparkLine: z.string().default('Two thousand looks.'),
  durationSeconds: z.number().optional(),
});
export const yoOldMeta = durMeta(6.7);
export const YoOld: React.FC<z.infer<typeof yoOldSchema>> = ({ title, cite, proposed, checked, cnn, guess, good, bad, note, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const L = layout(P, S, 700, 660, 190, 280);
  const nProp = Math.round(ease(ramp(t, 0.04, 0.34)) * N_PROP);
  const nChk = Math.floor(ramp(t, 0.36, 0.7) * N_PROP);
  const cur = PROPS[Math.min(N_PROP - 1, nChk)];
  const chkOn = t > 0.36 && t < 0.72;
  const pIn = ease(ramp(t, 0.36, 0.42));
  const vIn = (i: number) => ease(ramp(t, 0.68 + i * 0.05, 0.74 + i * 0.05));
  const num = P ? 96 : 150;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Frame id="old" x={L.fx} y={L.fy} size={L.size} a={ease(ramp(t, 0, 0.06))}>
        {/* brown outlines: INK at half opacity reads as text to GATE T §8.3b; white washes the frame below GATE V contrast */}
        <g fill="none" stroke={LINE} strokeWidth={1.1} opacity={0.35}>
          {PROPS.slice(0, nProp).map((b, i) => <rect key={i} x={b[0]} y={b[1]} width={b[2] - b[0]} height={b[3] - b[1]} />)}
        </g>
        {chkOn && <rect x={cur[0]} y={cur[1]} width={cur[2] - cur[0]} height={cur[3] - cur[1]} fill="none" stroke={ACC_TEXT} strokeWidth={5} />}
      </Frame>
      <div style={{ position: 'absolute', left: L.px, top: L.py + (P ? 0 : 10), width: L.pw, display: 'flex', flexDirection: 'column', gap: P ? 14 : 40, alignItems: P ? 'center' : 'flex-start' }}>
        {!P && <Pill text={cite} size={46} a={ease(ramp(t, 0.02, 0.1))} />}
        <div style={{ display: 'flex', alignItems: 'baseline', gap: 22, justifyContent: P ? 'center' : 'flex-start', width: '100%' }}>
          <span style={{ fontFamily: SERIF, fontSize: num, lineHeight: 1, color: CLAUDE.INK, minWidth: P ? 280 : 420, textAlign: 'right' }}>{fmtInt(nProp)}</span>
          <span style={{ fontFamily: SANS, fontSize: P ? 38 : 48, color: CLAUDE.INK }}>{proposed}</span>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 16, fontSize: P ? 40 : 48, opacity: pIn, justifyContent: P ? 'center' : 'flex-start', whiteSpace: 'nowrap' }}>
          <span style={{ fontFamily: SANS, color: ACC_TEXT, whiteSpace: 'nowrap', minWidth: P ? 250 : 280 }}>region {fmtInt(Math.min(nChk + 1, N_PROP))}</span>
          <Arrow /><Pill text={cnn} size={P ? 40 : 48} /><Arrow />
          <span style={{ fontFamily: SANS, color: CLAUDE.INK, whiteSpace: 'nowrap' }}>{guess}</span>
        </div>
        <div style={{ fontFamily: SANS, fontSize: P ? 38 : 48, color: CLAUDE.INK_SOFT, opacity: pIn }}>{checked}</div>
        <div style={{ display: 'flex', gap: 18, flexWrap: 'wrap', justifyContent: P ? 'center' : 'flex-start' }}>
          <Pill text={`✓ ${good}`} size={P ? 44 : 58} a={vIn(0)} />
          <Pill text={bad} size={P ? 44 : 58} accent a={vIn(1)} />
        </div>
      </div>
      {P && <div style={{ position: 'absolute', left: L.fx + 18, top: L.fy + 18, opacity: ease(ramp(t, 0.02, 0.1)) }}><Pill text={cite} size={34} /></div>}
      <Label text={note} size={P ? 30 : 30} color={CLAUDE.INK_SOFT} style={{ left: L.fx, width: L.size, top: L.fy + L.size + 8, textAlign: P ? 'right' : 'left', opacity: ease(ramp(t, 0.1, 0.2)), display: P ? 'none' : 'block' }} />
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// YoIdea — B04: the paper; one network, one pass
// ===========================================================================
export const yoIdeaSchema = z.object({
  title: z.string().default('You Only Look Once'),
  paper: z.string().default('You Only Look Once: Unified, Real-Time Object Detection'),
  authors: z.string().default('Redmon, Divvala, Girshick, Farhadi'),
  year: z.string().default('2015 · CVPR 2016'),
  net: z.string().default('one network'),
  oldN: z.string().default('2,000'),
  oldL: z.string().default('region checks (about) · R-CNN'),
  newN: z.string().default('1'),
  newL: z.string().default('pass · YOLO'),
  sparkLine: z.string().default('You only look once.'),
  durationSeconds: z.number().optional(),
});
export const yoIdeaMeta = durMeta(5.3);
export const YoIdea: React.FC<z.infer<typeof yoIdeaSchema>> = ({ title, paper, authors, year, net, oldN, oldL, newN, newL, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const pIn = ease(ramp(t, 0.02, 0.12));
  const f = [ease(ramp(t, 0.3, 0.38)), ease(ramp(t, 0.38, 0.46)), ease(ramp(t, 0.46, 0.56))];
  const cIn = (i: number) => ease(ramp(t, 0.62 + i * 0.08, 0.7 + i * 0.08));
  const pw = P ? S.w : 620, ph = P ? 300 : 360, py = P ? 280 : 200;
  const thumb = P ? 260 : 290;
  const fx = P ? S.x : S.x + pw + 60, fw = P ? S.w : S.r - fx, fy = P ? py + ph + 50 : py + (ph - thumb) / 2;
  const cy = P ? fy + thumb + 50 : py + ph + 60, ch = P ? 280 : 300;
  const cw = P ? (S.w - 30) / 2 : (S.w - 40) / 2;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: py, width: pw, height: ph, borderRadius: 14, background: CLAUDE.INK, opacity: pIn,
        boxSizing: 'border-box', padding: P ? '30px 40px' : '40px 44px', display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
        <div style={{ fontFamily: SERIF, fontSize: P ? 56 : 52, lineHeight: 1.12, color: CLAUDE.CARD }}>{paper}</div>
        <div>
          <div style={{ fontFamily: SANS, fontSize: P ? 36 : 34, color: CLAUDE.CARD }}>{authors}</div>
          <div style={{ fontFamily: SANS, fontSize: P ? 36 : 34, color: CLAUDE.CARD, marginTop: 6 }}>{year}</div>
        </div>
      </div>
      <div style={{ position: 'absolute', left: fx, top: fy, width: fw, height: thumb, display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
        <div style={{ position: 'relative', width: thumb, height: thumb, opacity: f[0] }}><Frame id="i1" x={0} y={0} size={thumb} /></div>
        <div style={{ fontSize: P ? 60 : 64, opacity: f[1] }}><Arrow /></div>
        <div style={{ opacity: f[1] }}><Pill text={net} size={P ? 40 : 42} accent /></div>
        <div style={{ fontSize: P ? 60 : 64, opacity: f[2] }}><Arrow /></div>
        <div style={{ position: 'relative', width: thumb, height: thumb, opacity: f[2] }}>
          <Frame id="i2" x={0} y={0} size={thumb}>{KEPT.map((d) => <BoxMark key={d.id} b={d.box} sw={6} />)}</Frame>
        </div>
      </div>
      {[[oldN, oldL], [newN, newL]].map(([n, l], i) => (
        <Card key={l} accent={i === 1} style={{ left: S.x + i * (cw + (P ? 30 : 40)), top: cy, width: cw, height: ch, opacity: cIn(i), padding: P ? '26px 30px' : '30px 44px',
          display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center' }}>
          <span style={{ fontFamily: SERIF, fontSize: P ? 130 : 150, lineHeight: 1, color: i ? ACC_TEXT : CLAUDE.INK }}>{n}</span>
          <span style={{ fontFamily: SANS, fontSize: P ? 38 : 44, color: CLAUDE.INK, textAlign: 'center' }}>{l}</span>
        </Card>
      ))}
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// YoGrid — B05: 7 × 7 grid; responsible cells; what one cell predicts
// ===========================================================================
export const yoGridSchema = z.object({
  title: z.string().default('A 7 × 7 grid'),
  head: z.string().default('each cell predicts'),
  rows: z.array(z.string()).default(['box 1: x, y, w, h + confidence', 'box 2: x, y, w, h + confidence', '20 class scores: car? person? bike? …']),
  totalLabel: z.string().default('numbers per image'),
  sparkLine: z.string().default('One grid, one answer.'),
  durationSeconds: z.number().optional(),
});
export const yoGridMeta = durMeta(4);
export const YoGrid: React.FC<z.infer<typeof yoGridSchema>> = ({ title, head, rows, totalLabel, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const L = layout(P, S, 700, 640, 190, 280);
  const gIn = ease(ramp(t, 0.02, 0.16));
  const cIn = (i: number) => ease(ramp(t, 0.16 + i * 0.04, 0.22 + i * 0.04));
  const zoom = ease(ramp(t, 0.36, 0.44));
  const rIn = (i: number) => ease(ramp(t, 0.42 + i * 0.07, 0.48 + i * 0.07));
  const tIn = ease(ramp(t, 0.66, 0.74));
  const focus = RESP[0];
  const [ts0, ts1, ts2] = YO.tensor_shape as unknown as number[];
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Frame id="gr" x={L.fx} y={L.fy} size={L.size}>
        {RESP.map((r, i) => (
          <rect key={i} x={r.cell[1] * CELL} y={r.cell[0] * CELL} width={CELL} height={CELL} fill={ACC_TEXT} opacity={0.45 * cIn(i)} />
        ))}
        <GridLines a={gIn} sw={2.6} color={CLAUDE.CARD} />
        {OBJ.map((o, i) => (
          <circle key={i} cx={(o.box[0] + o.box[2]) / 2} cy={(o.box[1] + o.box[3]) / 2} r={7} fill={CLAUDE.CARD} stroke={ACC_TEXT} strokeWidth={3} opacity={cIn(i)} />
        ))}
        <rect x={focus.cell[1] * CELL} y={focus.cell[0] * CELL} width={CELL} height={CELL} fill="none" stroke={ACC_TEXT} strokeWidth={6} opacity={zoom} />
      </Frame>
      <div style={{ position: 'absolute', left: L.px, top: L.py + (P ? 0 : 30), width: L.pw, display: 'flex', flexDirection: 'column', gap: P ? 12 : 30 }}>
        <div style={{ opacity: zoom, display: 'flex', alignItems: 'center', gap: 18 }}>
          <Pill text={`cell (${focus.cell[0] + 1}, ${focus.cell[1] + 1})`} size={P ? 40 : 50} accent />
          <span style={{ fontFamily: SERIF, fontSize: P ? 56 : 76, color: CLAUDE.INK }}>{head}</span>
        </div>
        {rows.map((r, i) => (
          <div key={r} style={{ fontFamily: MONO, fontSize: P ? 32 : 40, color: CLAUDE.INK, opacity: rIn(i), paddingLeft: P ? 10 : 10, whiteSpace: 'nowrap' }}>{r}</div>
        ))}
        <div style={{ opacity: tIn, marginTop: P ? 6 : 30, display: 'flex', alignItems: 'baseline', gap: 20, flexWrap: 'wrap' }}>
          <span style={{ fontFamily: SERIF, fontSize: P ? 72 : 110, color: ACC_TEXT, whiteSpace: 'nowrap' }}>{ts0} × {ts1} × {ts2} = {fmtInt(YO.tensor_numbers as number)}</span>
          <span style={{ fontFamily: SANS, fontSize: P ? 38 : 52, color: CLAUDE.INK }}>{totalLabel}</span>
        </div>
      </div>
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// YoNms — B06: IoU and non-max suppression on our 21 toy detections
// ===========================================================================
export const yoNmsSchema = z.object({
  title: z.string().default('Non-max suppression'),
  iouName: z.string().default('IoU'),
  overlap: z.string().default('overlap'),
  union: z.string().default('union'),
  rule: z.string().default('same class, IoU over 0.5 → drop'),
  before: z.string().default('boxes'),
  kept: z.string().default('kept'),
  dropped: z.string().default('dropped'),
  note: z.string().default('toy detections from our numpy run'),
  sparkLine: z.string().default('Keep the surest box.'),
  durationSeconds: z.number().optional(),
});
export const yoNmsMeta = durMeta(5.9);
export const YoNms: React.FC<z.infer<typeof yoNmsSchema>> = ({ title, iouName, overlap, union, rule, before, kept, dropped, note, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const L = layout(P, S, 700, 640, 190, 280);
  const aAll = ease(ramp(t, 0.02, 0.1));
  const pairOn = ramp(t, 0.24, 0.3) * (1 - ramp(t, 0.5, 0.56));
  const kIn = ease(ramp(t, 0.12, 0.2));
  // objects are suppressed one after another, in the order NMS visited them
  const objOrder = [...KEPT].sort((a, b) => b.conf - a.conf).map((d) => d.obj);
  const gone = (d: Det) => 1 - ease(ramp(t, 0.5 + objOrder.indexOf(d.obj) * 0.05, 0.55 + objOrder.indexOf(d.obj) * 0.05));
  const fIn = ease(ramp(t, 0.24, 0.32));
  const rIn = ease(ramp(t, 0.44, 0.5));
  const cntIn = ease(ramp(t, 0.74, 0.8));
  const nDropped = DROPPED.length, nKept = KEPT.length;
  const shownDropped = Math.round(DETS.filter((d) => !d.kept).reduce((s, d) => s + (1 - gone(d)), 0));
  const pair = YO.pair as unknown as { a: number; b: number; iou: number; inter: number; union: number };
  const pa = DETS[pair.a], pb = DETS[pair.b];
  const fs = P ? 19 : 18;
  // the car's own candidates, straight from the run: confidence, IoU with the kept box, verdict
  const carKept = KEPT.find((d) => d.obj === pa.obj)!;
  const carRows = DETS.filter((d) => d.obj === pa.obj).sort((a, b) => b.conf - a.conf).map((d) => {
    const dr = DROPPED.find((x) => x.id === d.id);
    return { d, iou: dr ? dr.iou : null };
  });
  const carGone = 1 - gone(DETS.find((d) => d.obj === carKept.obj && !d.kept)!);
  const tIn = ease(ramp(t, 0.44, 0.5));
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Frame id="nm" x={L.fx} y={L.fy} size={L.size}>
        {DETS.filter((d) => !d.kept).map((d) => {
          const inPair = d.id === pb.id;
          return <BoxMark key={d.id} b={d.box} sw={inPair && pairOn > 0 ? 4 : 2} color={inPair && pairOn > 0 ? CLAUDE.CARD : '#E9A68C'} a={aAll * gone(d) * (pairOn > 0 && !inPair ? 1 - 0.55 * pairOn : 1)} />;
        })}
        {KEPT.map((d) => (
          <BoxMark key={d.id} b={d.box} sw={2 + 3 * kIn} a={aAll * (pairOn > 0 && d.id !== pa.id ? 1 - 0.55 * pairOn : 1)} label={kIn > 0.5 ? detLabel(d) : undefined} fs={fs} inside={d.label === 'car'} />
        ))}
        {pairOn > 0 && (() => {
          const ix1 = Math.max(pa.box[0], pb.box[0]), iy1 = Math.max(pa.box[1], pb.box[1]);
          const ix2 = Math.min(pa.box[2], pb.box[2]), iy2 = Math.min(pa.box[3], pb.box[3]);
          return <rect x={ix1} y={iy1} width={ix2 - ix1} height={iy2 - iy1} fill={ACC_TEXT} opacity={0.35 * pairOn} />;
        })()}
      </Frame>
      <div style={{ position: 'absolute', left: L.px, top: L.py + (P ? 0 : 0), width: L.pw, display: 'flex', flexDirection: 'column', gap: P ? 18 : 26, alignItems: P ? 'center' : 'flex-start' }}>
        <div style={{ opacity: fIn, display: 'flex', alignItems: 'center', flexWrap: 'nowrap', whiteSpace: 'nowrap' }}>
          <span style={{ fontFamily: SERIF, fontSize: P ? 60 : 70, color: P ? ACC_TEXT : CLAUDE.INK }}>{iouName} =</span>
          <Frac num={overlap} den={union} size={P ? 46 : 50} color={P ? ACC_TEXT : undefined} />
          <span style={{ fontFamily: SERIF, fontSize: P ? 60 : 70, color: P ? ACC_TEXT : CLAUDE.INK }}>=</span>
          <Frac num={fmtInt(pair.inter)} den={fmtInt(pair.union)} size={P ? 46 : 50} color={P ? ACC_TEXT : undefined} />
          <span style={{ fontFamily: SERIF, fontSize: P ? 60 : 70, color: ACC_TEXT }}>= {pair.iou.toFixed(2)}</span>
        </div>
        <Pill text={rule} size={P ? 38 : 46} a={rIn} />
        {!P && <div style={{ opacity: tIn, display: 'flex', flexDirection: 'column', gap: 4 }}>
          {carRows.map(({ d, iou }) => (
            <div key={d.id} style={{ fontFamily: MONO, fontSize: 36, whiteSpace: 'pre', color: d.kept ? ACC_TEXT : CLAUDE.INK }}>
              {`car ${d.conf.toFixed(2)}  ${d.kept ? 'most confident → keep' : `IoU ${iou!.toFixed(2)} → ${carGone > 0.5 ? 'dropped' : 'drop?'}`}`}
            </div>
          ))}
        </div>}
        <div style={{ opacity: cntIn, display: 'flex', alignItems: 'baseline', gap: P ? 16 : 22, flexWrap: 'wrap', justifyContent: P ? 'center' : 'flex-start' }}>
          <span style={{ fontFamily: SERIF, fontSize: P ? 84 : 100, color: CLAUDE.INK }}>{DETS.length}</span>
          <span style={{ fontFamily: SANS, fontSize: P ? 38 : 46, color: CLAUDE.INK }}>{before}</span>
          <span style={{ fontSize: P ? 60 : 72 }}><Arrow color={CLAUDE.INK} /></span>
          <span style={{ fontFamily: SERIF, fontSize: P ? 84 : 100, color: ACC_TEXT }}>{nKept}</span>
          <span style={{ fontFamily: SANS, fontSize: P ? 38 : 46, color: ACC_TEXT }}>{kept}</span>
          <span style={{ fontFamily: SANS, fontSize: P ? 38 : 46, color: CLAUDE.INK_SOFT }}>· {Math.max(shownDropped, cntIn > 0.5 ? nDropped : 0)} {dropped}</span>
        </div>
      </div>
      <Label text={note} size={30} color={CLAUDE.INK_SOFT} style={{ left: L.fx, width: L.size, top: L.fy + L.size + 8, textAlign: 'left', opacity: aAll, display: P ? 'none' : 'block' }} />
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// YoSpeed — B07: frames per second vs. the live-video line
// ===========================================================================
export const yoSpeedSchema = z.object({
  title: z.string().default('Frames per second'),
  live: z.string().default('live video · 30 fps'),
  msLabel: z.string().default('ms per frame'),
  cite: z.string().default('Redmon et al. 2016, Table 1 · one Titan X GPU'),
  sparkLine: z.string().default('Faster than live.'),
  durationSeconds: z.number().optional(),
});
export const yoSpeedMeta = durMeta(4.6);
export const YoSpeed: React.FC<z.infer<typeof yoSpeedSchema>> = ({ title, live, msLabel, cite, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const fps = YO.fps as unknown as Record<string, number>;
  const ms = YO.ms_per_frame as unknown as Record<string, number>;
  const names = Object.keys(fps);
  const max = P ? 215 : 170;
  const lx = P ? S.x + 20 : S.x + 330, lw = P ? S.w - 40 : 1160;
  const X = (v: number) => lx + (v / max) * lw;
  const bh = P ? 140 : 150, top = P ? 470 : 300, gap = P ? 270 : 240;
  const grow = (i: number) => ease(ramp(t, 0.12 + i * 0.28, 0.32 + i * 0.28));
  const lIn = ease(ramp(t, 0.02, 0.1));
  const mIn = ease(ramp(t, 0.64, 0.72));
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <svg width={W(P)} height={H(P)} style={{ position: 'absolute', left: 0, top: 0 }}>
        {names.map((n, i) => (
          <rect key={n} x={lx} y={top + i * gap} width={Math.max(0, X(fps[n] * grow(i)) - lx)} height={bh} rx={8} fill={i ? ACC_TEXT : CLAUDE.INK} />
        ))}
        <line x1={lx} y1={top - 10} x2={lx} y2={top + gap + bh + 20} stroke={CLAUDE.INK} strokeWidth={4} opacity={lIn} />
        <line x1={X(30)} y1={top - 40} x2={X(30)} y2={top + gap + bh + 30} stroke={ACC_TEXT} strokeWidth={5} strokeDasharray="16 12" opacity={lIn} />
      </svg>
      <Label text={live} size={P ? 38 : 44} color={ACC_TEXT} style={{ left: X(30) + 16, top: top - (P ? 130 : 100), opacity: lIn, whiteSpace: 'nowrap' }} />
      {names.map((n, i) => {
        const v = Math.round(fps[n] * grow(i));
        return (
          <React.Fragment key={n}>
            <Label text={n} size={P ? 52 : 60} serif style={P ? { left: X(30) + 16, top: top + i * gap - 70, opacity: lIn } : { left: S.x, width: 300, top: top + i * gap + bh / 2 - 38, opacity: lIn }} />
            <Label text={`${v} fps`} size={P ? 60 : 76} serif color={i ? ACC_TEXT : CLAUDE.INK}
              style={{ left: X(fps[n] * grow(i)) + 24, top: top + i * gap + bh / 2 - (P ? 38 : 48), opacity: grow(i) > 0.02 ? 1 : 0, whiteSpace: 'nowrap' }} />
          </React.Fragment>
        );
      })}
      <div style={{ position: 'absolute', left: P ? S.x : S.x, top: top + 2 * gap - (P ? 40 : 50), width: P ? S.w : S.w, opacity: mIn, display: 'flex', flexDirection: P ? 'column' : 'row', gap: P ? 8 : 40, alignItems: P ? 'center' : 'baseline' }}>
        {names.map((n, i) => <span key={n} style={{ fontFamily: SANS, fontSize: P ? 44 : 42, color: i ? ACC_TEXT : CLAUDE.INK, whiteSpace: 'nowrap' }}>{n}: {ms[n].toFixed(1)} {msLabel}</span>)}
        <span style={{ fontFamily: SANS, fontSize: P ? 44 : 42, color: CLAUDE.INK_SOFT, whiteSpace: 'nowrap' }}>live budget: {(YO.live_ms as number).toFixed(1)} ms</span>
      </div>
      <Label text={cite} size={P ? 32 : 34} color={CLAUDE.INK_SOFT} style={{ left: S.x, width: S.w, textAlign: P ? 'center' : 'left', top: top + 2 * gap + (P ? 150 : 40), opacity: lIn }} />
      <Spark st={st} text={sparkLine} at={0.82} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// YoCatch — B08: a flock of birds packs a few cells; where YOLO is used now
// ===========================================================================
export const yoCatchSchema = z.object({
  title: z.string().default('The catch: small and crowded'),
  titleShort: z.string().default('Small and crowded'),
  perCell: z.string().default('boxes per cell, at most'),
  found: z.string().default('birds can be found, at most'),
  later: z.string().default('later YOLO versions improved on this'),
  uses: z.array(z.string()).default(['traffic cameras', 'drones', 'sports', 'factory lines']),
  sparkLine: z.string().default('Small and crowded is hard.'),
  durationSeconds: z.number().optional(),
});
export const yoCatchMeta = durMeta(6.8);
export const YoCatch: React.FC<z.infer<typeof yoCatchSchema>> = ({ title, titleShort, perCell, found, later, uses, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const L = layout(P, S, 700, 600, 190, 280);
  const gIn = ease(ramp(t, 0.08, 0.16));
  const cIn = (i: number) => ease(ramp(t, 0.16 + i * 0.04, 0.22 + i * 0.04));
  const sIn = (i: number) => ease(ramp(t, 0.22 + i * 0.1, 0.3 + i * 0.1));
  const lIn = ease(ramp(t, 0.5, 0.56));
  const uIn = (i: number) => ease(ramp(t, 0.58 + i * 0.05, 0.63 + i * 0.05));
  const B = YO.B as number;
  const big = P ? 80 : 130;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={P ? titleShort : title} />
      <Frame id="ct" x={L.fx} y={L.fy} size={L.size} sky>
        {FLOCK.map((c, i) => (
          <g key={i} opacity={cIn(i)}>
            <rect x={c.col * CELL} y={c.row * CELL} width={CELL} height={CELL} fill={CLAUDE.SPARK} opacity={0.3} />
            <rect x={c.col * CELL + CELL - 26} y={c.row * CELL + CELL - 24} width={24} height={22} rx={4} fill={ACC_TEXT} />
            <text x={c.col * CELL + CELL - 14} y={c.row * CELL + CELL - 7} textAnchor="middle" fontFamily={SANS} fontSize={17} fill={CLAUDE.CARD}>{c.birds}</text>
          </g>
        ))}
        <GridLines a={gIn} sw={1.6} />
      </Frame>
      <div style={{ position: 'absolute', left: L.px, top: L.py + (P ? 0 : 10), width: L.pw, display: 'flex', flexDirection: 'column', gap: P ? 6 : 14, alignItems: P ? 'center' : 'flex-start' }}>
        {[
          [String(YO.birds_total), 'birds in', `${FLOCK.length} cells`],
          [String(B), perCell, ''],
          [String(YO.birds_findable_max), found, ''],
        ].map(([n, a, b], i) => (
          <div key={i} style={{ opacity: sIn(i), display: 'flex', alignItems: 'baseline', gap: 18, whiteSpace: 'nowrap' }}>
            <span style={{ fontFamily: SERIF, fontSize: big, lineHeight: 1.05, color: i === 2 ? ACC_TEXT : CLAUDE.INK, minWidth: P ? 0 : 160, textAlign: 'right' }}>{n}</span>
            <span style={{ fontFamily: SANS, fontSize: P ? 38 : 50, color: i === 2 ? ACC_TEXT : CLAUDE.INK }}>{a} {b}</span>
          </div>
        ))}
        <div style={{ marginTop: P ? 8 : 34 }}><Pill text={later} size={P ? 36 : 50} a={lIn} /></div>
        <div style={{ display: 'flex', gap: 16, flexWrap: 'wrap', justifyContent: P ? 'center' : 'flex-start', marginTop: P ? 4 : 10 }}>
          {uses.map((u, i) => <Pill key={u} text={u} size={P ? 36 : 50} accent a={uIn(i)} />)}
        </div>
      </div>
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// YoClose — B09: 2020; who is watching?
// ===========================================================================
export const yoCloseSchema = z.object({
  title: z.string().default('2020'),
  who: z.string().default('Joseph Redmon stops computer-vision research'),
  reasons: z.array(z.string()).default(['military uses', 'privacy concerns']),
  cite: z.string().default('his public statement, February 2020'),
  ask: z.string().default('Who is watching?'),
  sparkLine: z.string().default('Faster sight, higher stakes.'),
  durationSeconds: z.number().optional(),
});
export const yoCloseMeta = durMeta(7);
export const YoClose: React.FC<z.infer<typeof yoCloseSchema>> = ({ title, who, reasons, cite, ask, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const cIn = ease(ramp(t, 0.02, 0.1));
  const rIn = (i: number) => ease(ramp(t, 0.16 + i * 0.08, 0.22 + i * 0.08));
  const camIn = ease(ramp(t, 0.44, 0.52));
  const aIn = ease(ramp(t, 0.56, 0.64));
  const cw = P ? S.w : 760, ch = P ? 470 : 620, cy = P ? 260 : 200;
  const rx = P ? S.x : S.x + cw + 60, rw = P ? S.w : S.r - rx;
  const ry = P ? cy + ch + 30 : cy;
  const thumb = P ? 380 : 440;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <div style={{ position: 'absolute', left: S.x, top: cy, width: cw, height: ch, borderRadius: 14, background: CLAUDE.INK, opacity: cIn, boxSizing: 'border-box',
        padding: P ? '34px 44px' : '50px 50px', display: 'flex', flexDirection: 'column', gap: P ? 16 : 26 }}>
        <span style={{ fontFamily: SERIF, fontSize: P ? 120 : 150, lineHeight: 1, color: CLAUDE.CARD }}>{title}</span>
        <span style={{ fontFamily: SERIF, fontSize: P ? 54 : 60, lineHeight: 1.12, color: CLAUDE.CARD }}>{who}</span>
        <div style={{ display: 'flex', gap: 16, flexWrap: 'wrap' }}>
          {reasons.map((r, i) => <Pill key={r} text={r} size={P ? 40 : 44} accent a={rIn(i)} />)}
        </div>
        <span style={{ fontFamily: SANS, fontSize: P ? 32 : 32, color: CLAUDE.CARD, opacity: rIn(1) }}>{cite}</span>
      </div>
      <div style={{ position: 'absolute', left: rx, top: ry, width: rw, height: P ? 620 : 680, opacity: camIn }}>
        {/* a camera on a pole, looking at the street */}
        <svg viewBox="0 0 200 120" width={P ? 300 : 300} style={{ position: 'absolute', left: P ? 0 : 0, top: 0 }}>
          <rect x={6} y={0} width={14} height={120} rx={4} fill={CLAUDE.INK_SOFT} />
          <rect x={14} y={22} width={50} height={10} rx={3} fill={CLAUDE.INK_SOFT} />
          <g transform="rotate(14 60 30)">
            <rect x={56} y={14} width={104} height={44} rx={8} fill={CLAUDE.INK} />
            <rect x={156} y={20} width={20} height={32} rx={4} fill={CLAUDE.INK} />
            <circle cx={170} cy={36} r={9} fill={ACC_TEXT} />
          </g>
        </svg>
        <div style={{ position: 'absolute', left: P ? rw - thumb : rw - thumb, top: P ? 0 : 140, width: thumb, height: thumb }}>
          <Frame id="cl" x={0} y={0} size={thumb}>{KEPT.map((d) => <BoxMark key={d.id} b={d.box} sw={6} />)}</Frame>
        </div>
      </div>
      <Label text={ask} size={P ? 100 : 112} serif color={ACC_TEXT}
        style={P ? { left: S.x, width: S.w, top: ry + thumb + 20, textAlign: 'center', opacity: aIn } : { left: rx, width: rw, top: cy + 140 + thumb + 20, textAlign: 'right', opacity: aIn, whiteSpace: 'nowrap' }} />
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};
