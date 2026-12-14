/**
 * Dqn.tsx — reel-local, DUAL-ASPECT Remotion components for
 * claude-hai-dqn ("DQN: How One AI Learned to Play Atari", @HumanitariansAI).
 *
 * Same contract as Gans.tsx (stage helpers from JevExplainer.tsx): each component lays out natively
 * for 16:9 (<Name>) and 9:16 (<Name>916) — never a crop — and every motion is a pure function of
 * progress, conformed via `durationSeconds`. Every number from OUR run comes from ./dqnData.ts, which is
 * GENERATED from the reel's evidence/dqn_toy.json (seeded numpy DQN on a mini paddle game). Paper numbers
 * (49 games, 29 at human level, Montezuma's Revenge 0 vs 4,367) are citations, listed in the reel's
 * FACTCHECK.md. Games are drawn natively: no Atari screenshots, no game logos.
 *
 *   DqTunnel   — B02: a drawn brick wall; the ball digs up the side and bounces behind the wall
 *   DqInputs   — B03: 2013 paper; inputs = pixels, score, buttons; rules and hints struck out
 *   DqQValues  — B04: our game's screen → network → one Q-value per move (our run)
 *   DqTrial    — B05: epsilon falls, score per episode rises (our run); a point that pays off later
 *   DqTricks   — B06: experience replay + a target network (our run's sizes)
 *   DqResult   — B07: Nature 2015: 49 games, 29 at human level; Hassabis on the tunnel
 *   DqSparse   — B08: a drawn sparse-reward level; DQN 0 vs human tester 4,367
 *   DqClose    — B09: one learner → many games → AlphaGo
 */
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { z } from 'zod';
import { CLAUDE } from './tokens/claude';
import { SERIF, SANS, MONO, ACC_TEXT, ramp, ease, useStage, durMeta, Bug, Title, Spark, Card } from './JevExplainer';
import { DQ } from './dqnData';

const W = (P: boolean) => (P ? 1080 : 1920);
const H = (P: boolean) => (P ? 1920 : 1080);
const lerp = (a: number, b: number, p: number) => a + (b - a) * p;
const fmtInt = (n: number) => Math.round(n).toLocaleString('en-US');
const hash = (s: number) => {
  const x = Math.sin(s * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};
const tri = (x: number) => 1 - Math.abs(((x % 2) + 2) % 2 - 1); // triangle wave 0..1..0, period 2

const ROLL = DQ.rolling25 as unknown as number[];
const EPS = DQ.epsilons as unknown as number[];
const QF = DQ.qFinal as unknown as number[];
const ACTS = DQ.actions as unknown as string[];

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

const Arrow: React.FC<{ size?: number; color?: string; down?: boolean }> = ({ size = 1, color, down }) => (
  <svg viewBox="0 0 20 16" style={{ width: `${size}em`, height: `${size * 0.8}em`, verticalAlign: '-0.05em', overflow: 'visible', color: color ?? CLAUDE.INK, transform: down ? 'rotate(90deg)' : undefined }}>
    <path d="M1 8H18M11 1.5L18 8L11 14.5" fill="none" stroke="currentColor" strokeWidth={2} strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

const PaperCard: React.FC<{ x: number; y: number; w: number; h: number; a: number; title: string; who: string; year: string; P: boolean; size?: number }> = ({ x, y, w, h, a, title, who, year, P, size }) => (
  <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, borderRadius: 14, background: CLAUDE.INK, opacity: a,
    transform: `translateY(${(1 - a) * 20}px)`, boxSizing: 'border-box', padding: P ? '28px 40px' : '40px 44px', display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
    <div style={{ fontFamily: SERIF, fontSize: size ?? (P ? 56 : 58), lineHeight: 1.1, color: CLAUDE.CARD }}>{title}</div>
    <div style={{ display: 'flex', alignItems: 'baseline', justifyContent: 'space-between', gap: 20 }}>
      <div style={{ fontFamily: SANS, fontSize: P ? 40 : 40, color: CLAUDE.CARD }}>{who}</div>
      <div style={{ fontFamily: SERIF, fontSize: P ? 76 : 84, color: CLAUDE.CARD, lineHeight: 1 }}>{year}</div>
    </div>
  </div>
);

// ===========================================================================
// DqTunnel — B02: the tunnel trick, drawn natively (not a screenshot)
// ===========================================================================
export const dqTunnelSchema = z.object({
  title: z.string().default('A trick nobody taught it'),
  steps: z.array(z.string()).default(['dig up the side', 'ball gets behind the wall', 'clear bricks from behind']),
  pill: z.string().default('nobody taught it this'),
  note: z.string().default('drawn illustration of the strategy'),
  sparkLine: z.string().default('Its own trick.'),
  durationSeconds: z.number().optional(),
});
export const dqTunnelMeta = durMeta(4.2);
export const DqTunnel: React.FC<z.infer<typeof dqTunnelSchema>> = ({ title, steps, pill, note, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  // play area
  const gx = P ? S.x + 6 : S.x + 10, gw = P ? S.w - 12 : 1000;
  const gy = P ? 300 : 190, gh = P ? 540 : 760;
  const COLS = 10, ROWS = 6;
  const bw = gw / COLS, bh = P ? 54 : 50;   // portrait bricks ≥ 72 px tall at 4K: GATE T reads shorter ink bars as sub-floor text
  const wallTop = gy + bh * 1.6;                       // gap above the wall (the space behind it)
  const padY = gy + gh - 40, padW = bw * 1.4;
  const p1 = ramp(t, 0.06, 0.42);                      // dig phase
  const p2 = ramp(t, 0.42, 0.95);                      // behind-the-wall phase
  const dug = Math.floor(p1 * ROWS + 1e-6);            // bricks removed from column 0, bottom row first
  // top-down removal order for phase 2 (seeded), skipping column 0
  const order: Array<[number, number]> = [];
  for (let r = 0; r < 3; r++) {
    const cols = Array.from({ length: COLS - 1 }, (_, i) => i + 1).sort((a, b) => hash(r * 17 + a) - hash(r * 17 + b));
    cols.forEach((c) => order.push([r, c]));
  }
  const cleared = Math.floor(p2 * 16);
  const gone = new Set<string>();
  for (let r = 0; r < dug; r++) gone.add(`${ROWS - 1 - r},0`);
  order.slice(0, cleared).forEach(([r, c]) => gone.add(`${r},${c}`));
  // ball
  let bx: number, by: number;
  const colCx = gx + bw * 0.5;
  if (t < 0.42) {
    const ph = tri(p1 * 9);                            // up/down between paddle and the dug face
    const face = wallTop + (ROWS - dug) * bh + 12;
    bx = colCx + (1 - ph) * bw * 1.2;
    by = lerp(padY - 20, face, ph);
  } else {
    const u = p2 * 7;
    bx = gx + 20 + tri(u * 1.3) * (gw - 40);
    by = gy + 16 + tri(u) * (wallTop - gy - 10);
  }
  const padX = t < 0.42 ? colCx - padW / 2 + bw * 0.6 : gx + bw * 0.2;
  const pillIn = ease(ramp(t, 0.58, 0.68));
  const sIn = (i: number) => ease(ramp(t, [0.08, 0.36, 0.5][i], [0.08, 0.36, 0.5][i] + 0.08));
  const tx = P ? S.x : gx + gw + 70, tw = P ? S.w : S.r - tx;
  const ty = P ? gy + gh + 70 : 230;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <svg width={W(P)} height={H(P)} style={{ position: 'absolute', left: 0, top: 0 }}>
        <rect x={gx - 8} y={gy - 8} width={gw + 16} height={gh + 16} rx={14} fill={CLAUDE.CARD} stroke={CLAUDE.BORDER} strokeWidth={3} />
        {Array.from({ length: ROWS }, (_, r) => Array.from({ length: COLS }, (_, c) => {
          if (gone.has(`${r},${c}`)) return null;
          return <rect key={`${r}-${c}`} x={gx + c * bw + 5} y={wallTop + r * bh + 5} width={bw - 10} height={bh - 10} rx={4}
            fill={r < 2 ? CLAUDE.INK : CLAUDE.INK_SOFT} />;
        }))}
        <rect x={padX} y={padY} width={padW} height={16} rx={8} fill={P ? LEVEL : CLAUDE.INK} />
        <circle cx={bx} cy={by} r={P ? 15 : 16} fill={CLAUDE.SPARK} />
      </svg>
      <div style={{ position: 'absolute', left: tx, top: ty, width: tw, display: 'flex', flexDirection: 'column', gap: P ? 18 : 30 }}>
        {steps.map((s, i) => (
          <div key={s} style={{ display: 'flex', alignItems: 'center', gap: 24, opacity: sIn(i) }}>
            <span style={{ fontFamily: SERIF, fontSize: P ? 76 : 96, color: ACC_TEXT, lineHeight: 1, width: P ? 52 : 64 }}>{i + 1}</span>
            <Pill text={s} size={P ? 46 : 44} />
          </div>
        ))}
        <div style={{ marginTop: P ? 10 : 30, opacity: pillIn }}><Pill text={pill} size={P ? 50 : 54} accent /></div>
      </div>
      <Label text={note} size={P ? 34 : 32} color={CLAUDE.INK_SOFT} style={P ? { left: S.x, top: gy + gh + 18, width: S.w, textAlign: 'right' } : { left: gx, top: gy + gh + 22, width: gw, textAlign: 'right' }} />
      <Spark st={st} text={sparkLine} at={0.78} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// DqInputs — B03: what it was given (and what it was not)
// ===========================================================================
const PixelScreen: React.FC<{ size: number; seed?: number; ball?: [number, number]; ghost?: [number, number]; paddle?: number; rows?: number; cols?: number }> = ({ size, ball, ghost, paddle, rows = 8, cols = 7 }) => {
  const c = size / cols, h = c * rows;
  return (
    <svg width={size} height={h} style={{ display: 'block' }}>
      <rect x={0} y={0} width={size} height={h} rx={8} fill={CLAUDE.INK} />
      {Array.from({ length: rows }, (_, r) => Array.from({ length: cols }, (_, k) => {
        const isBall = ball && ball[0] === r && ball[1] === k;
        const isGhost = ghost && ghost[0] === r && ghost[1] === k;
        const isPad = paddle !== undefined && r === rows - 1 && k === paddle;
        const fill = isBall ? CLAUDE.SPARK : isPad ? CLAUDE.CARD : isGhost ? '#8A4A2E' : '#4A4636';
        return <rect key={`${r}-${k}`} x={k * c + c * 0.12} y={r * c + c * 0.12} width={c * 0.76} height={c * 0.76} rx={3} fill={fill} />;
      }))}
    </svg>
  );
};

const Buttons: React.FC<{ size: number }> = ({ size }) => (
  <svg viewBox="0 0 200 140" width={size} height={size * 0.7} style={{ display: 'block' }}>
    <rect x={6} y={30} width={188} height={104} rx={18} fill={CLAUDE.INK} />
    <rect x={52} y={6} width={14} height={60} rx={7} fill={CLAUDE.INK} />
    <circle cx={59} cy={12} r={16} fill={CLAUDE.INK} />
    <circle cx={59} cy={84} r={26} fill={'#4A4636'} />
    <circle cx={146} cy={84} r={24} fill={CLAUDE.SPARK} />
  </svg>
);

export const dqInputsSchema = z.object({
  title: z.string().default('What it was given'),
  paper: z.string().default('Playing Atari with Deep Reinforcement Learning'),
  who: z.string().default('Mnih et al. · DeepMind · arXiv'),
  year: z.string().default('2013'),
  inputs: z.array(z.string()).default(['the pixels', 'the score', 'the buttons']),
  denied: z.array(z.string()).default(['the rules', 'hints']),
  sparkLine: z.string().default('What a player sees.'),
  durationSeconds: z.number().optional(),
});
export const dqInputsMeta = durMeta(5.5);
export const DqInputs: React.FC<z.infer<typeof dqInputsSchema>> = ({ title, paper, who, year, inputs, denied, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const pIn = ease(ramp(t, 0.02, 0.1));
  const iIn = (i: number) => ease(ramp(t, 0.18 + i * 0.12, 0.25 + i * 0.12));
  const dIn = ease(ramp(t, 0.6, 0.68));
  const strike = ease(ramp(t, 0.68, 0.76));
  const px = S.x, py = P ? 290 : 200, pw = P ? S.w : 560, ph = P ? 250 : 600;
  const cx = P ? S.x : S.x + pw + 60, cw = P ? S.w : S.r - cx;
  const colW = P ? (cw - 2 * 24) / 3 : (cw - 2 * 36) / 3;
  const cy = P ? py + ph + 50 : py;
  const ch = P ? 500 : 600;
  const visuals = [
    <PixelScreen size={P ? 220 : 260} ball={[3, 2]} ghost={[2, 2]} paddle={4} />,
    <div style={{ fontFamily: MONO, fontSize: P ? 120 : 150, color: CLAUDE.INK, lineHeight: 1 }}>+1</div>,
    <Buttons size={P ? 250 : 300} />,
  ];
  const dy = P ? cy + ch + 60 : cy + ch + 50;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <PaperCard x={px} y={py} w={pw} h={ph} a={pIn} title={paper} who={who} year={year} P={P} />
      {inputs.map((s, i) => (
        <Card key={s} style={{ left: cx + i * (colW + (P ? 24 : 36)), top: cy, width: colW, height: ch, opacity: iIn(i), transform: `translateY(${(1 - iIn(i)) * 16}px)`,
          display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'space-between', padding: P ? '30px 10px 26px' : '40px 16px 34px' }}>
          <div style={{ flex: 1, display: 'flex', alignItems: 'center' }}>{visuals[i]}</div>
          <Pill text={s} size={P ? 38 : 42} />
        </Card>
      ))}
      <div style={{ position: 'absolute', left: cx, top: dy, width: cw, display: 'flex', gap: P ? 24 : 36, alignItems: 'center', justifyContent: P ? 'center' : 'flex-start', opacity: dIn }}>
        <span style={{ fontFamily: SERIF, fontSize: P ? 64 : 66, color: CLAUDE.INK }}>not given:</span>
        {denied.map((d) => (
          <span key={d} style={{ position: 'relative', display: 'inline-block' }}>
            <span style={{ position: 'absolute', left: 14, right: 14, top: '50%', height: 8, marginTop: -4, background: CLAUDE.SPARK, transformOrigin: 'left', transform: `scaleX(${strike})`, zIndex: 0 }} />
            <Pill text={d} size={P ? 50 : 54} fill={CLAUDE.INK_SOFT} style={{ position: 'relative', zIndex: 1, opacity: 0.999 }} />
          </span>
        ))}
      </div>
      <Spark st={st} text={sparkLine} at={0.8} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// DqQValues — B04: screen → network → one Q-value per move (our run)
// ===========================================================================
const NetDrawing: React.FC<{ w: number; h: number; a: number; lit: number }> = ({ w, h, a, lit }) => {
  const layers = [5, 6, 3];
  const xs = layers.map((_, i) => 30 + (i * (w - 60)) / (layers.length - 1));
  const pos = (li: number, ni: number) => ({ x: xs[li], y: (h / (layers[li] + 1)) * (ni + 1) });
  const lines: React.ReactNode[] = [];
  for (let li = 0; li < layers.length - 1; li++)
    for (let a1 = 0; a1 < layers[li]; a1++)
      for (let b1 = 0; b1 < layers[li + 1]; b1++) {
        const p = pos(li, a1), q = pos(li + 1, b1);
        lines.push(<line key={`${li}-${a1}-${b1}`} x1={p.x + 18} y1={p.y} x2={q.x - 18} y2={q.y} stroke={CLAUDE.BORDER} strokeWidth={3} />);
      }
  return (
    <svg width={w} height={h} style={{ display: 'block', opacity: a }}>
      {lines}
      {layers.map((n, li) => Array.from({ length: n }, (_, ni) => {
        const p = pos(li, ni);
        const on = li === 2 && ni === 0 && lit > 0;
        return <circle key={`${li}-${ni}`} cx={p.x} cy={p.y} r={16} fill={on ? CLAUDE.SPARK : CLAUDE.INK_SOFT} />;
      }))}
    </svg>
  );
};

export const dqQValuesSchema = z.object({
  title: z.string().default('Deep Q-Network'),
  formula: z.array(z.string()).default(['Q-learning', 'neural network', 'DQN']),
  screen: z.string().default('the screen'),
  net: z.string().default('the network'),
  qTitle: z.string().default('one Q-value per move'),
  qMeaning: z.string().default('Q-value = predicted future score'),
  note: z.string().default('our numpy paddle game: only LEFT can still catch this ball'),
  sparkLine: z.string().default('A score for every move.'),
  durationSeconds: z.number().optional(),
});
export const dqQValuesMeta = durMeta(5.9);
export const DqQValues: React.FC<z.infer<typeof dqQValuesSchema>> = ({ title, formula, screen, net, qTitle, qMeaning, note, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const fIn = ease(ramp(t, 0.02, 0.12));
  const sIn = ease(ramp(t, 0.12, 0.2));
  const nIn = ease(ramp(t, 0.22, 0.3));
  const qIn = ease(ramp(t, 0.36, 0.44));
  const grow = ease(ramp(t, 0.44, 0.66));
  const mIn = ease(ramp(t, 0.6, 0.68));
  const sc = DQ.showcase;
  const ballRow = (DQ.rows as number) - 1 - (sc.ball_rows_above_paddle as number);
  const vis = (
    <PixelScreen size={P ? 230 : 250} ball={[ballRow, sc.ball_col as number]} ghost={[ballRow - 1, sc.ball_col as number]} paddle={sc.paddle_col as number} />
  );
  const fy = P ? 290 : 190;
  const rowY = P ? 410 : 330;
  const maxQ = 1;
  const barW = P ? 560 : 640;
  const qx = P ? S.x + 170 : S.x + 900, qy = P ? 790 : rowY + 10;
  const fsF = P ? 46 : 50;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: P ? S.x : S.x + 520, top: P ? fy - 4 : 66, width: P ? S.w : S.r - (S.x + 520), display: 'flex', gap: 18, alignItems: 'center', justifyContent: P ? 'center' : 'flex-end', opacity: fIn, flexWrap: 'wrap' }}>
        <Pill text={formula[0]} size={fsF} />
        <span style={{ fontFamily: SERIF, fontSize: fsF * 1.3, color: CLAUDE.INK }}>+</span>
        <Pill text={formula[1]} size={fsF} />
        <span style={{ fontFamily: SERIF, fontSize: fsF * 1.3, color: CLAUDE.INK }}>=</span>
        <Pill text={formula[2]} size={fsF} accent />
      </div>
      {/* screen */}
      <div style={{ position: 'absolute', left: P ? S.x + 40 : S.x, top: rowY, opacity: sIn, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 16 }}>
        {vis}
        <Pill text={screen} size={P ? 38 : 40} />
      </div>
      {/* network */}
      <div style={{ position: 'absolute', left: P ? S.x + 380 : S.x + 330, top: P ? rowY + 10 : rowY + 20, opacity: nIn, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 16 }}>
        <NetDrawing w={P ? 380 : 420} h={P ? 300 : 320} a={1} lit={qIn} />
        <Pill text={net} size={P ? 38 : 40} />
      </div>
      {/* Q bars */}
      <div style={{ position: 'absolute', left: qx - (P ? 170 : 0), top: qy - (P ? 0 : 0), opacity: qIn, width: P ? S.w : S.r - qx }}>
        <div style={{ fontFamily: SERIF, fontSize: P ? 88 : 56, color: CLAUDE.INK, marginBottom: P ? 20 : 24, textAlign: P ? 'center' : 'left' }}>{qTitle}</div>
        {ACTS.map((a, i) => {
          const v = Math.max(0, QF[i]) * grow;
          const best = i === 0;
          return (
            <div key={a} style={{ display: 'flex', alignItems: 'center', gap: 20, marginBottom: P ? 22 : 26, justifyContent: P ? 'center' : 'flex-start' }}>
              <span style={{ width: P ? 150 : 150, display: 'inline-block' }}><Pill text={a} size={P ? 42 : 42} accent={best} /></span>
              <div style={{ width: barW * (P ? 0.6 : 0.62), height: P ? 56 : 60, position: 'relative' }}>
                <div style={{ position: 'absolute', left: 0, top: 0, height: '100%', width: `${(v / maxQ) * 100}%`, background: best ? ACC_TEXT : CLAUDE.INK, borderRadius: 8 }} />
              </div>
              <span style={{ fontFamily: MONO, fontSize: P ? 46 : 50, color: best ? ACC_TEXT : CLAUDE.INK, width: 130 }}>{(QF[i] * grow).toFixed(2)}</span>
            </div>
          );
        })}
      </div>
      <div style={{ position: 'absolute', left: P ? S.x : S.x, top: P ? 1190 : 800, width: P ? S.w : S.w, display: 'flex', flexDirection: 'column', gap: 12, alignItems: P ? 'center' : 'flex-start', opacity: mIn }}>
        <Pill text={qMeaning} size={P ? 44 : 48} accent />
        <span style={{ fontFamily: SANS, fontSize: P ? 32 : 34, color: CLAUDE.INK_SOFT, textAlign: P ? 'center' : 'left' }}>{note}</span>
      </div>
      <Spark st={st} text={sparkLine} at={0.8} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// DqTrial — B05: epsilon-greedy and the learning curve (our run)
// ===========================================================================
export const dqTrialSchema = z.object({
  title: z.string().default('Learning by trial'),
  yTitle: z.string().default('balls caught per game (of 10)'),
  xTitle: z.string().default('games played'),
  epsLabel: z.string().default('random moves'),
  later: z.string().default('the point lands 3 moves after LEFT'),
  laterValue: z.string().default('LEFT is already worth'),
  sparkLine: z.string().default('Pay off later.'),
  durationSeconds: z.number().optional(),
});
export const dqTrialMeta = durMeta(5.2);
export const DqTrial: React.FC<z.infer<typeof dqTrialSchema>> = ({ title, yTitle, xTitle, epsLabel, later, laterValue, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const n = ROLL.length;
  const b = P ? { x: S.x + 120, y: 390, w: S.w - 170, h: 450 } : { x: S.x + 130, y: 250, w: 1000, h: 520 };
  const X = (i: number) => b.x + (i / (n - 1)) * b.w;
  const Y = (v: number) => b.y + b.h - (v / 10) * b.h;
  const ax = ease(ramp(t, 0, 0.06));
  const prog = ramp(t, 0.06, 0.62);
  const lim = Math.max(1, Math.round(prog * (n - 1)));
  const pts = ROLL.slice(0, lim + 1).map((v, i) => `${X(i)},${Y(v)}`).join(' ');
  const epsNow = EPS[Math.min(n - 1, lim)];
  const rIn = ease(ramp(t, 0.6, 0.68));
  const lIn = ease(ramp(t, 0.7, 0.78));
  const fs = P ? 36 : 36;
  const xt = [0, 200, 400, 600].filter((s) => s <= n);
  const rx = P ? S.x : b.x + b.w + 70, rw = P ? S.w : S.r - rx;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <svg width={W(P)} height={H(P)} style={{ position: 'absolute', left: 0, top: 0 }}>
        <g opacity={ax}>
          <line x1={b.x} y1={b.y + b.h} x2={b.x + b.w} y2={b.y + b.h} stroke={CLAUDE.INK} strokeWidth={4} />
          <line x1={b.x} y1={b.y} x2={b.x} y2={b.y + b.h} stroke={CLAUDE.INK} strokeWidth={4} />
          {xt.map((s) => <line key={s} x1={X(Math.min(n - 1, s))} y1={b.y + b.h + 12} x2={X(Math.min(n - 1, s))} y2={b.y + b.h + 26} stroke={CLAUDE.INK} strokeWidth={4} />)}
          {[0, 5, 10].map((v) => <line key={v} x1={b.x - 26} y1={Y(v)} x2={b.x - 12} y2={Y(v)} stroke={CLAUDE.INK} strokeWidth={4} />)}
        </g>
        <polyline points={pts} fill="none" stroke={CLAUDE.SPARK} strokeWidth={7} strokeLinejoin="round" />
      </svg>
      {xt.map((s) => <Label key={s} text={fmtInt(s)} size={fs} style={{ left: X(Math.min(n - 1, s)) - 80, width: 160, textAlign: 'center', top: b.y + b.h + 34, opacity: ax }} />)}
      {[0, 5, 10].map((v) => <Label key={v} text={String(v)} size={fs} style={{ left: b.x - 110, width: 80, textAlign: 'right', top: Y(v) - fs * 0.6, opacity: ax }} />)}
      <Label text={xTitle} size={fs} color={CLAUDE.INK_SOFT} style={{ left: b.x, width: b.w, textAlign: 'center', top: b.y + b.h + 34 + fs * 1.3, opacity: ax }} />
      <Label text={yTitle} size={fs} color={CLAUDE.INK_SOFT} style={{ left: b.x + 20, top: b.y - fs * 1.5, width: b.w, opacity: ax }} />
      {/* epsilon readout — moves with the curve */}
      <div style={{ position: 'absolute', left: rx, top: P ? b.y + b.h + 120 : b.y, width: rw, display: 'flex', flexDirection: P ? 'row' : 'column', gap: P ? 24 : 34, flexWrap: 'wrap', justifyContent: P ? 'center' : 'flex-start', alignItems: P ? 'center' : 'flex-start' }}>
        <div style={{ opacity: ax }}>
          <div style={{ fontFamily: SANS, fontSize: P ? 36 : 38, color: CLAUDE.INK }}>{epsLabel} · game {fmtInt(lim + 1)}</div>
          <div style={{ fontFamily: SERIF, fontSize: P ? 96 : 110, lineHeight: 1.05, color: CLAUDE.INK }}>{Math.round(epsNow * 100)}%</div>
        </div>
        <div style={{ opacity: rIn, display: 'flex', flexDirection: 'column', gap: 12, alignItems: P ? 'center' : 'flex-start' }}>
          <Pill text={`random play ${(DQ.random as number).toFixed(1)} / 10`} size={P ? 38 : 40} fill={CLAUDE.INK_SOFT} />
          <Pill text={`trained ${(DQ.greedy as number).toFixed(1)} / 10`} size={P ? 38 : 40} accent />
        </div>
      </div>
      <div style={{ position: 'absolute', left: P ? S.x : b.x, top: P ? 1140 : b.y + b.h + 120, width: P ? S.w : S.r - b.x, display: 'flex', gap: 20, alignItems: 'center', justifyContent: P ? 'center' : 'flex-start', flexWrap: 'wrap', opacity: lIn }}>
        <Pill text={later} size={P ? 36 : 40} />
        <span style={{ fontFamily: SANS, fontSize: P ? 38 : 40, color: CLAUDE.INK }}>{laterValue}</span>
        <span style={{ fontFamily: MONO, fontSize: P ? 50 : 54, color: ACC_TEXT }}>{QF[0].toFixed(2)}</span>
      </div>
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// DqTricks — B06: experience replay + target network (our run's sizes)
// ===========================================================================
export const dqTricksSchema = z.object({
  title: z.string().default('Two tricks for stability'),
  replayHead: z.string().default('experience replay'),
  targetHead: z.string().default('target network'),
  learner: z.string().default('learner'),
  copy: z.string().default('frozen copy'),
  sparkLine: z.string().default('A steady target.'),
  durationSeconds: z.number().optional(),
});
export const dqTricksMeta = durMeta(6);
export const DqTricks: React.FC<z.infer<typeof dqTricksSchema>> = ({ title, replayHead, targetHead, learner, copy, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const aIn = ease(ramp(t, 0.02, 0.1));
  const bIn = ease(ramp(t, 0.42, 0.5));
  const colW = P ? S.w : (S.w - 50) / 2;
  const ch = P ? 500 : 700;
  const c1 = { x: S.x, y: P ? 280 : 200 };
  const c2 = { x: P ? S.x : S.x + colW + 50, y: P ? 280 + ch + 30 : 200 };
  // replay grid: 10 x 20 cells, each standing for 25 stored moments (5,000 total)
  const GR = 8, GC = 20;
  const gW = colW - (P ? 70 : 90), cell = gW / GC;
  const tick = Math.floor(t * 18);
  const picked = new Set<number>();
  for (let k = 0; k < 8; k++) picked.add(Math.floor(hash(tick * 31 + k * 7) * GR * GC));
  // target chart: learner line moves every step; the copy only jumps at each sync
  const cw2 = colW - (P ? 70 : 90), chh = P ? 200 : 300;
  const L = (u: number) => 0.5 + 0.45 * Math.sin(u * 9.5) * (0.6 + 0.4 * Math.cos(u * 3.1));
  const syncs = 6, prog = ramp(t, 0.45, 0.85);
  const ptsL: string[] = [], ptsT: string[] = [];
  for (let i = 0; i <= 120 * prog; i++) {
    const u = i / 120;
    ptsL.push(`${u * cw2},${chh - L(u) * chh}`);
    const us = Math.floor(u * syncs) / syncs;
    ptsT.push(`${u * cw2},${chh - L(us) * chh}`);
  }
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Card style={{ left: c1.x, top: c1.y, width: colW, height: ch, opacity: aIn, padding: P ? '26px 35px' : '36px 45px', display: 'flex', flexDirection: 'column', gap: P ? 16 : 24 }}>
        <div style={{ display: 'flex', alignItems: 'baseline', gap: 20 }}>
          <span style={{ fontFamily: SERIF, fontSize: P ? 96 : 110, lineHeight: 0.9, color: ACC_TEXT }}>1</span>
          <span style={{ fontFamily: SERIF, fontSize: P ? 88 : 66, color: CLAUDE.INK }}>{replayHead}</span>
        </div>
        <svg width={gW} height={cell * GR} style={{ display: 'block' }}>
          {Array.from({ length: GR * GC }, (_, i) => (
            <rect key={i} x={(i % GC) * cell + cell * 0.14} y={Math.floor(i / GC) * cell + cell * 0.14} width={cell * 0.72} height={cell * 0.72} rx={3}
              fill={picked.has(i) && t > 0.08 ? CLAUDE.SPARK : CLAUDE.INK_SOFT} />
          ))}
        </svg>
        <div style={{ display: 'flex', gap: 14, flexWrap: 'wrap' }}>
          <Pill text={`${fmtInt(DQ.replay as number)} past moments`} size={P ? 36 : 40} />
          <Pill text={`learn from a random ${DQ.batch}`} size={P ? 36 : 40} accent />
        </div>
      </Card>
      <Card style={{ left: c2.x, top: c2.y, width: colW, height: ch, opacity: bIn, padding: P ? '26px 35px' : '36px 45px', display: 'flex', flexDirection: 'column', gap: P ? 16 : 24 }}>
        <div style={{ display: 'flex', alignItems: 'baseline', gap: 20 }}>
          <span style={{ fontFamily: SERIF, fontSize: P ? 96 : 110, lineHeight: 0.9, color: ACC_TEXT }}>2</span>
          <span style={{ fontFamily: SERIF, fontSize: P ? 88 : 66, color: CLAUDE.INK }}>{targetHead}</span>
        </div>
        <svg width={cw2} height={chh} style={{ display: 'block', overflow: 'visible' }}>
          <polyline points={ptsL.join(' ')} fill="none" stroke={CLAUDE.INK_SOFT} strokeWidth={5} strokeLinejoin="round" />
          <polyline points={ptsT.join(' ')} fill="none" stroke={CLAUDE.SPARK} strokeWidth={7} strokeLinejoin="round" />
        </svg>
        <div style={{ display: 'flex', gap: 14, flexWrap: 'wrap' }}>
          <Pill text={learner} size={P ? 36 : 40} fill={CLAUDE.INK_SOFT} />
          <Pill text={`${copy}, re-synced every ${DQ.sync} steps`} size={P ? 36 : 40} accent />
        </div>
      </Card>
      <Label text="our numpy run's settings" size={P ? 32 : 32} color={CLAUDE.INK_SOFT} style={P ? { left: S.x, top: 280 + 2 * ch + 40, width: S.w, textAlign: 'right', opacity: aIn } : { left: S.x, top: 200 + ch + 14, width: S.w, textAlign: 'right', opacity: aIn }} />
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// DqResult — B07: Nature 2015: 49 games, 29 at human level; the tunnel
// ===========================================================================
export const dqResultSchema = z.object({
  title: z.string().default('One network, 49 games'),
  paper: z.string().default('Human-level control through deep reinforcement learning'),
  who: z.string().default('Mnih et al. · Nature'),
  year: z.string().default('2015'),
  games: z.number().default(49),
  human: z.number().default(29),
  humanNote: z.string().default('at human level: 75% or more of a professional tester'),
  same: z.string().default('same network · same settings'),
  who2: z.string().default('Demis Hassabis'),
  quote: z.string().default('found the tunnel after a few hundred games'),
  quoteNote: z.string().default('as he described it (paraphrase)'),
  sparkLine: z.string().default('One learner, 49 games.'),
  durationSeconds: z.number().optional(),
});
export const dqResultMeta = durMeta(8);
export const DqResult: React.FC<z.infer<typeof dqResultSchema>> = ({ title, paper, who, year, games, human, humanNote, same, who2, quote, quoteNote, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const pIn = ease(ramp(t, 0.02, 0.1));
  const gIn = ease(ramp(t, 0.1, 0.18));
  const lit = Math.round(ease(ramp(t, 0.2, 0.5)) * human);
  const hIn = ease(ramp(t, 0.6, 0.68));
  const cols = 7, cell = P ? 76 : 74;
  const gx = P ? S.x : S.x + 620, gy = P ? 500 : 210;
  // a fixed, seeded choice of which tiles light (the order is illustrative; the COUNT is the paper's)
  const order = Array.from({ length: games }, (_, i) => i).sort((a, b) => hash(a + 3) - hash(b + 3));
  const on = new Set(order.slice(0, lit));
  const rx = P ? S.x : gx + cols * cell + 50, rw = P ? S.w : S.r - rx;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <PaperCard x={S.x} y={P ? 270 : 200} w={P ? S.w : 560} h={P ? 200 : 520} a={pIn} title={paper} who={who} year={year} P={P} size={P ? 44 : 56} />
      <svg width={cols * cell} height={cols * cell} style={{ position: 'absolute', left: gx, top: gy, opacity: gIn }}>
        {Array.from({ length: games }, (_, i) => (
          <rect key={i} x={(i % cols) * cell + cell * 0.1} y={Math.floor(i / cols) * cell + cell * 0.1} width={cell * 0.8} height={cell * 0.8} rx={8}
            fill={on.has(i) ? CLAUDE.SPARK : CLAUDE.INK_SOFT} />
        ))}
      </svg>
      <div style={{ position: 'absolute', left: P ? gx + cols * cell + 30 : rx, top: P ? gy + 20 : gy, width: P ? S.r - (gx + cols * cell + 30) : rw, display: 'flex', flexDirection: 'column', gap: P ? 14 : 16, alignItems: 'flex-start', opacity: gIn }}>
        <div style={{ fontFamily: SERIF, fontSize: P ? 110 : 130, lineHeight: 1, color: ACC_TEXT }}>{lit}{P ? <br /> : ' '}<span style={{ color: CLAUDE.INK }}>of {games}</span></div>
        <span style={{ fontFamily: SANS, fontSize: P ? 34 : 36, color: CLAUDE.INK, textAlign: 'left' }}>{humanNote}</span>
        {same.split(' · ').map((x) => <Pill key={x} text={x} size={P ? 36 : 40} />)}
      </div>
      <Card accent style={{ left: S.x, top: P ? 1070 : 760, width: S.w, height: P ? 210 : 180, opacity: hIn, padding: P ? '20px 32px' : '26px 40px', display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 8 }}>
        <div style={{ display: 'flex', gap: 22, alignItems: 'baseline', flexWrap: 'wrap' }}>
          <span style={{ fontFamily: SANS, fontSize: P ? 38 : 40, color: ACC_TEXT, fontWeight: 600 }}>{who2}</span>
          <span style={{ fontFamily: SERIF, fontSize: P ? 48 : 58, color: CLAUDE.INK, fontStyle: 'italic' }}>{quote}</span>
        </div>
        <span style={{ fontFamily: SANS, fontSize: P ? 30 : 32, color: CLAUDE.INK_SOFT }}>{quoteNote}</span>
      </Card>
      <Spark st={st} text={sparkLine} at={0.88} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// DqSparse — B08: a drawn sparse-reward level (not the game's art)
// ===========================================================================
export const dqSparseSchema = z.object({
  title: z.string().default('When points are rare'),
  game: z.string().default("Montezuma's Revenge"),
  start: z.string().default('start'),
  keyLabel: z.string().default('first point: far away'),
  dqnLabel: z.string().default('DQN'),
  dqnScore: z.number().default(0),
  humanLabel: z.string().default('human tester'),
  humanScore: z.number().default(4367),
  source: z.string().default('Mnih et al. 2015, Nature · drawn sketch, not the game'),
  sparkLine: z.string().default('No points, no lesson.'),
  durationSeconds: z.number().optional(),
});
export const dqSparseMeta = durMeta(5.7);
// level art in a warm brown > 48 RGB from INK and MUTE: GATE T reads INK floors + ladders as one fused text blob
const LEVEL = '#8A4A2E';
export const DqSparse: React.FC<z.infer<typeof dqSparseSchema>> = ({ title, game, start, keyLabel, dqnLabel, dqnScore, humanLabel, humanScore, source, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const lv = ease(ramp(t, 0.02, 0.1));
  const wander = ramp(t, 0.12, 0.7);
  const bIn = ease(ramp(t, 0.45, 0.55));
  const grow = ease(ramp(t, 0.5, 0.7));
  const mx = S.x, mw = P ? S.w : 980, my = P ? 290 : 200, mh = P ? 600 : 680;
  // three floors with ladders; start bottom-left, key top-right
  const fl = [0.92, 0.6, 0.28].map((f) => my + mh * f);
  const lad = [{ x: 0.78, a: 0, b: 1 }, { x: 0.22, a: 1, b: 2 }];
  const sx = mx + mw * 0.1, sy = fl[0] - 26;
  const kx = mx + mw * 0.88, ky = fl[2] - 46;
  // random-walk dots near the start (seeded)
  const dots: Array<[number, number]> = [];
  let wx = 0;
  const nD = Math.floor(wander * 40);
  for (let i = 0; i < nD; i++) {
    wx = Math.max(0, Math.min(0.42, wx + (hash(i * 5 + 1) - 0.5) * 0.12));
    dots.push([mx + mw * (0.1 + wx), fl[0] - 26 - hash(i * 9 + 4) * 30]);
  }
  const bx = P ? S.x : mx + mw + 70, bw = P ? S.w : S.r - bx;
  const by = P ? my + mh + 50 : 260;
  const barMax = P ? bw - 490 : bw - 30;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <svg width={W(P)} height={H(P)} style={{ position: 'absolute', left: 0, top: 0, opacity: lv }}>
        <rect x={mx} y={my} width={mw} height={mh} rx={14} fill={CLAUDE.CARD} stroke={CLAUDE.BORDER} strokeWidth={3} />
        {fl.map((y, i) => <rect key={i} x={mx + 30} y={y} width={mw - 60} height={14} rx={7} fill={LEVEL} />)}
        {lad.map((l, i) => {
          const x = mx + mw * l.x, y1 = fl[l.b] + 14, y2 = fl[l.a];
          return (
            <g key={i}>
              <rect x={x - 34} y={y1} width={8} height={y2 - y1} fill={LEVEL} />
              <rect x={x + 26} y={y1} width={8} height={y2 - y1} fill={LEVEL} />
              {Array.from({ length: 6 }, (_, k) => <rect key={k} x={x - 26} y={y1 + ((k + 0.5) * (y2 - y1)) / 6} width={52} height={7} fill={LEVEL} />)}
            </g>
          );
        })}
        {/* key */}
        <g transform={`translate(${kx - 40},${ky - 18})`}>
          <circle cx={18} cy={18} r={16} fill="none" stroke={ACC_TEXT} strokeWidth={8} />
          <rect x={32} y={14} width={46} height={9} fill={ACC_TEXT} />
          <rect x={62} y={22} width={8} height={16} fill={ACC_TEXT} />
        </g>
        {dots.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={7} fill={CLAUDE.INK_SOFT} opacity={0.6} stroke={CLAUDE.CARD} strokeWidth={3} />)}
        <circle cx={dots.length ? dots[dots.length - 1][0] : sx} cy={dots.length ? dots[dots.length - 1][1] : sy} r={14} fill={CLAUDE.INK} />
      </svg>
      <div style={{ position: 'absolute', left: mx + 40, top: fl[0] - 120, opacity: lv }}><Pill text={start} size={P ? 36 : 36} /></div>
      <div style={{ position: 'absolute', left: mx + mw * 0.38, top: fl[2] - 80, opacity: lv }}><Pill text={keyLabel} size={P ? 36 : 36} accent /></div>
      <div style={{ position: 'absolute', left: bx, top: by, width: bw, opacity: bIn, display: 'flex', flexDirection: 'column', gap: P ? 18 : 28 }}>
        <div style={{ fontFamily: SERIF, fontSize: P ? 88 : 66, color: CLAUDE.INK, lineHeight: 1.1, textAlign: P ? 'center' : 'left' }}>{game}</div>
        {[{ l: dqnLabel, v: dqnScore, acc: true }, { l: humanLabel, v: humanScore, acc: false }].map((r) => (
          <div key={r.l} style={{ display: 'flex', flexDirection: P ? 'row' : 'column', gap: P ? 20 : 10, alignItems: P ? 'center' : 'flex-start' }}>
            <div style={{ display: 'flex', alignItems: 'baseline', gap: 18, width: P ? 470 : undefined, whiteSpace: 'nowrap' }}>
              <span style={{ fontFamily: SERIF, fontSize: P ? 84 : 100, lineHeight: 1, color: r.acc ? ACC_TEXT : CLAUDE.INK }}>{fmtInt(r.v)}</span>
              <span style={{ fontFamily: SANS, fontSize: P ? 34 : 38, color: CLAUDE.INK }}>{r.l}</span>
            </div>
            <div style={{ width: Math.max(r.v ? 10 : 6, (r.v / humanScore) * barMax * (r.acc ? 1 : grow)), height: P ? 34 : 40, borderRadius: 8, background: r.acc ? ACC_TEXT : CLAUDE.INK }} />
          </div>
        ))}
      </div>
      <Label text={source} size={P ? 30 : 30} color={CLAUDE.INK_SOFT} style={{ left: P ? S.x : mx, top: P ? by + 300 : my + mh + 16, width: P ? S.w : mw, textAlign: P ? 'center' : 'left', opacity: lv }} />
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// DqClose — B09: one learner → many games → AlphaGo
// ===========================================================================
const GameGlyph: React.FC<{ k: number; s: number }> = ({ k, s }) => {
  const g = [
    // paddle + ball
    <><rect x={20} y={80} width={60} height={10} rx={5} fill={CLAUDE.CARD} /><circle cx={60} cy={40} r={9} fill={CLAUDE.SPARK} /></>,
    // brick wall
    <>{Array.from({ length: 6 }, (_, i) => <rect key={i} x={12 + (i % 3) * 26} y={18 + Math.floor(i / 3) * 18} width={22} height={13} rx={2} fill={CLAUDE.CARD} />)}<circle cx={50} cy={78} r={8} fill={CLAUDE.SPARK} /></>,
    // invaders-ish row of blocks + ship
    <>{Array.from({ length: 4 }, (_, i) => <rect key={i} x={12 + i * 20} y={20} width={14} height={14} rx={3} fill={CLAUDE.CARD} />)}<rect x={42} y={72} width={16} height={16} rx={3} fill={CLAUDE.SPARK} /></>,
    // maze
    <><path d="M14 14H86V86H14V40H62V62H38" fill="none" stroke={CLAUDE.CARD} strokeWidth={8} /><circle cx={38} cy={62} r={7} fill={CLAUDE.SPARK} /></>,
    // road / racer
    <><rect x={44} y={10} width={12} height={80} fill={CLAUDE.CARD} /><rect x={20} y={58} width={18} height={26} rx={4} fill={CLAUDE.SPARK} /></>,
    // sub / fish
    <><ellipse cx={50} cy={50} rx={30} ry={14} fill={CLAUDE.CARD} /><circle cx={70} cy={48} r={5} fill={CLAUDE.SPARK} /></>,
  ][k % 6];
  return <svg viewBox="0 0 100 100" width={s} height={s} style={{ display: 'block' }}><rect x={0} y={0} width={100} height={100} rx={12} fill={CLAUDE.INK} />{g}</svg>;
};
const GoBoard: React.FC<{ s: number; a: number }> = ({ s, a }) => {
  const n = 9, m = s / (n + 1);
  const stones: Array<[number, number, boolean]> = [[2, 2, true], [6, 6, false], [2, 6, true], [6, 2, false], [4, 4, true], [3, 5, false], [5, 3, true], [4, 6, false], [3, 3, false]];
  return (
    <svg width={s} height={s} style={{ display: 'block', opacity: a }}>
      <rect x={0} y={0} width={s} height={s} rx={12} fill="#E9C99A" />
      {Array.from({ length: n }, (_, i) => (
        <g key={i}>
          <line x1={m} y1={m * (i + 1)} x2={m * n} y2={m * (i + 1)} stroke={CLAUDE.INK_SOFT} strokeWidth={2} />
          <line x1={m * (i + 1)} y1={m} x2={m * (i + 1)} y2={m * n} stroke={CLAUDE.INK_SOFT} strokeWidth={2} />
        </g>
      ))}
      {stones.map(([x, y, black], i) => <circle key={i} cx={m * (x + 1)} cy={m * (y + 1)} r={m * 0.44} fill={black ? CLAUDE.INK : CLAUDE.CARD} stroke={CLAUDE.INK} strokeWidth={black ? 0 : 3} />)}
    </svg>
  );
};

export const dqCloseSchema = z.object({
  title: z.string().default('One general learner'),
  learner: z.string().default('one learner'),
  raw: z.string().default('raw experience in, skill out'),
  next: z.string().default('AlphaGo'),
  nextYear: z.string().default('2016'),
  sparkLine: z.string().default('One learner, many tasks.'),
  durationSeconds: z.number().optional(),
});
export const dqCloseMeta = durMeta(4.2);
export const DqClose: React.FC<z.infer<typeof dqCloseSchema>> = ({ title, learner, raw, next, nextYear, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const lIn = ease(ramp(t, 0.02, 0.1));
  const gIn = (i: number) => ease(ramp(t, 0.1 + i * 0.05, 0.16 + i * 0.05));
  const aIn = ease(ramp(t, 0.45, 0.55));
  const top = P ? 280 : 300;
  const gs = P ? 130 : 170;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top, width: S.w, display: 'flex', flexDirection: P ? 'column' : 'row', alignItems: 'center', gap: P ? 30 : 50, justifyContent: 'center' }}>
        <div style={{ opacity: lIn, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14 }}>
          <Pill text={learner} size={P ? 56 : 64} accent />
          <span style={{ fontFamily: SANS, fontSize: P ? 34 : 34, color: CLAUDE.INK_SOFT }}>{raw}</span>
        </div>
        <div style={{ fontSize: P ? 90 : 100, opacity: lIn }}><Arrow down={P} /></div>
        <div style={{ display: 'grid', gridTemplateColumns: `repeat(3, ${gs}px)`, gap: P ? 18 : 22 }}>
          {Array.from({ length: 6 }, (_, i) => <div key={i} style={{ opacity: gIn(i) }}><GameGlyph k={i} s={gs} /></div>)}
        </div>
        <div style={{ fontSize: P ? 90 : 100, opacity: aIn }}><Arrow down={P} color={ACC_TEXT} /></div>
        <div style={{ opacity: aIn, display: 'flex', flexDirection: P ? 'row' : 'column', alignItems: 'center', gap: P ? 30 : 16 }}>
          <GoBoard s={P ? 220 : 340} a={1} />
          <div style={{ display: 'flex', flexDirection: 'column', alignItems: P ? 'flex-start' : 'center' }}>
            <span style={{ fontFamily: SERIF, fontSize: P ? 92 : 100, color: CLAUDE.INK, lineHeight: 1 }}>{next}</span>
            <span style={{ fontFamily: SERIF, fontSize: P ? 60 : 56, color: ACC_TEXT }}>{nextYear}</span>
          </div>
        </div>
      </div>
      <Spark st={st} text={sparkLine} at={0.72} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};
