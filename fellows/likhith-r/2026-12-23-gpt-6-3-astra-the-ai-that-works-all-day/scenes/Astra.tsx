/**
 * Astra.tsx — reel-local, DUAL-ASPECT Remotion components for claude-hai-gpt-6-3-astra-persistent
 * ("GPT-6.3 Astra: The AI That Works All Day", @HumanitariansAI). Layman cut: one idea per beat.
 *
 * Same contract as Skydive.tsx: one component per pattern, registered twice (<Name> 1920×1080,
 * <Name>916 1080×1920), laid out natively for each aspect, every motion a pure function of progress,
 * conformed via `durationSeconds`. Numbers come only from ./astraData.ts, GENERATED from the reel's
 * evidence/astra.json (numpy, seed 2026): a, b, c are TOY models with ASSUMED inputs (labelled as toys
 * on screen, never presented as Astra's numbers); `openai` holds OpenAI's published figures (citations,
 * quoted in FACTCHECK.md).
 *
 * GATE T lessons baked in (memory: brutalist-gate-t-pills): text sits in FILLED pills/boxes; drawn shapes
 * use neutral fills far from INK and MUTE; accent fills/strokes use ACC_TEXT, never SPARK; line art in
 * #8A4A2E; no outlined text chips; chart lines in WIRE/TILE; ticks detached from axes.
 *
 *   AstHook       — B02: released Dec 11, 2026; hours on one request; Codex + Responses API (beta, up to 24 h)
 *   AstChain      — B03: TOY (a): slips compound over 100 steps (37 %), check-and-retry keeps 90 %
 *   AstCheckpoint — B04: TOY (b): plan in chunks, checkpoints; restart vs resume over 24 h (5 % vs 100 %)
 *   AstCondense   — B05: TOY (c): context sawtooth; condensing completes 400 steps; OpenAI docs mention compaction
 *   AstResults    — B06: OpenAI's own internal evaluations: KernelGen 1P 60.8 → 76.5 %; math 67.3 → 78.5 %
 *   AstCost       — B07: more tokens, same price per token; quote from OpenAI's API docs
 *   AstCaution    — B08: OpenAI's caution, verbatim, vs GPT-6.2 Astra
 *   AstFence      — B09: the supervision checklist (ours)
 */
import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { z } from 'zod';
import { CLAUDE } from './tokens/claude';
import { SERIF, ACC_TEXT, ramp, ease, useStage, durMeta, Bug, Title } from './JevExplainer';
import { lerp, rise, Pill, Box, PyChip, Key, Padlock } from './Rsa';
import { AST } from './astraData';

const TILE = '#888273';
const WIRE = '#B9B3A3';
const PAPER = '#C9C4B5';
const LINE = '#8A4A2E';
const OPENAI_LOGO = 'logos/openai/openai-01.svg';

type Pt = readonly [number, number];
const pathOf = (pts: Pt[]) => pts.map((p, i) => `${i ? 'L' : 'M'}${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(' ');
/** the first `f` (0..1) of a polyline, by point index, with the last segment interpolated */
const partial = (pts: Pt[], f: number): Pt[] => {
  if (f <= 0) return [pts[0]];
  const x = Math.min(1, f) * (pts.length - 1);
  const k = Math.floor(x);
  const out = pts.slice(0, k + 1);
  if (k < pts.length - 1) out.push([lerp(pts[k][0], pts[k + 1][0], x - k), lerp(pts[k][1], pts[k + 1][1], x - k)]);
  return out;
};
/** a time-ordered trace cut at x = X (its x may repeat at vertical drops) */
const cutAt = (pts: Pt[], X: number): Pt[] => {
  const out: Pt[] = [];
  for (let i = 0; i < pts.length; i++) {
    if (pts[i][0] <= X) { out.push(pts[i]); continue; }
    const [x0, y0] = pts[i - 1] ?? pts[i]; const [x1, y1] = pts[i];
    if (x1 > x0) out.push([X, lerp(y0, y1, (X - x0) / (x1 - x0))]);
    break;
  }
  return out;
};
const Svg: React.FC<{ x: number; y: number; w: number; h: number; children: React.ReactNode }> = ({ x, y, w, h: H, children }) => (
  <svg width={w} height={H} viewBox={`0 0 ${w} ${H}`} style={{ position: 'absolute', left: x, top: y }}>{children}</svg>
);
const At: React.FC<{ x: number; y: number; a?: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ x, y, a = 1, children, style }) => (
  <div style={{ position: 'absolute', left: x, top: y, ...rise(a, 12), ...style }}>{children}</div>
);
const Row: React.FC<{ gap?: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ gap = 16, children, style }) => (
  <div style={{ display: 'flex', alignItems: 'center', gap, ...style }}>{children}</div>
);
const Big: React.FC<{ text: string; size: number; color?: string }> = ({ text, size, color }) => (
  <span style={{ fontFamily: SERIF, fontSize: size, lineHeight: 1, color: color ?? CLAUDE.INK, whiteSpace: 'pre' }}>{text}</span>
);
const Logo: React.FC<{ size: number }> = ({ size }) => <Img src={staticFile(OPENAI_LOGO)} style={{ width: size, height: size, flexShrink: 0 }} />;
const PLine: React.FC<{ x1: number; y1: number; x2: number; y2: number; dash?: boolean; w?: number; color?: string; a?: number }> = ({ x1, y1, x2, y2, dash, w = 5, color = WIRE, a = 1 }) => (
  <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={color} strokeWidth={w} strokeDasharray={dash ? '14 12' : undefined} strokeLinecap="round" opacity={a} />
);

// ===========================================================================
// AstHook — B02
// ===========================================================================
export const astHookSchema = z.object({
  title: z.string().default('Hours on one request.'),
  model: z.string().default('GPT-6.3 Astra'),
  date: z.string().default('released Dec 11, 2026'),
  quote: z.string().default('“It can work independently for hours, sometimes for more than a day”'),
  quoteBy: z.string().default('OpenAI'),
  ring: z.string().default('up to 24 h in the API'),
  inLabel: z.string().default('Persistent mode is in'),
  codex: z.string().default('Codex'),
  api: z.string().default('Responses API · beta · up to 24 h'),
  plans1: z.string().default('the model itself: ChatGPT, Codex and the API'),
  plans2: z.string().default('Plus · Pro · Business · Edu · Enterprise'),
  durationSeconds: z.number().optional(),
});
export const astHookMeta = durMeta(5.8);
export const AstHook: React.FC<z.infer<typeof astHookSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const ringA = ease(ramp(t, 0.02, 0.1));
  const sweep = ease(ramp(t, 0.08, 0.62));
  const hrs = Math.round(24 * sweep);
  const r = P ? 182 : 290, sw = P ? 34 : 40;
  const cx = P ? 540 : S.x + r + sw / 2 + 10, cy = P ? 502 : 620;
  const C = 2 * Math.PI * r;
  const X = P ? S.x : 860, W = P ? S.w : S.r - 860;
  const y = P ? { r1: 800, q: 895, r3: 1208, r4: 1274, r5: 1360, p1: 1488, p2: 1554 } : { r1: 215, q: 310, r3: 610, r4: 676, r5: 0, p1: 830, p2: 890 };
  const box = 2 * r + sw + 8;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      <div style={{ opacity: ringA }}>
        <Svg x={cx - box / 2} y={cy - box / 2} w={box} h={box}>
          <circle cx={box / 2} cy={box / 2} r={r} fill="none" stroke={PAPER} strokeWidth={sw} />
          <circle cx={box / 2} cy={box / 2} r={r} fill="none" stroke={ACC_TEXT} strokeWidth={sw} strokeLinecap="round"
            strokeDasharray={`${C * sweep} ${C}`} transform={`rotate(-90 ${box / 2} ${box / 2})`} />
        </Svg>
        <div style={{ position: 'absolute', left: cx - r, width: 2 * r, top: cy - (P ? 95 : 130), textAlign: 'center' }}>
          <Big text={`${hrs} h`} size={P ? 165 : 230} />
        </div>
        <div style={{ position: 'absolute', left: cx - r, width: 2 * r, top: P ? cy + r + 34 : cy + 110, display: 'flex', justifyContent: 'center' }}>
          <Pill text={p.ring} size={P ? 38 : 34} fill={CLAUDE.INK_SOFT} />
        </div>
      </div>
      <At x={X} y={y.r1} a={ease(ramp(t, 0.03, 0.12))}>
        <Row><Logo size={P ? 76 : 70} /><Pill text={`${p.model} · ${p.date}`} size={P ? 42 : 40} /></Row>
      </At>
      <Box style={{ left: X, top: y.q, width: W, padding: P ? '34px 40px' : '32px 40px', ...rise(ease(ramp(t, 0.28, 0.4))) }}>
        <div style={{ fontFamily: SERIF, fontSize: P ? 60 : 54, lineHeight: 1.2, color: CLAUDE.CARD }}>{p.quote}</div>
        <div style={{ marginTop: 18 }}><Pill text={p.quoteBy} size={P ? 34 : 30} fill={CLAUDE.INK_SOFT} /></div>
      </Box>
      <At x={X} y={y.r3} a={ease(ramp(t, 0.55, 0.64))}><Pill text={p.inLabel} size={P ? 40 : 38} fill={CLAUDE.INK_SOFT} /></At>
      <At x={X} y={y.r4} a={ease(ramp(t, 0.58, 0.68))}>
        {P ? <Pill text={p.codex} size={52} /> : <Row><Pill text={p.codex} size={46} /><Pill text={p.api} size={46} /></Row>}
      </At>
      {P && <At x={X} y={y.r5} a={ease(ramp(t, 0.64, 0.74))}><Pill text={p.api} size={52} /></At>}
      <At x={X} y={y.p1} a={ease(ramp(t, 0.78, 0.86))}><Pill text={p.plans1} size={P ? 36 : 32} fill={CLAUDE.INK_SOFT} /></At>
      <At x={X} y={y.p2} a={ease(ramp(t, 0.8, 0.88))}><Pill text={p.plans2} size={P ? 36 : 32} fill={CLAUDE.INK_SOFT} /></At>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// AstChain — B03  (TOY a)
// ===========================================================================
export const astChainSchema = z.object({
  title: z.string().default('Small slips pile up.'),
  normal: z.string().default('a normal answer:'),
  pass: z.string().default('one pass'),
  ctx: z.string().default('one context window'),
  yLabel: z.string().default('chance of finishing the job'),
  at: z.string().default('at 100 steps'),
  noCheck: z.string().default('no checks'),
  check: z.string().default('check + retry'),
  toy1: z.string().default('toy model · assumed numbers'),
  toy2: z.string().default('1% slip per step'),
  toy3: z.string().default('a check catches 90%, 2 retries'),
  durationSeconds: z.number().optional(),
});
export const astChainMeta = durMeta(4.6);
export const AstChain: React.FC<z.infer<typeof astChainSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const A = AST.a;
  const g = P ? { x0: 175, x1: 1010, y0: 400, y1: 960 } : { x0: 205, x1: 1250, y0: 290, y1: 910 };
  const w = g.x1 - g.x0, H = g.y1 - g.y0;
  const X = (n: number) => g.x0 + (n / 200) * w;
  const Y = (v: number) => g.y1 - v * H;
  const plain = A.curveN.map((n, i) => [X(n), Y(A.curvePlain[i])] as const);
  const chk = A.curveN.map((n, i) => [X(n), Y(A.curveCheck[i])] as const);
  const f1 = ramp(t, 0.1, 0.48), f2 = ramp(t, 0.58, 0.84);
  const aM = ease(ramp(t, 0.36, 0.44)), aN1 = ease(ramp(t, 0.42, 0.5)), aN2 = ease(ramp(t, 0.76, 0.84));
  const fs = P ? 42 : 36;
  const yTicks = [[1, '100%'], [0.5, '50%'], [0, '0%']] as const;
  const xTicks = [[0, '0'], [100, '100'], [200, '200 steps']] as const;
  const rx = P ? S.x : 1320;
  const rows = P ? { n: 1060, at: 1155, r1: 1230, r2: 1330, toy: 1465 } : { n: 215, at: 400, r1: 470, r2: 590, toy: 745 };
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      <At x={g.x0} y={g.y0 - (P ? 88 : 72)} a={ease(ramp(t, 0.02, 0.1))}><Pill text={p.yLabel} size={P ? 36 : 32} fill={CLAUDE.INK_SOFT} /></At>
      <Svg x={0} y={0} w={P ? 1080 : 1920} h={P ? 1920 : 1080}>
        <PLine x1={g.x0} y1={g.y1 + 6} x2={g.x1} y2={g.y1 + 6} />
        <PLine x1={g.x0 - 6} y1={g.y0} x2={g.x0 - 6} y2={g.y1} />
        <g opacity={aM}><PLine x1={X(A.n)} y1={g.y1 - 6} x2={X(A.n)} y2={Y(1) + 6} dash /></g>
        {f1 > 0 && <path d={pathOf(partial(plain, f1))} fill="none" stroke={TILE} strokeWidth={P ? 12 : 10} strokeLinecap="round" strokeLinejoin="round" />}
        {f2 > 0 && <path d={pathOf(partial(chk, f2))} fill="none" stroke={ACC_TEXT} strokeWidth={P ? 12 : 10} strokeLinecap="round" strokeLinejoin="round" />}
        <circle cx={X(A.n)} cy={Y(A.curvePlain[A.n / 5])} r={P ? 20 : 17} fill={TILE} stroke={CLAUDE.CARD} strokeWidth={5} opacity={aN1} />
        <circle cx={X(A.n)} cy={Y(A.curveCheck[A.n / 5])} r={P ? 20 : 17} fill={ACC_TEXT} stroke={CLAUDE.CARD} strokeWidth={5} opacity={aN2} />
      </Svg>
      {yTicks.map(([v, l]) => <At key={l} x={S.x} y={Y(v) - (P ? 24 : 20)} a={ease(ramp(t, 0.03, 0.1))}><Pill text={l} size={P ? 30 : 26} fill={CLAUDE.INK_SOFT} /></At>)}
      {xTicks.map(([v, l]) => <At key={l} x={v === 200 ? X(v) - (P ? 178 : 130) : X(v) - (v === 0 ? 0 : 34)} y={g.y1 + 24} a={ease(ramp(t, 0.03, 0.1))}><Pill text={l} size={P ? 34 : 28} fill={CLAUDE.INK_SOFT} /></At>)}
      <At x={rx} y={rows.n} a={ease(ramp(t, 0.02, 0.1))}>
        <Row gap={12} style={{ flexWrap: 'wrap', width: P ? S.w : 500 }}>
          <Pill text={p.normal} size={P ? 36 : 34} /><Pill text={p.pass} size={P ? 36 : 34} fill={CLAUDE.INK_SOFT} /><Pill text={p.ctx} size={P ? 36 : 34} fill={CLAUDE.INK_SOFT} />
        </Row>
      </At>
      <At x={rx} y={rows.at} a={aM}><Pill text={p.at} size={fs} fill={CLAUDE.INK_SOFT} /></At>
      <At x={rx} y={rows.r1} a={aN1}><Row gap={22}><Pill text={p.noCheck} size={P ? 44 : 38} fill={TILE} /><Big text={`${A.plain}%`} size={P ? 92 : 96} /></Row></At>
      <At x={rx} y={rows.r2} a={aN2}><Row gap={22}><Pill text={p.check} size={P ? 44 : 38} accent /><Big text={`${A.check}%`} size={P ? 92 : 96} color={ACC_TEXT} /></Row></At>
      <At x={rx} y={rows.toy} a={ease(ramp(t, 0.2, 0.28))} style={{ display: 'flex', flexDirection: P ? 'row' : 'column', flexWrap: P ? 'wrap' : 'nowrap', width: P ? S.w : undefined, gap: P ? 14 : 12, alignItems: 'flex-start' }}>
        <Pill text={p.toy1} size={P ? 34 : 30} />
        <Pill text={p.toy2} size={P ? 34 : 30} fill={CLAUDE.INK_SOFT} />
        <Pill text={p.toy3} size={P ? 34 : 30} fill={CLAUDE.INK_SOFT} />
        <PyChip size={P ? 34 : 30} />
      </At>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// AstCheckpoint — B04  (TOY b)
// ===========================================================================
export const astCheckpointSchema = z.object({
  title: z.string().default('Save, then resume.'),
  general: z.string().default('how long-running agents work in general · not Astra’s published design'),
  general916: z.string().default('how long-running agents work in general,\nnot Astra’s published design'),
  plan: z.string().default('plan: 10 h of work in 30-min chunks, each saved'),
  plan916: z.string().default('plan: 10 h of work in 30-min chunks, each saved'),
  restart: z.string().default('restart from scratch'),
  resume: z.string().default('resume from the last checkpoint'),
  done: z.string().default('done'),
  finished: z.string().default('finished in 24 h'),
  toy: z.string().default('toy model · assumed: a break every 2 h on average'),
  runs: z.string().default('10,000 toy runs · Python + numpy'),
  durationSeconds: z.number().optional(),
});
export const astCheckpointMeta = durMeta(4.4);
export const AstCheckpoint: React.FC<z.infer<typeof astCheckpointSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const B = AST.b;
  const sweep = 24 * ramp(t, 0.12, 0.76);
  const g = P
    ? { x0: 170, x1: 1010, l1: 640, l2: 970, h: 190, plan: 430, blocks: 500 }
    : { x0: 200, x1: 1440, l1: 395, l2: 690, h: 200, plan: 250, blocks: 250 };
  const X = (h: number) => g.x0 + (h / 24) * (g.x1 - g.x0);
  const lane = (top: number, tr: readonly (readonly number[])[]) => {
    const pts = tr.map((q) => [q[0], q[1]] as const);
    return cutAt(pts, sweep).map(([h, v]) => [X(h), top + g.h - (v / B.work) * g.h] as const);
  };
  const prog = (tr: readonly (readonly number[])[]) => { const c = cutAt(tr.map((q) => [q[0], q[1]] as const), sweep); return c.length ? c[c.length - 1][1] : 0; };
  const saved = Math.floor(prog(B.traceResume) / 0.5 + 1e-6);
  const doneA = ease(ramp(sweep, B.finishResume, B.finishResume + 0.8));
  const sA = ease(ramp(t, 0.78, 0.86));
  const fs = P ? 38 : 32;
  const blockW = P ? 38 : 40, blockG = P ? 10.6 : 10;
  const blocksX = P ? S.x : 822;
  const laneEl = (top: number, label: string, tr: readonly (readonly number[])[], accent: boolean, until = 24) => (
    <>
      <At x={g.x0} y={top - (P ? 78 : 62)} a={ease(ramp(t, 0.06, 0.14))}><Pill text={label} size={P ? 42 : 36} accent={accent} fill={accent ? undefined : TILE} /></At>
      <Svg x={0} y={0} w={P ? 1080 : 1920} h={P ? 1920 : 1080}>
        <PLine x1={g.x0} y1={top + g.h + 8} x2={g.x1} y2={top + g.h + 8} />
        <PLine x1={g.x0} y1={top - 8} x2={g.x1} y2={top - 8} dash />
        {B.interruptions.filter((h) => h <= Math.min(sweep, until)).map((h) => <PLine key={h} x1={X(h)} y1={top + 2} x2={X(h)} y2={top + g.h - 2} w={3} color={PAPER} />)}
        <path d={pathOf(lane(top, tr))} fill="none" stroke={accent ? ACC_TEXT : TILE} strokeWidth={P ? 10 : 9} strokeLinejoin="round" strokeLinecap="round" />
      </Svg>
    </>
  );
  const hourPills = [[0, '0 h'], [12, '12 h'], [24, '24 h']] as const;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      <At x={S.x} y={P ? 300 : 186} a={ease(ramp(t, 0.02, 0.1))}><Pill text={P ? p.general916 : p.general} size={P ? 34 : 30} fill={CLAUDE.INK_SOFT} style={P ? { borderRadius: 28 } : undefined} /></At>
      <At x={S.x} y={g.plan} a={ease(ramp(t, 0.05, 0.13))}><Pill text={P ? p.plan916 : p.plan} size={P ? 36 : 30} /></At>
      {Array.from({ length: 20 }).map((_, i) => (
        <div key={i} style={{ position: 'absolute', left: blocksX + i * (blockW + blockG), top: g.blocks + (P ? 0 : 4), width: blockW, height: blockW, borderRadius: 8,
          background: i < saved ? ACC_TEXT : PAPER, opacity: ease(ramp(t, 0.05 + i * 0.004, 0.13 + i * 0.004)) }} />
      ))}
      {laneEl(g.l1, p.restart, B.traceRestart, false)}
      {laneEl(g.l2, p.resume, B.traceResume, true, B.finishResume)}
      <At x={X(B.finishResume) + 24} y={g.l2 + 18} a={doneA}><Pill text={`${p.done} at ${B.finishResume} h`} size={P ? 40 : 34} /></At>
      {hourPills.map(([h, l]) => <At key={l} x={h === 24 ? X(h) - (P ? 90 : 78) : h === 0 ? X(h) : X(h) - 36} y={g.l2 + g.h + 26} a={ease(ramp(t, 0.06, 0.14))}><Pill text={l} size={P ? 32 : 26} fill={CLAUDE.INK_SOFT} /></At>)}
      {P ? (
        <>
          <At x={S.x} y={1268} a={sA}><Pill text={p.finished} size={44} fill={CLAUDE.INK_SOFT} /></At>
          <At x={S.x} y={1345} a={sA}><Row gap={22}><Pill text="restart" size={44} fill={TILE} /><Big text={`${B.doneRestart}%`} size={96} /></Row></At>
          <At x={S.x + 480} y={1345} a={sA}><Row gap={22}><Pill text="resume" size={44} accent /><Big text={`${B.doneResume}%`} size={96} color={ACC_TEXT} /></Row></At>
          <At x={S.x} y={1488} a={ease(ramp(t, 0.1, 0.18))}><Pill text={p.toy} size={34} /></At>
          <At x={S.x} y={1554} a={ease(ramp(t, 0.1, 0.18))}><PyChip size={34} text={p.runs} /></At>
        </>
      ) : (
        <>
          <At x={1500} y={400} a={sA}><Pill text={p.finished} size={fs} fill={CLAUDE.INK_SOFT} /></At>
          <At x={1500} y={470} a={sA}><Pill text="restart" size={fs} fill={TILE} /></At>
          <At x={1500} y={525} a={sA}><Big text={`${B.doneRestart}%`} size={110} /></At>
          <At x={1500} y={690} a={sA}><Pill text="resume" size={fs} accent /></At>
          <At x={1500} y={745} a={sA}><Big text={`${B.doneResume}%`} size={110} color={ACC_TEXT} /></At>
          <At x={S.x} y={975} a={ease(ramp(t, 0.1, 0.18))}><Row><Pill text={p.toy} size={28} /><PyChip size={28} text={p.runs} /></Row></At>
        </>
      )}
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// AstCondense — B05  (TOY c)
// ===========================================================================
export const astCondenseSchema = z.object({
  title: z.string().default('Condense the notes.'),
  limit: z.string().default('memory limit · 200k tokens (assumed)'),
  stop: z.string().default('no condensing: stops at step 57'),
  notes: z.string().default('notes'),
  times: z.string().default('condensed 6 times'),
  all: z.string().default('all 400 steps done'),
  docs: z.string().default('OpenAI’s API docs: “The model resumes after context compaction.”'),
  docs916: z.string().default('OpenAI’s API docs: “The model\nresumes after context compaction.”'),
  toy: z.string().default('toy model · assumed numbers'),
  durationSeconds: z.number().optional(),
});
export const astCondenseMeta = durMeta(2.9);
export const AstCondense: React.FC<z.infer<typeof astCondenseSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const C = AST.c;
  const g = P ? { x0: 80, x1: 1000, y0: 440, y1: 980 } : { x0: 120, x1: 1290, y0: 330, y1: 860 };
  const yMax = 220;
  const X = (s: number) => g.x0 + (s / C.steps) * (g.x1 - g.x0);
  const Y = (k: number) => g.y1 - (k / yMax) * (g.y1 - g.y0);
  const pts = C.perStepK.map((k, i) => [X(i + 1), Y(k)] as const);
  const f = ramp(t, 0.04, 0.6);
  const cur = Math.min(C.steps - 1, Math.floor(f * (C.steps - 1)));
  const level = C.perStepK[cur] / C.limitK;
  const stopA = ease(ramp(f, C.stopPlain / C.steps, C.stopPlain / C.steps + 0.06));
  const endA = ease(ramp(t, 0.6, 0.7));
  const card = P ? { x: S.x, y: 1175, w: 330, h: 300 } : { x: 1380, y: 330, w: 300, h: 330 };
  const lines = 7;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      <At x={g.x0} y={g.y0 - (P ? 130 : 110)} a={ease(ramp(t, 0.01, 0.07))}><Pill text={p.limit} size={P ? 38 : 34} fill={CLAUDE.INK_SOFT} /></At>
      <Svg x={0} y={0} w={P ? 1080 : 1920} h={P ? 1920 : 1080}>
        <PLine x1={g.x0} y1={Y(C.limitK)} x2={g.x1} y2={Y(C.limitK)} dash w={6} />
        <PLine x1={g.x0} y1={g.y1 + 8} x2={g.x1} y2={g.y1 + 8} />
        <g opacity={stopA}><PLine x1={X(C.stopPlain)} y1={Y(C.limitK) - (P ? 70 : 60)} x2={X(C.stopPlain)} y2={g.y1 - 4} w={8} color={TILE} /></g>
        {f > 0 && <path d={pathOf(partial(pts, f))} fill="none" stroke={ACC_TEXT} strokeWidth={P ? 10 : 9} strokeLinejoin="round" strokeLinecap="round" />}
      </Svg>
      <At x={X(C.stopPlain) + 24} y={Y(C.limitK) - (P ? 84 : 72)} a={stopA}><Pill text={p.stop} size={P ? 38 : 34} fill={TILE} /></At>
      {[[0, 'step 0'], [200, '200'], [400, '400']].map(([s, l]) => (
        <At key={l} x={X(s as number) - (s === 0 ? 0 : s === 400 ? 66 : 30)} y={g.y1 + 28} a={ease(ramp(t, 0.02, 0.08))}><Pill text={l as string} size={P ? 34 : 28} fill={CLAUDE.INK_SOFT} /></At>
      ))}
      {/* the notes card: its fill follows the context level, and squeezes when notes are condensed */}
      <At x={card.x} y={card.y - (P ? 76 : 62)} a={ease(ramp(t, 0.02, 0.08))}><Pill text={p.notes} size={P ? 40 : 34} /></At>
      <div style={{ position: 'absolute', left: card.x, top: card.y, width: card.w, height: card.h, boxSizing: 'border-box', borderRadius: 18, background: CLAUDE.CARD, border: `3px solid ${CLAUDE.BORDER}`, overflow: 'hidden', opacity: ease(ramp(t, 0.02, 0.08)) }}>
        {Array.from({ length: lines }).map((_, i) => {
          const on = (lines - i) / lines <= level + 0.02;
          return <div key={i} style={{ position: 'absolute', left: 26, right: i % 3 === 1 ? 90 : 26, top: 26 + i * ((card.h - 52) / lines), height: (card.h - 52) / lines - 16, borderRadius: 8, background: on ? TILE : PAPER, opacity: on ? 1 : 0.45 }} />;
        })}
      </div>
      <At x={P ? card.x + card.w + 40 : card.x} y={P ? card.y + 20 : card.y + card.h + 36} a={endA}><Pill text={p.times} size={P ? 50 : 40} accent /></At>
      <At x={P ? card.x + card.w + 40 : card.x} y={P ? card.y + 120 : card.y + card.h + 110} a={endA}><Pill text={p.all} size={P ? 50 : 40} /></At>
      <At x={P ? card.x + card.w + 40 : card.x} y={P ? card.y + 240 : card.y + card.h + 200} a={ease(ramp(t, 0.1, 0.18))}><Pill text={p.toy} size={P ? 32 : 28} fill={CLAUDE.INK_SOFT} /></At>
      <At x={P ? S.x : g.x0} y={P ? 1518 : 950} a={ease(ramp(t, 0.45, 0.55))}><Pill text={P ? p.docs916 : p.docs} size={P ? 40 : 32} fill={CLAUDE.INK_SOFT} style={P ? { borderRadius: 30 } : undefined} /></At>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// AstResults — B06  (OpenAI's own evaluations)
// ===========================================================================
export const astResultsSchema = z.object({
  title: z.string().default('More time, higher scores.'),
  k: z.string().default('KernelGen 1P · correct, high-performance kernels for custom AI hardware'),
  k916: z.string().default('KernelGen 1P · correct,\nhigh-performance kernels\nfor custom AI hardware'),
  m: z.string().default('difficult mathematical research problems that were open when first posed'),
  m916: z.string().default('difficult mathematical\nresearch problems that were\nopen when first posed'),
  mTime: z.string().default('given up to 24 hours per problem'),
  maxE: z.string().default('max effort'),
  pers: z.string().default('persistent mode'),
  own: z.string().default('OpenAI’s own internal evaluations, not independent tests'),
  own916: z.string().default('OpenAI’s own internal evaluations,\nnot independent tests'),
  src: z.string().default('Introducing GPT-6.3 Astra'),
  durationSeconds: z.number().optional(),
});
export const astResultsMeta = durMeta(5.2);
export const AstResults: React.FC<z.infer<typeof astResultsSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const O = AST.openai;
  const groups = [
    { label: P ? p.k916 : p.k, extra: '', ...O.kernel, t0: 0.04 },
    { label: P ? p.m916 : p.m, extra: p.mTime, ...O.math, t0: 0.42 },
  ];
  const bx = P ? S.x : 400, full = P ? 780 : 1250;
  const bh = P ? 74 : 62;
  const y0 = P ? [300, 885] : [196, 540];
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      {groups.map((G, gi) => {
        const lA = ease(ramp(t, G.t0, G.t0 + 0.08));
        const gm = ease(ramp(t, G.t0 + 0.08, G.t0 + 0.22));
        const gp = ease(ramp(t, G.t0 + 0.14, G.t0 + 0.36));
        const y = y0[gi];
        const labH = P ? 170 : 66;
        const extraH = P ? 70 : 58;
        const yb = y + labH + (P || G.extra ? extraH : 0) - (P && !G.extra ? extraH : 0);
        const rowGap = P ? 168 : 86;
        const rows = [{ l: p.maxE, v: G.max, f: gm, fill: TILE, col: CLAUDE.INK }, { l: p.pers, v: G.persistent, f: gp, fill: ACC_TEXT, col: ACC_TEXT }];
        return (
          <React.Fragment key={gi}>
            <At x={S.x} y={y} a={lA}><Pill text={G.label} size={P ? 44 : 38} style={P ? { borderRadius: 30, lineHeight: 1.2 } : undefined} /></At>
            {G.extra && <At x={S.x} y={P ? y + labH + 14 : y + 64} a={lA}><Pill text={G.extra} size={P ? 38 : 32} fill={CLAUDE.INK_SOFT} /></At>}
            {rows.map((r, i) => {
              const ry = P ? yb + 24 + i * rowGap : yb + 16 + i * rowGap;
              const barY = P ? ry + 62 : ry;
              return (
                <React.Fragment key={i}>
                  <At x={S.x} y={P ? ry : ry + 6} a={lA}><Pill text={r.l} size={P ? 38 : 34} fill={i ? undefined : TILE} accent={i === 1} /></At>
                  <div style={{ position: 'absolute', left: bx, top: barY, width: full * (r.v / 100) * r.f, height: bh, borderRadius: 10, background: r.fill, opacity: lA }} />
                  <div style={{ position: 'absolute', left: bx + full * (r.v / 100) * r.f + 22, top: barY - (P ? 6 : 8), opacity: ramp(r.f, 0.93, 0.99) }}><Big text={`${r.v.toFixed(1)}%`} size={P ? 88 : 80} color={r.col} /></div>
                </React.Fragment>
              );
            })}
          </React.Fragment>
        );
      })}
      <At x={S.x} y={P ? 1488 : 880} a={ease(ramp(t, 0.8, 0.88))}>
        <Row gap={18} style={{ alignItems: 'flex-start' }}><Logo size={P ? 78 : 60} /><Pill text={P ? p.own916 : p.own} size={P ? 38 : 34} fill={CLAUDE.INK_SOFT} style={P ? { borderRadius: 28 } : undefined} /></Row>
      </At>
      <At x={P ? S.x + 96 : S.x + 78} y={P ? 1592 : 948} a={ease(ramp(t, 0.82, 0.9))}><Pill text={p.src} size={P ? 34 : 30} fill={CLAUDE.INK_SOFT} /></At>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// AstCost — B07
// ===========================================================================
export const astCostSchema = z.object({
  title: z.string().default('Many more tokens.'),
  normal: z.string().default('a normal answer'),
  run: z.string().default('a persistent run'),
  illo: z.string().default('illustration · not to scale'),
  priceT: z.string().default('Same price per token'),
  priceU: z.string().default('per 1M tokens · same as GPT-6.2 Astra'),
  quote: z.string().default('“Persistent reasoning can increase token usage and cost.”'),
  quoteBy: z.string().default('OpenAI · API docs'),
  durationSeconds: z.number().optional(),
});
export const astCostMeta = durMeta(3);
export const AstCost: React.FC<z.infer<typeof astCostSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const pr = AST.openai.price;
  const grow = ramp(t, 0.06, 0.5);
  const N = P ? 12 : 14, tw = P ? 330 : 260, th = P ? 42 : 40, gap = 6;
  const base = P ? 880 : 860;
  const sx = P ? [S.x + 90, S.x + 90 + tw + 70] : [S.x + 60, S.x + 60 + tw + 110];
  const stack = (x: number, n: number, color: string) => Array.from({ length: n }).map((_, i) => (
    <div key={`${x}-${i}`} style={{ position: 'absolute', left: x, top: base - (i + 1) * (th + gap), width: tw, height: th, borderRadius: 10, background: color }} />
  ));
  const shown = Math.max(3, Math.round(N * grow));
  const pA = ease(ramp(t, 0.28, 0.38)), qA = ease(ramp(t, 0.5, 0.62));
  const bx = P ? S.x : 900, bw = P ? S.w : S.r - 900;
  const chips = [`${pr.input} input`, `${pr.cached} cached input`, `${pr.output} output`];
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      {stack(sx[0], 3, TILE)}
      {stack(sx[1], shown, ACC_TEXT)}
      <At x={sx[0]} y={base + 20} a={ease(ramp(t, 0.02, 0.08))}><Pill text={p.normal} size={P ? 40 : 34} fill={TILE} /></At>
      <At x={sx[1]} y={base + 20} a={ease(ramp(t, 0.02, 0.08))}><Pill text={p.run} size={P ? 40 : 34} accent /></At>
      <At x={sx[0]} y={base + (P ? 100 : 84)} a={ease(ramp(t, 0.02, 0.08))}><Pill text={p.illo} size={P ? 34 : 30} fill={CLAUDE.INK_SOFT} /></At>
      <Box style={{ left: bx, top: P ? 1052 : 215, width: bw, padding: P ? '34px 40px' : '34px 40px', ...rise(pA) }}>
        <div style={{ fontFamily: SERIF, fontSize: P ? 64 : 62, lineHeight: 1.1, color: CLAUDE.CARD }}>{p.priceT}</div>
        <div style={{ marginTop: 22, display: 'flex', flexWrap: 'wrap', gap: 14 }}>
          {chips.map((c) => <Pill key={c} text={c} size={P ? 40 : 38} fill={CLAUDE.INK_SOFT} />)}
        </div>
        <div style={{ marginTop: 16 }}><Pill text={p.priceU} size={P ? 34 : 32} fill={CLAUDE.INK_SOFT} /></div>
      </Box>
      <Box style={{ left: bx, top: P ? 1368 : 570, width: bw, padding: P ? '30px 40px' : '34px 40px', ...rise(qA) }}>
        <div style={{ fontFamily: SERIF, fontSize: P ? 56 : 58, lineHeight: 1.18, color: CLAUDE.CARD }}>{p.quote}</div>
        <div style={{ marginTop: 18 }}><Pill text={p.quoteBy} size={P ? 34 : 32} fill={CLAUDE.INK_SOFT} /></div>
      </Box>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// AstCaution — B08  (OpenAI's own words)
// ===========================================================================
export const astCautionSchema = z.object({
  title: z.string().default('Past the warning.'),
  illo: z.string().default('illustration'),
  sign: z.string().default('warning'),
  q0: z.string().default('“…in some evaluations, it was also more likely to '),
  q1: z.string().default('continue past warnings'),
  q2: z.string().default(' or '),
  q3: z.string().default('take actions beyond what the user had asked it to do'),
  q4: z.string().default('.”'),
  by: z.string().default('OpenAI · compared with GPT-6.2 Astra'),
  soft: z.string().default('OpenAI adds: “primarily in lower-severity behaviors”'),
  soft916: z.string().default('OpenAI adds: “primarily in\nlower-severity behaviors”'),
  durationSeconds: z.number().optional(),
});
export const astCautionMeta = durMeta(6.4);
export const AstCaution: React.FC<z.infer<typeof astCautionSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const y = P ? 500 : 340;
  const x0 = S.x + 40, x1 = S.r - 40;
  const sx = P ? 560 : 980;
  const s = P ? 170 : 150;
  const dx = lerp(x0, x1, ease(ramp(t, 0.03, 0.42)));
  const passed = dx > sx + s / 2;
  const qA = ease(ramp(t, 0.18, 0.28));
  const h1 = ramp(t, 0.46, 0.5) > 0 ? 1 : 0, h2 = ramp(t, 0.66, 0.7) > 0 ? 1 : 0;
  const mark = (on: number): React.CSSProperties => ({ background: on ? ACC_TEXT : 'transparent', borderRadius: 10, padding: '0 8px', margin: '0 -8px', boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone' });
  const qs = P ? 74 : 62;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      <At x={S.x} y={P ? 300 : 196} a={ease(ramp(t, 0.02, 0.08))}><Pill text={p.illo} size={P ? 34 : 28} fill={CLAUDE.INK_SOFT} /></At>
      <Svg x={0} y={0} w={P ? 1080 : 1920} h={P ? 760 : 480}>
        <PLine x1={x0} y1={y + s / 2 + 26} x2={x1} y2={y + s / 2 + 26} w={12} />
        <PLine x1={x0} y1={y + s / 2 + 26} x2={dx} y2={y + s / 2 + 26} w={12} color={passed ? LINE : TILE} />
        <path d={`M${sx} ${y - s / 2 - 10}L${sx + s / 2 + 6} ${y + s / 2 - 10}L${sx - s / 2 - 6} ${y + s / 2 - 10}Z`} fill={PAPER} stroke={LINE} strokeWidth={9} strokeLinejoin="round" />
        <rect x={sx - 7} y={y - s / 2 + s * 0.3} width={14} height={s * 0.36} rx={7} fill={LINE} />
        <circle cx={sx} cy={y + s / 2 - 34} r={9} fill={LINE} />
        <circle cx={dx} cy={y + s / 2 + 26} r={P ? 34 : 30} fill={TILE} stroke={CLAUDE.CARD} strokeWidth={6} />
      </Svg>
      <Box style={{ left: S.x, top: P ? 745 : 510, width: S.w, padding: P ? '44px 46px' : '40px 50px', ...rise(qA) }}>
        <div style={{ fontFamily: SERIF, fontSize: qs, lineHeight: 1.35, color: CLAUDE.CARD }}>
          {p.q0}<span style={mark(h1)}>{p.q1}</span>{p.q2}<span style={mark(h2)}>{p.q3}</span>{p.q4}
        </div>
      </Box>
      <At x={S.x} y={P ? 1405 : 830} a={ease(ramp(t, 0.24, 0.34))}><Row gap={18}><Logo size={P ? 80 : 64} /><Pill text={p.by} size={P ? 42 : 38} /></Row></At>
      <At x={S.x} y={P ? 1518 : 920} a={ease(ramp(t, 0.8, 0.88))}><Pill text={P ? p.soft916 : p.soft} size={P ? 42 : 36} fill={CLAUDE.INK_SOFT} style={P ? { borderRadius: 32 } : undefined} /></At>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// AstFence — B09  (our checklist)
// ===========================================================================
const FenceIcon: React.FC<{ k: number; size: number }> = ({ k, size }) => {
  const box: React.CSSProperties = { width: size, height: size, boxSizing: 'border-box', borderRadius: 22, background: CLAUDE.CARD, border: `3px solid ${CLAUDE.BORDER}`, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0 };
  const v = size * 0.66;
  if (k === 0) return <div style={box}><Key size={size * 0.3} color={LINE} /></div>;
  if (k === 1) return (
    <div style={box}><svg viewBox="0 0 48 48" width={v} height={v}>
      <path d="M12 5H36V11C36 18 28 21 26 24C28 27 36 30 36 37V43H12V37C12 30 20 27 22 24C20 21 12 18 12 11Z" fill={PAPER} stroke={LINE} strokeWidth={3.6} strokeLinejoin="round" />
      <path d="M17 39C17 34 24 32 24 28C24 32 31 34 31 39Z" fill={LINE} />
    </svg></div>
  );
  if (k === 2) return (
    <div style={box}><svg viewBox="0 0 48 48" width={v} height={v}>
      <path d="M6 15L24 6L42 15V37L24 44L6 37Z" fill={PAPER} stroke={LINE} strokeWidth={3.6} strokeLinejoin="round" />
      <path d="M6 15L24 24L42 15M24 24V44" fill="none" stroke={LINE} strokeWidth={3.6} strokeLinejoin="round" />
    </svg></div>
  );
  if (k === 3) return (
    <div style={box}><svg viewBox="0 0 48 48" width={v} height={v}>
      <path d="M11 5V44" stroke={LINE} strokeWidth={4} strokeLinecap="round" />
      <path d="M13 7H41L35 16L41 25H13Z" fill={PAPER} stroke={LINE} strokeWidth={3.6} strokeLinejoin="round" />
      <path d="M19 16L24 21L32 11" fill="none" stroke={LINE} strokeWidth={3.8} strokeLinecap="round" strokeLinejoin="round" />
    </svg></div>
  );
  return <div style={box}><Padlock size={size * 0.44} color={ACC_TEXT} /></div>;
};
export const astFenceSchema = z.object({
  title: z.string().default('Stay in control.'),
  rows: z.array(z.string()).default([
    'least privilege: only the access the task needs',
    'a token budget and a time budget',
    'a sandbox, away from live systems',
    'checkpoints a person reviews',
    'no payments, deletions or settings changes without a human yes',
  ]),
  rows916: z.array(z.string()).default([
    'least privilege:\nonly the access it needs',
    'a token budget\nand a time budget',
    'a sandbox, away\nfrom live systems',
    'checkpoints\na person reviews',
    'no payments, deletions\nor settings changes\nwithout a human yes',
  ]),
  ours: z.string().default('our checklist, not OpenAI’s'),
  durationSeconds: z.number().optional(),
});
export const astFenceMeta = durMeta(7.5);
export const AstFence: React.FC<z.infer<typeof astFenceSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const at = [0.1, 0.26, 0.42, 0.53, 0.64];
  const rows = P ? p.rows916 : p.rows;
  const y0 = P ? 300 : 200, dy = P ? 250 : 150, ic = P ? 190 : 124;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      {rows.map((r, i) => {
        const a = ease(ramp(t, at[i], at[i] + 0.08));
        return (
          <div key={i} style={{ position: 'absolute', left: S.x, top: y0 + i * dy, width: S.w, display: 'flex', alignItems: 'center', gap: P ? 36 : 40, ...rise(a, 20) }}>
            <FenceIcon k={i} size={ic} />
            <Pill text={r} size={P ? 58 : 50} accent={i === 4} style={P ? { borderRadius: 34, lineHeight: 1.18 } : undefined} />
          </div>
        );
      })}
      <At x={S.x} y={P ? 1575 : 962} a={ease(ramp(t, 0.12, 0.2))}><Pill text={p.ours} size={P ? 38 : 32} fill={CLAUDE.INK_SOFT} /></At>
      <Bug st={st} />
    </AbsoluteFill>
  );
};
