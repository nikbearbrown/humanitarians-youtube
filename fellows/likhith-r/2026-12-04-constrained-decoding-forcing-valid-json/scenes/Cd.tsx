/**
 * Cd.tsx — reel-local, DUAL-ASPECT Remotion components for
 * claude-hai-constrained-decoding ("Constrained Decoding: Forcing Valid JSON", @HumanitariansAI).
 *
 * Same contract as Dqn.tsx (stage helpers from JevExplainer.tsx): each component lays out natively
 * for 16:9 (<Name>) and 9:16 (<Name>916) — never a crop — and every motion is a pure function of
 * progress, conformed via `durationSeconds`. Every number from OUR run comes from ./cdData.ts, which is
 * GENERATED from the reel's evidence/cd_toy.json (seeded numpy toy: 30-token vocabulary, a hand-written
 * FSM mask, 1,000 generations per decoder). Paper / vendor numbers (OpenAI 100% vs under 40%) are
 * citations, listed in the reel's FACTCHECK.md.
 * GATE T lessons baked in: small text sits in FILLED chips (INK / ACC_TEXT), never as bare ink on cream;
 * wide accent fills use ACC_TEXT (#A44A32), never SPARK; serif lines in 9:16 stay ≥ 88 px.
 *
 *   CdCrash  — B02: json.loads(reply) crashes on a chatty first sentence and on a missing brace
 *   CdSample — B03: 30-token vocabulary → a logit each → softmax → one token sampled (our run's step)
 *   CdFsm    — B04: JSON schema → grammar → finite-state machine
 *   CdMask   — B05: the same step, masked: illegal tokens → −∞, renormalised, sampled
 *   CdIndex  — B06: one token spans three grammar symbols; precomputed index per state (Willard & Louf)
 *   CdProof  — B07: our run (free vs masked); OpenAI Structured Outputs; llama.cpp GBNF
 *   CdCatch  — B08: valid ≠ correct (our 'Sure' sample); Tam et al. 2024; think first, format last
 *   CdMenu   — B09: where it's used; the grammar sets the menu, the model picks
 */
import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { z } from 'zod';
import { CLAUDE } from './tokens/claude';
import { SERIF, SANS, MONO, ACC_TEXT, ramp, ease, useStage, durMeta, Bug, Title, Spark, Card } from './JevExplainer';
import { CD } from './cdData';

const W = (P: boolean) => (P ? 1080 : 1920);
const lerp = (a: number, b: number, p: number) => a + (b - a) * p;
const fmtInt = (n: number) => Math.round(n).toLocaleString('en-US');
const pct = (x: number, d = 1) => `${(x * 100).toFixed(d)}%`;
const shown = (tok: string) => (tok === ' ' ? 'space' : tok === '\n' ? '\\n' : tok === '<eos>' ? 'EOS' : tok);
const typed = (s: string, p: number) => s.slice(0, Math.round(s.length * Math.max(0, Math.min(1, p))));

type StepTok = { token: string; p: number; legal?: boolean; logit?: number };
const STEP = CD.step as unknown as {
  prefix: string; state: string; before: StepTok[]; after: StepTok[]; legal_mass_before: number; picked: string;
  all_tokens: Array<{ token: string; logit: number; p: number; legal: boolean }>;
};
const VOCAB = CD.vocab as unknown as string[];
const ROWS = CD.indexRows as unknown as Array<{ state: string; allowed: string[] }>;

const Pill: React.FC<{ text: string; size: number; a?: number; accent?: boolean; fill?: string; mono?: boolean; style?: React.CSSProperties }> = ({ text, size, a = 1, accent, fill, mono, style }) => (
  <span style={{
    display: 'inline-block', padding: `${size * 0.16}px ${size * 0.42}px`, borderRadius: size, boxSizing: 'border-box',
    background: fill ?? (accent ? ACC_TEXT : CLAUDE.INK),
    fontFamily: mono ? MONO : SANS, fontSize: size, lineHeight: 1.1, color: CLAUDE.CARD, opacity: a, whiteSpace: 'pre', ...style,
  }}>{text}</span>
);

// a token chip: mono, filled
const Tok: React.FC<{ tok: string; size: number; accent?: boolean; soft?: boolean; a?: number; style?: React.CSSProperties }> = ({ tok, size, accent, soft, a = 1, style }) => (
  <span style={{
    display: 'inline-flex', alignItems: 'center', justifyContent: 'center', padding: `${size * 0.14}px ${size * 0.34}px`, borderRadius: size * 0.28,
    background: accent ? ACC_TEXT : soft ? CLAUDE.INK_SOFT : CLAUDE.INK, fontFamily: MONO, fontSize: size, lineHeight: 1.1, color: CLAUDE.CARD,
    whiteSpace: 'pre', opacity: a, boxSizing: 'border-box', ...style,
  }}>{shown(tok)}</span>
);

const CodeCard: React.FC<{ x: number; y: number; w: number; h?: number; a?: number; size: number; children?: React.ReactNode; style?: React.CSSProperties }> = ({ x, y, w, h, a = 1, size, children, style }) => (
  <div style={{
    position: 'absolute', left: x, top: y, width: w, height: h, boxSizing: 'border-box', borderRadius: 14, background: CLAUDE.INK,
    padding: `${size * 0.5}px ${size * 0.7}px`, fontFamily: MONO, fontSize: size, lineHeight: 1.35, color: CLAUDE.CARD,
    whiteSpace: 'pre-wrap', wordBreak: 'normal', overflowWrap: 'anywhere', opacity: a, transform: `translateY(${(1 - a) * 16}px)`, ...style,
  }}>{children}</div>
);

const Arrow: React.FC<{ size?: number; color?: string; down?: boolean }> = ({ size = 1, color, down }) => (
  <svg viewBox="0 0 20 16" style={{ width: `${size}em`, height: `${size * 0.8}em`, verticalAlign: '-0.05em', overflow: 'visible', color: color ?? CLAUDE.INK, transform: down ? 'rotate(90deg)' : undefined, flexShrink: 0 }}>
    <path d="M1 8H18M11 1.5L18 8L11 14.5" fill="none" stroke="currentColor" strokeWidth={2.4} strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

const PaperCard: React.FC<{ x: number; y: number; w: number; h: number; a: number; title: string; who: string; year: string; P: boolean; size?: number }> = ({ x, y, w, h, a, title, who, year, P, size }) => (
  <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, borderRadius: 14, background: CLAUDE.INK, opacity: a,
    transform: `translateY(${(1 - a) * 20}px)`, boxSizing: 'border-box', padding: P ? '26px 36px' : '34px 40px', display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
    <div style={{ fontFamily: SERIF, fontSize: size ?? (P ? 54 : 54), lineHeight: 1.1, color: CLAUDE.CARD }}>{title}</div>
    <div style={{ display: 'flex', alignItems: 'baseline', justifyContent: 'space-between', gap: 20 }}>
      <div style={{ fontFamily: SANS, fontSize: P ? 38 : 38, color: CLAUDE.CARD }}>{who}</div>
      <div style={{ fontFamily: SERIF, fontSize: P ? 72 : 76, color: CLAUDE.CARD, lineHeight: 1 }}>{year}</div>
    </div>
  </div>
);

// ===========================================================================
// CdCrash — B02: you ask for JSON, json.loads crashes
// ===========================================================================
export const cdCrashSchema = z.object({
  title: z.string().default('Ask for JSON. Get a crash.'),
  code: z.string().default('data = json.loads(reply)'),
  tags: z.array(z.string()).default(['a chatty first sentence', 'a missing brace']),
  replies: z.array(z.string()).default(['Sure! Here it is: {"age":42,"name":"Ann"}', '{"age":42,"name":"Ann"']),
  errors: z.array(z.string()).default(['JSONDecodeError: Expecting value', "JSONDecodeError: Expecting ',' delimiter"]),
  sparkLine: z.string().default('One slip, one crash.'),
  durationSeconds: z.number().optional(),
});
export const cdCrashMeta = durMeta(4.2);
export const CdCrash: React.FC<z.infer<typeof cdCrashSchema>> = ({ title, code, tags, replies, errors, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const cIn = ease(ramp(t, 0.02, 0.1));
  const win = [[0.1, 0.3], [0.4, 0.6]];
  const eIn = (i: number) => ease(ramp(t, win[i][1] + 0.02, win[i][1] + 0.09));
  const rowY = P ? [500, 920] : [330, 630];
  const fs = P ? 48 : 50;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <CodeCard x={S.x} y={P ? 300 : 200} w={S.w} a={cIn} size={P ? 52 : 54}>{code}</CodeCard>
      {replies.map((r, i) => {
        const tagA = ease(ramp(t, win[i][0] - 0.04, win[i][0] + 0.02));
        const caret = t > win[i][0] && t < win[i][1] + 0.02 ? '▌' : '';
        return (
          <div key={i} style={{ position: 'absolute', left: S.x, top: rowY[i], width: S.w, display: 'flex', flexDirection: 'column', gap: P ? 16 : 16 }}>
            <div style={{ opacity: tagA, display: 'flex', alignItems: 'center', gap: 18 }}>
              <Pill text={`reply ${i + 1}`} size={P ? 38 : 40} fill={CLAUDE.INK_SOFT} />
              <Pill text={tags[i]} size={P ? 38 : 40} />
            </div>
            <div style={{ position: 'relative', boxSizing: 'border-box', borderRadius: 14, background: CLAUDE.INK, opacity: tagA,
              padding: `${fs * 0.45}px ${fs * 0.6}px`, fontFamily: MONO, fontSize: fs, lineHeight: 1.3, color: CLAUDE.CARD, whiteSpace: 'pre-wrap', wordBreak: 'normal', overflowWrap: 'anywhere', minHeight: fs * 2.2 }}>
              {typed(r, ramp(t, win[i][0], win[i][1]))}{caret}
            </div>
            <div style={{ opacity: eIn(i), transform: `translateY(${(1 - eIn(i)) * 12}px)` }}>
              <Pill text={errors[i]} size={P ? 36 : 42} accent={i === 1} fill={i === 0 ? CLAUDE.INK : undefined} mono />
            </div>
          </div>
        );
      })}
      <Spark st={st} text={sparkLine} at={0.8} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// CdSample — B03: next-token sampling over our toy vocabulary (one real step of our run)
// ===========================================================================
export const cdSampleSchema = z.object({
  title: z.string().default('One token at a time'),
  vocabLabel: z.string().default('our toy vocabulary: 30 tokens'),
  scoreLabel: z.string().default('score (logit)'),
  probLabel: z.string().default('softmax → probability'),
  sampledLabel: z.string().default('sampled'),
  riskNote: z.string().default('of this step’s odds would break the JSON'),
  sparkLine: z.string().default('Nothing knows JSON.'),
  durationSeconds: z.number().optional(),
});
export const cdSampleMeta = durMeta(5.6);
export const CdSample: React.FC<z.infer<typeof cdSampleSchema>> = ({ title, vocabLabel, scoreLabel, probLabel, sampledLabel, riskNote, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const pre = ease(ramp(t, 0.02, 0.1));
  const gIn = (i: number) => ease(ramp(t, 0.05 + i * 0.004, 0.12 + i * 0.004));
  const bIn = ease(ramp(t, 0.18, 0.34));          // logit bars grow
  const sm = ease(ramp(t, 0.42, 0.56));           // logits → probabilities
  const pick = ease(ramp(t, 0.62, 0.7));
  const risk = ease(ramp(t, 0.7, 0.78));
  const top = STEP.all_tokens.slice(0, 6);
  const maxL = Math.max(...top.map((r) => r.logit));
  const maxP = Math.max(...top.map((r) => r.p));
  const picked = STEP.picked;
  // layout
  const prefY = P ? 270 : 196;
  const gx = S.x, gy = P ? 410 : 340, cols = P ? 6 : 6, gw = P ? S.w : 760;
  const cw = gw / cols, chH = P ? 58 : 64;
  const bx = P ? S.x : S.x + 840, by = P ? 840 : 410, bw = P ? S.w : S.r - bx;
  const rowH = P ? 62 : 70;
  const barMax = P ? 480 : 560;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <CodeCard x={S.x} y={prefY} w={S.w} a={pre} size={P ? 44 : 46}>
        {STEP.prefix}<span style={{ color: '#E8B5A2' }}>{pick > 0.5 ? shown(picked) : '▌'}</span>
      </CodeCard>
      {/* vocabulary grid */}
      {VOCAB.map((tok, i) => {
        const r = Math.floor(i / cols), c = i % cols;
        const isPick = tok === picked && pick > 0.5;
        return (
          <div key={i} style={{ position: 'absolute', left: gx + c * cw, top: gy + r * chH, width: cw - 12, height: chH - 12, display: 'flex' }}>
            <Tok tok={tok} size={P ? 30 : 32} accent={isPick} a={gIn(i)} style={{ width: '100%', height: '100%' }} />
          </div>
        );
      })}
      <div style={{ position: 'absolute', left: gx, top: gy + 5 * chH + (P ? 6 : 14), opacity: gIn(29) }}>
        <Pill text={vocabLabel} size={P ? 36 : 38} fill={CLAUDE.INK_SOFT} />
      </div>
      {/* bars: logits morph into probabilities */}
      <div style={{ position: 'absolute', left: bx, top: by - (P ? 66 : 72), opacity: bIn * (1 - sm) }}><Pill text={scoreLabel} size={P ? 36 : 38} /></div>
      <div style={{ position: 'absolute', left: bx, top: by - (P ? 66 : 72), opacity: bIn * sm }}><Pill text={probLabel} size={P ? 36 : 38} /></div>
      {top.map((r, i) => {
        const v = lerp(r.logit / maxL, r.p / maxP, sm) * bIn;
        const isPick = r.token === picked && pick > 0;
        const label = sm < 0.5 ? r.logit.toFixed(1) : r.p.toFixed(3);
        return (
          <div key={i} style={{ position: 'absolute', left: bx, top: by + i * rowH, width: bw, height: rowH - 14, display: 'flex', alignItems: 'center', gap: 18, opacity: bIn }}>
            <span style={{ width: P ? 120 : 130, display: 'inline-flex' }}><Tok tok={r.token} size={P ? 34 : 36} accent={isPick && pick > 0.5} /></span>
            <div style={{ width: barMax * Math.max(0, v), height: P ? 40 : 44, background: isPick && pick > 0.5 ? ACC_TEXT : CLAUDE.INK, borderRadius: 8 }} />
            <Pill text={label} size={P ? 34 : 36} mono fill={CLAUDE.INK_SOFT} />
            {isPick && <Pill text={sampledLabel} size={P ? 34 : 36} accent a={pick} />}
          </div>
        );
      })}
      <div style={{ position: 'absolute', left: bx, top: by + 6 * rowH + (P ? 10 : 16), width: bw, opacity: risk, display: 'flex', gap: 14, alignItems: 'center', flexWrap: 'wrap' }}>
        <Pill text={pct(1 - STEP.legal_mass_before)} size={P ? 40 : 42} accent />
        <Pill text={riskNote} size={P ? 34 : 36} />
      </div>
      <Spark st={st} text={sparkLine} at={0.8} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// CdFsm — B04: schema → grammar → finite-state machine
// ===========================================================================
export const cdFsmSchema = z.object({
  title: z.string().default('From schema to machine'),
  schemaLabel: z.string().default('JSON schema'),
  schemaLines: z.array(z.string()).default(['{ "age":  integer 0–99,', '  "name": 1–5 letters }']),
  grammarLabel: z.string().default('grammar'),
  grammarLines: z.array(z.string()).default([`OBJ  = '{"age":' AGE ',"name":"' NAME '"}'`, 'AGE  = 0 | [1-9][0-9]?', 'NAME = [A-Za-z]{1,5}']),
  nodes: z.array(z.string()).default(['{"age":', '0–99', ',"name":"', 'A–z ×5', '"', '}', 'done']),
  fsmLabel: z.string().default('finite-state machine · our toy: 27 states'),
  sparkLine: z.string().default('It knows what comes next.'),
  durationSeconds: z.number().optional(),
});
export const cdFsmMeta = durMeta(3.3);
export const CdFsm: React.FC<z.infer<typeof cdFsmSchema>> = ({ title, schemaLabel, schemaLines, grammarLabel, grammarLines, nodes, fsmLabel, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const sIn = ease(ramp(t, 0.02, 0.12));
  const gIn = ease(ramp(t, 0.16, 0.28));
  const nIn = (i: number) => ease(ramp(t, 0.32 + i * 0.04, 0.38 + i * 0.04));
  const cur = Math.min(nodes.length - 1, Math.floor(ramp(t, 0.6, 0.92) * nodes.length));
  const live = t > 0.6;
  const fsS = P ? 44 : 36;
  const cardW = P ? S.w : 640;
  const gxL = P ? S.x : S.r - (S.w - cardW - 110);
  const gW = P ? S.w : S.w - cardW - 110;
  const nodeRows = P ? [nodes.slice(0, 3), nodes.slice(3)] : [nodes];
  const ny = P ? [920, 1060] : [600];
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 290 : 200, opacity: sIn }}><Pill text={schemaLabel} size={P ? 38 : 40} fill={CLAUDE.INK_SOFT} /></div>
      <CodeCard x={S.x} y={P ? 360 : 270} w={cardW} a={sIn} size={fsS}>{schemaLines.join('\n')}</CodeCard>
      {!P && <div style={{ position: 'absolute', left: S.x + cardW + 20, top: 320, fontSize: 70, opacity: gIn }}><Arrow /></div>}
      <div style={{ position: 'absolute', left: gxL, top: P ? 590 : 200, opacity: gIn }}><Pill text={grammarLabel} size={P ? 38 : 40} fill={CLAUDE.INK_SOFT} /></div>
      <CodeCard x={gxL} y={P ? 660 : 270} w={gW} a={gIn} size={P ? 30 : 33}>{grammarLines.join('\n')}</CodeCard>
      {nodeRows.map((row, ri) => (
        <div key={ri} style={{ position: 'absolute', left: S.x, top: ny[ri], width: S.w, display: 'flex', alignItems: 'center', gap: P ? 14 : 12, justifyContent: P ? 'flex-start' : 'center' }}>
          {(ri === 0) && <span style={{ width: P ? 40 : 46, height: P ? 40 : 46, borderRadius: 999, background: CLAUDE.INK, opacity: nIn(0), flexShrink: 0 }} />}
          {row.map((n, k) => {
            const i = ri === 0 ? k : k + nodeRows[0].length;
            const on = live && i === cur;
            return (
              <React.Fragment key={i}>
                {(k > 0 || ri === 0) && <span style={{ fontSize: P ? 46 : 44, opacity: nIn(i), display: 'inline-flex' }}><Arrow /></span>}
                <span style={{ opacity: nIn(i), display: 'inline-flex' }}><Tok tok={n} size={P ? 46 : 42} accent={on} /></span>
              </React.Fragment>
            );
          })}
        </div>
      ))}
      <div style={{ position: 'absolute', left: S.x, top: P ? 1190 : 740, width: S.w, display: 'flex', justifyContent: P ? 'flex-start' : 'center', opacity: nIn(nodes.length - 1) }}>
        <Pill text={fsmLabel} size={P ? 36 : 40} />
      </div>
      <Spark st={st} text={sparkLine} at={0.8} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// CdMask — B05: the same step, masked
// ===========================================================================
export const cdMaskSchema = z.object({
  title: z.string().default('One masked step'),
  stateLabel: z.string().default('state: name has 5 letters, the max'),
  minusInf: z.string().default('−∞'),
  renormLabel: z.string().default('legal tokens held'),
  renormTo: z.string().default('renormalised to 100%'),
  sparkLine: z.string().default('Only legal tokens.'),
  durationSeconds: z.number().optional(),
});
export const cdMaskMeta = durMeta(4.8);
export const CdMask: React.FC<z.infer<typeof cdMaskSchema>> = ({ title, stateLabel, minusInf, renormLabel, renormTo, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const pre = ease(ramp(t, 0.02, 0.1));
  const rIn = (i: number) => ease(ramp(t, 0.1 + i * 0.025, 0.18 + i * 0.025));
  const kill = ease(ramp(t, 0.34, 0.46));
  const renorm = ease(ramp(t, 0.5, 0.64));
  const pick = ease(ramp(t, 0.7, 0.78));
  const after = new Map(STEP.after.map((a) => [a.token, a.p] as [string, number]));
  const rows = STEP.before;
  const rowH = P ? 100 : 84;
  const ry = P ? 540 : 330;
  const barMax = P ? 440 : 720;
  const pMax = 0.6;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <CodeCard x={S.x} y={P ? 270 : 196} w={S.w} a={pre} size={P ? 46 : 46}>
        {STEP.prefix}<span style={{ color: '#E8B5A2' }}>{pick > 0.5 ? shown(STEP.picked) : '▌'}</span>
      </CodeCard>
      <div style={{ position: 'absolute', left: S.x, top: P ? 430 : 270 + 40, opacity: pre, ...(P ? {} : { display: 'none' }) }}>
        <Pill text={stateLabel} size={36} fill={CLAUDE.INK_SOFT} />
      </div>
      {rows.map((r, i) => {
        const legal = !!r.legal;
        const pNow = legal ? lerp(r.p, after.get(r.token) ?? r.p, renorm) : r.p * (1 - kill);
        const isPick = r.token === STEP.picked && pick > 0.5;
        const label = !legal && kill > 0.5 ? minusInf : pNow.toFixed(3);
        return (
          <div key={i} style={{ position: 'absolute', left: S.x, top: ry + i * rowH, width: S.w, height: rowH - 16, display: 'flex', alignItems: 'center', gap: 18,
            opacity: rIn(i) * (legal ? 1 : lerp(1, 0.5, kill)) }}>
            <span style={{ width: P ? 130 : 140, display: 'inline-flex' }}><Tok tok={r.token} size={P ? 38 : 40} accent={isPick} soft={!legal && kill > 0.5} /></span>
            <div style={{ width: barMax * Math.min(1, pNow / pMax), height: P ? 46 : 48, background: isPick ? ACC_TEXT : CLAUDE.INK, borderRadius: 8 }} />
            <Pill text={label} size={P ? 36 : 38} mono fill={!legal && kill > 0.5 ? CLAUDE.INK_SOFT : CLAUDE.INK} />
            {!P && i === 0 && <span style={{ marginLeft: 'auto', opacity: pre }}><Pill text={stateLabel} size={36} fill={CLAUDE.INK_SOFT} /></span>}
          </div>
        );
      })}
      <div style={{ position: 'absolute', left: S.x, top: ry + rows.length * rowH + (P ? 10 : 6), width: S.w, display: 'flex', gap: 14, alignItems: 'center', flexWrap: 'wrap', opacity: renorm }}>
        <Pill text={`${renormLabel} ${pct(STEP.legal_mass_before)}`} size={P ? 36 : 38} />
        <span style={{ fontSize: 44, display: 'inline-flex' }}><Arrow /></span>
        <Pill text={renormTo} size={P ? 36 : 38} />
      </div>
      <Spark st={st} text={sparkLine} at={0.82} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// CdIndex — B06: tokens don't match grammar symbols; precompute per state
// ===========================================================================
export const cdIndexSchema = z.object({
  title: z.string().default('The hard part'),
  token: z.string().default('"},'),
  symbols: z.array(z.object({ sym: z.string(), meaning: z.string() })).default([
    { sym: '"', meaning: 'ends a string' }, { sym: '}', meaning: 'ends an object' }, { sym: ',', meaning: 'next item' },
  ]),
  oneToken: z.string().default('one token, three grammar symbols'),
  paper: z.string().default('Efficient Guided Generation for Large Language Models'),
  who: z.string().default('Willard & Louf · Outlines · arXiv'),
  year: z.string().default('2023'),
  indexLabel: z.string().default('precomputed: state → legal tokens'),
  slow: z.string().default('scan all 30 tokens'),
  fast: z.string().default('1 lookup'),
  everyStep: z.string().default('every step:'),
  sparkLine: z.string().default('Precompute, then look up.'),
  durationSeconds: z.number().optional(),
});
export const cdIndexMeta = durMeta(5.5);
export const CdIndex: React.FC<z.infer<typeof cdIndexSchema>> = ({ title, token, symbols, oneToken, paper, who, year, indexLabel, slow, fast, everyStep, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const tIn = ease(ramp(t, 0.02, 0.1));
  const sIn = (i: number) => ease(ramp(t, 0.1 + i * 0.05, 0.17 + i * 0.05));
  const pIn = ease(ramp(t, 0.34, 0.44));
  const iIn = (i: number) => ease(ramp(t, 0.46 + i * 0.05, 0.53 + i * 0.05));
  const sl = ease(ramp(t, 0.3, 0.38));
  const strike = ease(ramp(t, 0.66, 0.72));
  const fa = ease(ramp(t, 0.7, 0.78));
  const r1y = P ? 270 : 200;
  const paperY = P ? 530 : 420, paperW = P ? S.w : 620, paperH = P ? 220 : 300;
  const tx = P ? S.x : S.x + paperW + 60, tw = P ? S.w : S.r - tx;
  const ty = P ? 780 : 420;
  const rowH = P ? 72 : 70;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: r1y, width: S.w, display: 'flex', alignItems: P ? 'flex-start' : 'center', gap: P ? 18 : 26, flexDirection: P ? 'column' : 'row' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 22, opacity: tIn }}>
          <Tok tok={token} size={P ? 64 : 72} accent />
          <span style={{ fontSize: P ? 54 : 60, display: 'inline-flex' }}><Arrow /></span>
        </div>
        <div style={{ display: 'flex', gap: P ? 12 : 18, flexWrap: 'wrap' }}>
          {symbols.map((s, i) => (
            <span key={i} style={{ display: 'inline-flex', alignItems: 'center', gap: 10, opacity: sIn(i) }}>
              <Tok tok={s.sym} size={P ? 40 : 44} />
              <Pill text={s.meaning} size={P ? 32 : 36} fill={CLAUDE.INK_SOFT} />
            </span>
          ))}
        </div>
      </div>
      <div style={{ position: 'absolute', left: S.x, top: P ? 470 : 320, opacity: sIn(2) }}><Pill text={oneToken} size={P ? 38 : 40} /></div>
      <PaperCard x={S.x} y={paperY} w={paperW} h={paperH} a={pIn} title={paper} who={who} year={year} P={P} size={P ? 48 : 48} />
      <div style={{ position: 'absolute', left: tx, top: ty - (P ? 0 : 0), width: tw, opacity: iIn(0) }}>
        <Pill text={indexLabel} size={P ? 36 : 38} fill={CLAUDE.INK_SOFT} />
      </div>
      {ROWS.map((r, i) => (
        <div key={i} style={{ position: 'absolute', left: tx, top: ty + 70 + i * rowH, width: tw, display: 'flex', alignItems: 'center', gap: 12, opacity: iIn(i) }}>
          <Pill text={r.state} size={P ? 30 : 32} style={{ minWidth: P ? 320 : 300, textAlign: 'center' }} />
          <span style={{ fontSize: 40, display: 'inline-flex' }}><Arrow /></span>
          {r.allowed.map((a, k) => <Tok key={k} tok={a} size={P ? 32 : 34} accent={r.state === 'name 5 letters'} />)}
        </div>
      ))}
      <div style={{ position: 'absolute', left: P ? S.x : tx, top: P ? 1150 + 30 : ty + 70 + ROWS.length * rowH + 14, display: 'flex', alignItems: 'center', gap: 14, opacity: sl }}>
        <Pill text={everyStep} size={P ? 36 : 38} fill={CLAUDE.INK_SOFT} />
        <span style={{ position: 'relative', display: 'inline-block' }}>
          <span style={{ position: 'absolute', left: 14, right: 14, top: '50%', height: 6, marginTop: -3, background: CLAUDE.SPARK, transformOrigin: 'left', transform: `scaleX(${strike})`, zIndex: 0 }} />
          <Pill text={slow} size={P ? 36 : 38} style={{ position: 'relative', zIndex: 1, opacity: 0.999 }} fill={strike > 0.5 ? CLAUDE.INK_SOFT : CLAUDE.INK} />
        </span>
        <span style={{ fontSize: 40, display: 'inline-flex', opacity: fa }}><Arrow /></span>
        <Pill text={fast} size={P ? 36 : 38} accent a={fa} />
      </div>
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// CdProof — B07: our run, OpenAI Structured Outputs, llama.cpp
// ===========================================================================
export const cdProofSchema = z.object({
  title: z.string().default('Does it work?'),
  ourLabel: z.string().default('our toy · 1,000 tries each'),
  freeLabel: z.string().default('free sampling'),
  maskLabel: z.string().default('with the mask'),
  oaiLabel: z.string().default('Structured Outputs · Aug 2024'),
  oaiEval: z.string().default('complex JSON-schema eval'),
  oaiRows: z.array(z.object({ model: z.string(), value: z.string(), best: z.boolean() })).default([
    { model: 'gpt-4-0613', value: 'under 40%', best: false },
    { model: 'gpt-4o-2024-08-06 + Structured Outputs', value: '100%', best: true },
  ]),
  llamaLabel: z.string().default('GBNF grammars: the same mask, for local models'),
  sparkLine: z.string().default('Valid, every time.'),
  durationSeconds: z.number().optional(),
});
export const cdProofMeta = durMeta(9.7);
export const CdProof: React.FC<z.infer<typeof cdProofSchema>> = ({ title, ourLabel, freeLabel, maskLabel, oaiLabel, oaiEval, oaiRows, llamaLabel, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const oIn = ease(ramp(t, 0.02, 0.08));
  const g1 = ease(ramp(t, 0.06, 0.18));
  const g2 = ease(ramp(t, 0.16, 0.3));
  const aIn = ease(ramp(t, 0.36, 0.44));
  const rIn = (i: number) => ease(ramp(t, 0.44 + i * 0.1, 0.5 + i * 0.1));
  const lIn = ease(ramp(t, 0.74, 0.82));
  const free = CD.freeValid / CD.n, masked = CD.maskedValid / CD.n;
  const px = S.x, py = P ? 270 : 200, pw = P ? S.w : 800;
  const ox = P ? S.x : S.x + 880, oy = P ? 710 : 200, ow = P ? S.w : S.r - ox;
  const barMax = P ? 600 : 520;
  const bars = [
    { label: freeLabel, v: free * g1, text: `${pct(free * g1)}  ·  ${fmtInt(CD.freeValid * g1)}`, best: false },
    { label: maskLabel, v: masked * g2, text: `${pct(masked * g2, 0)}  ·  ${fmtInt(CD.maskedValid * g2)}`, best: true },
  ];
  const lh = P ? 110 : 130;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Card style={{ left: px, top: py, width: pw, height: P ? 420 : 460, padding: P ? '26px 30px' : '34px 36px', opacity: oIn, display: 'flex', flexDirection: 'column', gap: P ? 18 : 26 }}>
        <div><Pill text={ourLabel} size={P ? 36 : 38} fill={CLAUDE.INK_SOFT} /></div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
          <Pill text="json.loads(output)" size={P ? 32 : 34} mono />
          <Pill text="parses?" size={P ? 32 : 34} />
        </div>
        {bars.map((b, i) => (
          <div key={i} style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
              <Pill text={b.label} size={P ? 34 : 36} accent={b.best} />
              <Pill text={b.text} size={P ? 34 : 36} mono fill={CLAUDE.INK_SOFT} />
            </div>
            <div style={{ width: barMax * b.v, height: P ? 44 : 40, background: b.best ? ACC_TEXT : CLAUDE.INK, borderRadius: 8 }} />  {/* portrait ≥ 44: a 34 px ink bar read as a sub-floor text run (GATE T §8.1, 67 px < 72) */}
          </div>
        ))}
      </Card>
      <Card style={{ left: ox, top: oy, width: ow, height: P ? 420 : 460, padding: P ? '26px 30px' : '34px 36px', opacity: aIn, display: 'flex', flexDirection: 'column', gap: P ? 18 : 24 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
          <Img src={staticFile('logos/openai/openai-01.svg')} style={{ width: P ? 70 : 76, height: P ? 70 : 76 }} />
          <Pill text={oaiLabel} size={P ? 34 : 36} />
        </div>
        <div><Pill text={oaiEval} size={P ? 34 : 36} fill={CLAUDE.INK_SOFT} /></div>
        {oaiRows.map((r, i) => (
          <div key={i} style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 16, opacity: rIn(i) }}>
            <Pill text={r.model} size={P ? 30 : 32} mono style={{ whiteSpace: 'normal', maxWidth: P ? 640 : 560 }} />
            <span style={{ fontFamily: SERIF, fontSize: P ? 96 : 100, lineHeight: 1, color: r.best ? ACC_TEXT : CLAUDE.INK, whiteSpace: 'nowrap' }}>{r.value}</span>
          </div>
        ))}
      </Card>
      <div style={{ position: 'absolute', left: S.x, top: P ? 1158 : 700, width: S.w, display: 'flex', alignItems: 'center', gap: 28, opacity: lIn, flexWrap: P ? 'wrap' : 'nowrap' }}>
        <div style={{ width: lh * 3, height: lh, borderRadius: 14, overflow: 'hidden', background: '#1E2021', flexShrink: 0 }}>
          <Img src={staticFile('logos/llama-cpp/llama1-logo.png')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
        </div>
        <Pill text={llamaLabel} size={P ? 34 : 40} style={{ whiteSpace: 'normal', maxWidth: P ? 600 : undefined, lineHeight: 1.25 }} />
      </div>
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// CdCatch — B08: valid is not correct; strict formats and reasoning
// ===========================================================================
export const cdCatchSchema = z.object({
  title: z.string().default('Valid is not correct'),
  sampleLabel: z.string().default('our masked model, one of its outputs'),
  validPill: z.string().default('json.loads: valid'),
  wrongPill: z.string().default('a real name? no'),
  paper: z.string().default('Let Me Speak Freely?'),
  who: z.string().default('Tam et al. · arXiv'),
  year: z.string().default('2024'),
  finding: z.string().default('in their tests, stricter formats cut reasoning scores'),
  steps: z.array(z.string()).default(['1 · think freely', '2 · format last']),
  sparkLine: z.string().default('Valid is not correct.'),
  durationSeconds: z.number().optional(),
});
export const cdCatchMeta = durMeta(6.2);
export const CdCatch: React.FC<z.infer<typeof cdCatchSchema>> = ({ title, sampleLabel, validPill, wrongPill, paper, who, year, finding, steps, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const cIn = ease(ramp(t, 0.02, 0.1));
  const vIn = ease(ramp(t, 0.12, 0.2));
  const wIn = ease(ramp(t, 0.22, 0.3));
  const pIn = ease(ramp(t, 0.42, 0.5));
  const fIn = ease(ramp(t, 0.52, 0.6));
  const sIn = (i: number) => ease(ramp(t, 0.66 + i * 0.07, 0.72 + i * 0.07));
  const sample = CD.sureSample as string;
  const i0 = sample.indexOf('Sure');
  const cw = P ? S.w : 1000;
  const paperY = P ? 640 : 470, paperW = P ? S.w : 760, paperH = P ? 250 : 330;
  const rx = P ? S.x : S.x + paperW + 60, rw = P ? S.w : S.r - rx;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 270 : 196, opacity: cIn }}><Pill text={sampleLabel} size={P ? 34 : 36} fill={CLAUDE.INK_SOFT} /></div>
      <CodeCard x={S.x} y={P ? 340 : 266} w={cw} a={cIn} size={P ? 46 : 52}>
        {sample.slice(0, i0)}<span style={{ color: '#E8B5A2' }}>{sample.slice(i0, i0 + 4)}</span>{sample.slice(i0 + 4)}
      </CodeCard>
      <div style={{ position: 'absolute', left: P ? S.x : S.x + cw + 40, top: P ? 490 : 220, display: 'flex', flexDirection: P ? 'row' : 'column', gap: P ? 16 : 18, flexWrap: 'wrap' }}>
        <span style={{ opacity: vIn }}><Pill text={validPill} size={P ? 36 : 40} /></span>
        <span style={{ opacity: wIn }}><Pill text={wrongPill} size={P ? 36 : 40} accent /></span>
      </div>
      <PaperCard x={S.x} y={paperY} w={paperW} h={paperH} a={pIn} title={paper} who={who} year={year} P={P} size={P ? 58 : 62} />
      <div style={{ position: 'absolute', left: rx, top: P ? paperY + paperH + 30 : paperY, width: rw, display: 'flex', flexDirection: 'column', gap: P ? 22 : 30 }}>
        <div style={{ opacity: fIn }}><Pill text={finding} size={P ? 34 : 38} style={{ whiteSpace: 'normal', lineHeight: 1.25 }} /></div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
          <span style={{ opacity: sIn(0) }}><Pill text={steps[0]} size={P ? 40 : 44} /></span>
          <span style={{ fontSize: P ? 50 : 56, display: 'inline-flex', opacity: sIn(1) }}><Arrow /></span>
          <span style={{ opacity: sIn(1) }}><Pill text={steps[1]} size={P ? 40 : 44} /></span>
        </div>
      </div>
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// CdMenu — B09: where it's used; the grammar sets the menu, the model picks
// ===========================================================================
export const cdMenuSchema = z.object({
  title: z.string().default('Where it’s used'),
  uses: z.array(z.object({ glyph: z.string(), label: z.string() })).default([
    { glyph: 'get_weather(city)', label: 'tool and function calls' },
    { glyph: 'POST /orders', label: 'agents that call APIs' },
    { glyph: '{"total": 42}', label: 'data extraction' },
  ]),
  menuTitle: z.string().default('the menu'),
  grammarNote: z.string().default('the grammar writes the menu'),
  modelNote: z.string().default('the model still chooses'),
  sparkLine: z.string().default('The grammar sets the menu.'),
  durationSeconds: z.number().optional(),
});
export const cdMenuMeta = durMeta(5.1);
export const CdMenu: React.FC<z.infer<typeof cdMenuSchema>> = ({ title, uses, menuTitle, grammarNote, modelNote, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const uIn = (i: number) => ease(ramp(t, 0.03 + i * 0.08, 0.1 + i * 0.08));
  const mIn = ease(ramp(t, 0.42, 0.5));
  const gIn = ease(ramp(t, 0.5, 0.58));
  const pick = ease(ramp(t, 0.62, 0.7));
  const cw = P ? S.w : (S.w - 2 * 30) / 3;
  const ch = P ? 130 : 230;
  const uy = P ? 270 : 200;
  const my = P ? uy + 3 * (ch + 20) + 30 : 480;
  const mw = P ? S.w : 760, mh = P ? 380 : 420;
  const items = STEP.after;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      {uses.map((u, i) => (
        <Card key={i} style={{ left: P ? S.x : S.x + i * (cw + 30), top: P ? uy + i * (ch + 20) : uy, width: cw, height: ch, opacity: uIn(i),
          transform: `translateY(${(1 - uIn(i)) * 14}px)`, display: 'flex', flexDirection: P ? 'row' : 'column', alignItems: P ? 'center' : 'flex-start', justifyContent: 'space-between', padding: P ? '0 26px' : '28px 28px', gap: 14 }}>
          <Pill text={u.glyph} size={P ? 32 : 34} mono />
          <Pill text={u.label} size={P ? 32 : 36} accent={false} fill={CLAUDE.INK_SOFT} />
        </Card>
      ))}
      <Card style={{ left: S.x, top: my, width: mw, height: mh, opacity: mIn, padding: P ? '24px 34px' : '30px 40px', display: 'flex', flexDirection: 'column', gap: P ? 20 : 24 }}>
        <div style={{ fontFamily: SERIF, fontSize: P ? 88 : 80, lineHeight: 1, color: CLAUDE.INK }}>{menuTitle}</div>
        {items.map((it, i) => {
          const isPick = it.token === STEP.picked;
          return (
            <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 20 }}>
              <Tok tok={it.token} size={P ? 48 : 52} accent={isPick && pick > 0.5} />
              <Pill text={it.p.toFixed(3)} size={P ? 36 : 40} mono fill={CLAUDE.INK_SOFT} />
              {isPick && <Pill text="picked" size={P ? 36 : 40} accent a={pick} />}
            </div>
          );
        })}
      </Card>
      <div style={{ position: 'absolute', left: P ? S.x : S.x + mw + 60, top: P ? my + mh + 26 : my + 40, display: 'flex', flexDirection: 'column', gap: P ? 16 : 30 }}>
        <span style={{ opacity: gIn }}><Pill text={grammarNote} size={P ? 36 : 42} /></span>
        <span style={{ opacity: pick }}><Pill text={modelNote} size={P ? 36 : 42} accent /></span>
      </div>
      <Spark st={st} text={sparkLine} at={0.8} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};
