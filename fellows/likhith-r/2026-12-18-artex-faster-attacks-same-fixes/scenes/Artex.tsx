/**
 * Artex.tsx — reel-local, DUAL-ASPECT Remotion components for claude-hai-artex
 * ("ARTEX: Faster Attacks, Same Fixes", @HumanitariansAI). Calm, protective, about half defence.
 *
 * Same contract as Skydive.tsx: one component per pattern, registered twice (<Name> 1920×1080,
 * <Name>916 1080×1920), laid out natively for each aspect, every motion a pure function of progress,
 * conformed via `durationSeconds`. Numbers from OUR toy runs come only from ./artexData.ts, GENERATED from
 * the reel's evidence/artex.json (numpy, seed 2026; no network, no tools, no attack code). Every toy is
 * labelled on screen as a toy. Cited figures (FBI, CISA, Microsoft, CrowdStrike) are checked in FACTCHECK.md.
 * Nothing here shows an attack technique: steps are named at the level of "find exposed systems".
 *
 * GATE T lessons (memory: brutalist-gate-t-pills): text in FILLED pills/boxes; drawn fills cool/neutral
 * (#888273, #B9B3A3, #C9C4B5, #5E6B57); accent fills ACC_TEXT, never SPARK; line art #8A4A2E.
 *
 *   ArtexHook     — B02: FBI PSA card; a chain of steps runs by itself; defences switch on
 *   ArtexWhat     — B03: goal → loop (run a tool · read results · decide again); outside AI model plug
 *   ArtexMisuse   — B04: Jul 2026 published · 8 Oct withdrawn · copies spread; Microsoft + CrowdStrike cards
 *   ArtexPace     — B05: same four stages, human 4 days vs agents 2.5 h (toy); ten targets at once
 *   ArtexGaps     — B06: a wall with five familiar gaps
 *   ArtexOdds     — B07: every step must succeed: odds stack down 35 % → 0.09 % (toy)
 *   ArtexSpray    — B08: guesses per account per day: 12,771 · 480 · 240; watch logs; test yourself
 *   ArtexEveryone — B09: password manager · passkeys · updates · urgent? slow down; AI needs a human to pay
 */
import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { z } from 'zod';
import { CLAUDE } from './tokens/claude';
import { SERIF, ACC_TEXT, ramp, ease, durMeta, useStage, Bug, Title } from './JevExplainer';
import { lerp, rise, Pill, Arrow, Box, PyChip, Padlock, Key } from './Rsa';
import { ARTEX } from './artexData';

const TILE = '#888273';
const WIRE = '#B9B3A3';
const PAPER = '#C9C4B5';
const GREEN = '#5E6B57';
const LINE = '#8A4A2E';
const fmt = (n: number) => Math.round(n).toLocaleString('en-US');
const pct = (p: number) => (p >= 0.095 ? `${Math.round(p * 100)} %` : p >= 0.0095 ? `${(p * 100).toFixed(1)} %` : `${(p * 100).toFixed(2)} %`);

const Src: React.FC<{ text: string; a: number; P: boolean; style?: React.CSSProperties }> = ({ text, a, P, style }) => (
  <div style={{ position: 'absolute', ...rise(a), ...style }}><Pill text={text} size={P ? 32 : 30} fill={CLAUDE.INK_SOFT} /></div>
);
const Abs: React.FC<{ x: number; y: number; a?: number; w?: number; style?: React.CSSProperties; children?: React.ReactNode }> = ({ x, y, a = 1, w, style, children }) => (
  <div style={{ position: 'absolute', left: x, top: y, width: w, ...rise(a), ...style }}>{children}</div>
);
const Serif: React.FC<{ size: number; color?: string; children?: React.ReactNode; style?: React.CSSProperties }> = ({ size, color = CLAUDE.INK, children, style }) => (
  <div style={{ fontFamily: SERIF, fontSize: size, lineHeight: 1.12, color, ...style }}>{children}</div>
);
// an on/off switch; on = green track, knob slides right
const Switch: React.FC<{ on: number; size: number }> = ({ on, size }) => (
  <div style={{ position: 'relative', width: size * 1.9, height: size, borderRadius: size, background: on > 0.5 ? GREEN : TILE, flexShrink: 0 }}>
    <div style={{ position: 'absolute', top: size * 0.12, left: lerp(size * 0.12, size * 1.02, ease(on)), width: size * 0.76, height: size * 0.76, borderRadius: size, background: CLAUDE.CARD }} />
  </div>
);
const Dot: React.FC<{ x: number; y: number; r: number }> = ({ x, y, r }) => (
  <div style={{ position: 'absolute', left: x - r, top: y - r, width: r * 2, height: r * 2, borderRadius: r, background: ACC_TEXT, border: `5px solid ${CLAUDE.CARD}`, boxSizing: 'border-box' }} />
);

// ===========================================================================
// ArtexHook — B02
// ===========================================================================
export const artexHookSchema = z.object({
  title: z.string().default('The FBI’s warning'),
  psa: z.string().default('FBI · PSA I-120526-PSA · 5 Dec 2026'),
  psa916: z.string().default('FBI · I-120526-PSA\n5 Dec 2026'),
  headline: z.string().default('“Cyber actors use super intelligence\nto automate attacks”'),
  headline916: z.string().default('“Cyber actors use\nsuper intelligence to\nautomate attacks”'),
  steps: z.array(z.string()).default(['find a way in', 'get in', 'look around', 'keep going']),
  runs: z.string().default('runs by itself'),
  fixes: z.array(z.string()).default(['hide consoles', 'patch', 'strong sign-in', 'short-lived keys']),
  today: z.string().default('Defences you can switch on today.'),
  today916: z.string().default('Defences you can\nswitch on today.'),
  durationSeconds: z.number().optional(),
});
export const artexHookMeta = durMeta(5.6);
export const ArtexHook: React.FC<z.infer<typeof artexHookSchema>> = ({ title, psa, psa916, headline, headline916, steps, runs, fixes, today, today916 }) => {
  const st = useStage(); const { t, P, S } = st;
  const cA = ease(ramp(t, 0.03, 0.13));
  const chA = ease(ramp(t, 0.2, 0.3));
  const hop = ramp(t, 0.28, 0.56) * steps.length;
  const swA = ease(ramp(t, 0.5, 0.58));
  const on = (i: number) => ramp(t, 0.56 + i * 0.05, 0.6 + i * 0.05);
  const tA = ease(ramp(t, 0.8, 0.88));
  const fs = P ? 46 : 46;
  // chain geometry
  const chainY = P ? 720 : 500;
  const cols = P ? 2 : 4;
  const cw = P ? (S.w - 40) / 2 : (S.w - 3 * 60) / 4;
  const cx = (i: number) => S.x + (i % cols) * (cw + (P ? 40 : 60));
  const cy = (i: number) => chainY + Math.floor(i / cols) * (P ? 130 : 0);
  const cur = Math.min(steps.length - 1, Math.floor(hop));
  const swY = P ? 1060 : 690;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Box style={{ left: S.x, top: P ? 270 : 190, width: S.w, padding: P ? '30px 36px' : '28px 40px', display: 'flex', flexDirection: 'column', gap: P ? 20 : 16, ...rise(cA) }}>
        <div><Pill text={P ? psa916 : psa} size={P ? 40 : 38} accent /></div>
        <Serif size={P ? 62 : 58} color={CLAUDE.CARD} style={{ whiteSpace: 'pre' }}>{P ? headline916 : headline}</Serif>
      </Box>
      {steps.map((s, i) => (
        <div key={i} style={{ position: 'absolute', left: cx(i), top: cy(i), width: cw, ...rise(chA) }}>
          <div style={{ boxSizing: 'border-box', width: cw, padding: '18px 10px', borderRadius: 18, background: i === cur && hop > 0 && hop < steps.length ? ACC_TEXT : TILE, textAlign: 'center' }}>
            <span style={{ fontFamily: SERIF, fontSize: fs, color: CLAUDE.CARD }}>{s}</span>
          </div>
        </div>
      ))}
      <Abs x={S.x} y={P ? chainY + 270 : chainY + 104} a={chA}><Pill text={runs} size={P ? 36 : 34} fill={CLAUDE.INK_SOFT} /></Abs>
      <div style={{ position: 'absolute', left: S.x, top: swY, width: S.w, display: 'flex', flexDirection: P ? 'column' : 'row', flexWrap: 'wrap', gap: P ? 26 : 40, ...rise(swA) }}>
        {fixes.map((f, i) => (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
            <Switch on={on(i)} size={P ? 64 : 56} />
            <Pill text={f} size={P ? 44 : 40} fill={on(i) > 0.5 ? GREEN : CLAUDE.INK} />
          </div>
        ))}
      </div>
      <Abs x={S.x} y={P ? 1470 : 850} a={tA} w={S.w}><Serif size={P ? 96 : 84} style={{ whiteSpace: 'pre' }}>{P ? today916 : today}</Serif></Abs>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// ArtexWhat — B03
// ===========================================================================
export const artexWhatSchema = z.object({
  title: z.string().default('What ARTEX is'),
  goal: z.string().default('a goal, in plain words'),
  loop: z.array(z.string()).default(['run a standard tool', 'read the results', 'decide again']),
  agents: z.string().default('its AI agents'),
  model: z.string().default('an outside\nAI model'),
  own: z.string().default('no model of its own · FBI'),
  chips: z.array(z.string()).default(['open source', 'built for authorised testing']),
  durationSeconds: z.number().optional(),
});
export const artexWhatMeta = durMeta(5.6);
export const ArtexWhat: React.FC<z.infer<typeof artexWhatSchema>> = ({ title, goal, loop, agents, model, own, chips }) => {
  const st = useStage(); const { t, P, S } = st;
  const gA = ease(ramp(t, 0.03, 0.12));
  const sA = (i: number) => ease(ramp(t, 0.2 + i * 0.07, 0.27 + i * 0.07));
  const lap = ramp(t, 0.42, 0.95) * 2;
  const mA = ease(ramp(t, 0.58, 0.66));
  const kA = ease(ramp(t, 0.74, 0.82));
  // loop: circle with three stations
  const C = P ? { x: S.x + S.w / 2, y: 820, r: 300 } : { x: 560, y: 610, r: 270 };
  const ang = (i: number) => -Math.PI / 2 + (i * 2 * Math.PI) / 3;
  const dotA = ang(0) + lap * 2 * Math.PI;
  const curStation = Math.floor(((lap % 1) * 3)) % 3;
  const fs = P ? 44 : 42;
  const W = P ? 1080 : 1920, H = P ? 1920 : 1080;
  const mdl = P ? { x: S.x + 120, y: 1230, w: S.w - 240, h: 210 } : { x: 1180, y: 300, w: 560, h: 230 };
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Abs x={P ? S.x : S.x} y={P ? 250 : 190} a={gA}><Pill text={goal} size={P ? 50 : 46} accent /></Abs>
      <svg width={W} height={H} style={{ position: 'absolute', left: 0, top: 0 }}>
        <circle cx={C.x} cy={C.y} r={C.r} fill="none" stroke={WIRE} strokeWidth={10} opacity={sA(0)} />
        {!P && <path d={`M ${C.x + C.r + 30} ${C.y} L ${mdl.x - 30} ${mdl.y + mdl.h / 2}`} stroke={LINE} strokeWidth={8} strokeLinecap="round" opacity={mA} />}
        {P && <path d={`M ${C.x} ${C.y + C.r + 40} L ${C.x} ${mdl.y - 30}`} stroke={LINE} strokeWidth={8} strokeLinecap="round" opacity={mA} />}
      </svg>
      <div style={{ position: 'absolute', left: C.x - 150, top: C.y - 32, width: 300, textAlign: 'center', ...rise(sA(0)) }}><Pill text={agents} size={P ? 40 : 38} fill={CLAUDE.INK_SOFT} /></div>
      {loop.map((s, i) => {
        const x = C.x + C.r * Math.cos(ang(i)), y = C.y + C.r * Math.sin(ang(i));
        const lit = lap > 0 && lap < 2 && i === curStation;
        const left = i === 0 ? x - 210 : i === 1 ? Math.min(x - 30, S.r - (P ? 370 : 340)) : x - 270;
        return <div key={i} style={{ position: 'absolute', left: Math.max(S.x, left), top: y - 34, ...rise(sA(i)) }}><Pill text={s} size={fs} accent={lit} /></div>;
      })}
      {lap > 0 && lap < 2 && <Dot x={C.x + C.r * Math.cos(dotA)} y={C.y + C.r * Math.sin(dotA)} r={P ? 24 : 22} />}
      <Box style={{ left: mdl.x, top: mdl.y, width: mdl.w, height: mdl.h, display: 'flex', alignItems: 'center', justifyContent: 'center', ...rise(mA) }}>
        <Serif size={P ? 72 : 70} color={CLAUDE.CARD} style={{ whiteSpace: 'pre', textAlign: 'center' }}>{model}</Serif>
      </Box>
      <Src text={own} a={mA} P={P} style={P ? { left: mdl.x, top: mdl.y + mdl.h + 20 } : { left: mdl.x, top: mdl.y + mdl.h + 20 }} />
      <div style={{ position: 'absolute', left: P ? S.x : mdl.x, top: P ? 1560 : 720, display: 'flex', flexDirection: P ? 'row' : 'column', flexWrap: 'wrap', gap: 18, width: P ? S.w : S.r - mdl.x, ...rise(kA) }}>
        {chips.map((c, i) => <div key={i}><Pill text={c} size={P ? 44 : 44} /></div>)}
      </div>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// ArtexMisuse — B04
// ===========================================================================
export const artexMisuseSchema = z.object({
  title: z.string().default('From test tool to real attacks'),
  title916: z.string().default('From test tool\nto real attacks'),
  pub: z.string().default('Jul 2026 · published on GitHub'),
  pub916: z.string().default('Jul 2026\npublished'),
  pulled: z.string().default('8 Oct 2026 · withdrawn'),
  pulled916: z.string().default('8 Oct 2026\nwithdrawn'),
  forks: z.string().default('copies keep spreading'),
  srcT: z.string().default('FBI FLASH, 13 Nov 2026'),
  msScale: z.string().default('tried to sign in to\n2,250+ tenants'),
  msSrc: z.string().default('Microsoft · 21 Oct 2026'),
  csScale: z.string().default('targeted ~290 organisations\nin nearly 60 countries'),
  csSrc: z.string().default('CrowdStrike · 10 Dec 2026'),
  note: z.string().default('Targeted, not breached.'),
  durationSeconds: z.number().optional(),
});
export const artexMisuseMeta = durMeta(5.6);
export const ArtexMisuse: React.FC<z.infer<typeof artexMisuseSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const lA = ease(ramp(t, 0.03, 0.12));
  const oA = ease(ramp(t, 0.12, 0.2));
  const fk = ramp(t, 0.18, 0.36);
  const mA = ease(ramp(t, 0.36, 0.46));
  const kA = ease(ramp(t, 0.48, 0.58));
  const nA = ease(ramp(t, 0.74, 0.84));
  const ly = P ? 470 : 300;
  const x0 = S.x + 20, x1 = S.x + S.w * (P ? 0.45 : 0.42), x2 = S.r - 20;
  const W = P ? 1080 : 1920, H = P ? 1920 : 1080;
  const cardTop = P ? 680 : 460;
  const cw = P ? S.w : (S.w - 40) / 2;
  const ch = P ? 260 : 300;
  const Card: React.FC<{ i: number; a: number; logo?: string; scale: string; src: string }> = ({ i, a, logo, scale, src }) => (
    <Box dark={false} style={{ left: P ? S.x : S.x + i * (cw + 40), top: P ? cardTop + i * (ch + 30) : cardTop, width: cw, height: ch, padding: P ? '26px 32px' : '28px 34px', display: 'flex', flexDirection: 'column', gap: P ? 16 : 18, ...rise(a) }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
        {logo ? <Img src={staticFile(logo)} style={{ width: P ? 56 : 56, height: P ? 56 : 56 }} /> : null}
        <Pill text={src} size={P ? 34 : 32} fill={CLAUDE.INK_SOFT} />
      </div>
      <Serif size={P ? 56 : 54} style={{ whiteSpace: 'pre' }}>{scale}</Serif>
    </Box>
  );
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={P ? p.title916 : p.title} />
      <svg width={W} height={H} style={{ position: 'absolute', left: 0, top: 0 }}>
        <line x1={x0} y1={ly} x2={x1} y2={ly} stroke={TILE} strokeWidth={10} strokeLinecap="round" opacity={lA} />
        <line x1={x1} y1={ly} x2={lerp(x1, x2, fk)} y2={ly} stroke={TILE} strokeWidth={10} strokeLinecap="round" opacity={fk > 0 ? 1 : 0} />
        {[0.25, 0.5, 0.75].map((f, i) => {
          const bx = lerp(x1, x2, f), on = ramp(fk, f - 0.2, f + 0.1);
          return <path key={i} d={`M ${bx} ${ly} L ${bx + 50 * on} ${ly - 50 * on}`} stroke={LINE} strokeWidth={8} strokeLinecap="round" fill="none" opacity={on > 0 ? 1 : 0} />;
        })}
        {[0.4, 0.65, 0.9].map((f, i) => {
          const bx = lerp(x1, x2, f), on = ramp(fk, f - 0.2, f + 0.1);
          return <path key={i} d={`M ${bx} ${ly} L ${bx + 50 * on} ${ly + 50 * on}`} stroke={LINE} strokeWidth={8} strokeLinecap="round" fill="none" opacity={on > 0 ? 1 : 0} />;
        })}
        <circle cx={x0} cy={ly} r={20} fill={GREEN} opacity={lA} />
        <circle cx={x1} cy={ly} r={20} fill={ACC_TEXT} opacity={oA} />
      </svg>
      <Abs x={S.x} y={ly - (P ? 150 : 100)} a={lA} style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
        <Img src={staticFile('logos/github/github-01.svg')} style={{ width: P ? 60 : 56, height: P ? 60 : 56 }} />
        <Pill text={P ? p.pub916 : p.pub} size={P ? 38 : 38} fill={GREEN} />
      </Abs>
      <Abs x={x1 - 30} y={ly + 40} a={oA}><Pill text={P ? p.pulled916 : p.pulled} size={P ? 38 : 38} accent /></Abs>
      <Abs x={P ? S.r - 420 : x1 + 470} y={ly - (P ? 140 : 118)} a={fk > 0.5 ? 1 : 0}><Pill text={p.forks} size={P ? 36 : 36} fill={LINE} /></Abs>
      <Src text={p.srcT} a={oA} P={P} style={{ left: P ? S.x : S.r - 380, top: ly + (P ? 140 : 52) }} />
      <Card i={0} a={mA} logo="logos/microsoft/microsoft-01.svg" scale={p.msScale} src={p.msSrc} />
      <Card i={1} a={kA} scale={p.csScale} src={p.csSrc} />
      <Abs x={S.x} y={P ? cardTop + 2 * (ch + 30) + 20 : cardTop + ch + 34} a={nA}><Pill text={p.note} size={P ? 56 : 50} serif accent /></Abs>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// ArtexPace — B05
// ===========================================================================
export const artexPaceSchema = z.object({
  title: z.string().default('Same steps, machine speed'),
  title916: z.string().default('Same steps,\nmachine speed'),
  stages: z.array(z.string()).default(['find exposed systems', 'try passwords', 'look around', 'keep going']),
  human: z.string().default('a human team'),
  agent: z.string().default('AI agents'),
  many: z.string().default('ten targets'),
  toy: z.string().default('toy · assumed stage times'),
  msSrc: z.string().default('Microsoft: “ARTEX does not introduce new attack techniques”'),
  msSrc916: z.string().default('Microsoft: no new\nattack techniques'),
  fbiSrc: z.string().default('FBI: some intrusions reached privileged access in under 3 hours'),
  fbiSrc916: z.string().default('FBI: some reached\nprivileged access in\nunder 3 hours'),
  durationSeconds: z.number().optional(),
});
export const artexPaceMeta = durMeta(5.6);
export const ArtexPace: React.FC<z.infer<typeof artexPaceSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const D = ARTEX.pace;
  const COL = [GREEN, TILE, LINE, PAPER];
  const lgA = ease(ramp(t, 0.02, 0.1));
  const hf = ramp(t, 0.1, 0.36);
  const aA = ease(ramp(t, 0.38, 0.46));
  const nA = ease(ramp(t, 0.56, 0.64));
  const sA = ease(ramp(t, 0.74, 0.82));
  const bx = S.x, bw = S.w;
  const hy = P ? 560 : 330, bh = P ? 100 : 84;
  const ay = P ? 790 : 500;
  const tot = D.human_total_h;
  let acc = 0;
  const segs = D.human_h.map((hh, i) => { const s = { x0: acc / tot, x1: (acc + hh) / tot, i }; acc += hh; return s; });
  const reveal = hf;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={P ? p.title916 : p.title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 290 : 180, width: S.w, display: 'flex', flexWrap: 'wrap', gap: 14, ...rise(lgA) }}>
        {p.stages.map((s, i) => <Pill key={i} text={`${i + 1}  ${s}`} size={P ? 38 : 36} fill={i === 3 ? TILE : COL[i] === PAPER ? TILE : COL[i]} />)}
      </div>
      {/* human bar */}
      <Abs x={bx} y={hy - (P ? 72 : 62)} a={lgA}><Pill text={`${p.human} · ${D.human_total_days.toFixed(0)} days`} size={P ? 44 : 40} /></Abs>
      {segs.map((s) => {
        const vis = Math.max(0, Math.min(1, (reveal - s.x0) / (s.x1 - s.x0)));
        return <div key={s.i} style={{ position: 'absolute', left: bx + bw * s.x0 + 3, top: hy, width: Math.max(0, (bw * (s.x1 - s.x0) - 6) * vis), height: bh, borderRadius: 10, background: COL[s.i] }} />;
      })}
      {/* agent bar, same scale */}
      <Abs x={bx} y={ay - (P ? 72 : 62)} a={aA}><Pill text={`${p.agent} · ${D.agent_total_h.toFixed(1)} hours`} size={P ? 44 : 40} accent /></Abs>
      <div style={{ position: 'absolute', left: bx, top: ay, width: bw, height: bh, borderRadius: 10, background: CLAUDE.FOOTER, opacity: aA }} />
      <div style={{ position: 'absolute', left: bx + 3, top: ay, width: Math.max(14, bw * (D.agent_total_h / tot)), height: bh, borderRadius: 8, background: ACC_TEXT, opacity: aA }} />
      {/* ten targets */}
      <div style={{ position: 'absolute', left: S.x, top: P ? 1000 : 650, width: S.w, display: 'flex', flexDirection: P ? 'column' : 'row', gap: P ? 18 : 36, alignItems: 'flex-start', ...rise(nA) }}>
        <Pill text={`${p.many}, one at a time: ${fmt(D.human_many_days)} days`} size={P ? 42 : 40} />
        <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
          <Pill text={`all at once: ${D.agent_many_h.toFixed(1)} hours`} size={P ? 42 : 40} accent />
          <div style={{ display: 'flex', gap: 6 }}>{Array.from({ length: D.targets }).map((_, i) => <div key={i} style={{ width: P ? 18 : 16, height: P ? 54 : 50, borderRadius: 4, background: ACC_TEXT }} />)}</div>
        </div>
      </div>
      <Abs x={P ? S.x : S.x + 460} y={P ? 1190 : hy - 60} a={lgA}><PyChip size={P ? 34 : 32} text={p.toy} /></Abs>
      <div style={{ position: 'absolute', left: S.x, top: P ? 1300 : 800, display: 'flex', flexDirection: 'column', gap: 16, ...rise(sA) }}>
        <div><Pill text={P ? p.msSrc916 : p.msSrc} size={P ? 40 : 36} fill={CLAUDE.INK_SOFT} /></div>
        <div><Pill text={P ? p.fbiSrc916 : p.fbiSrc} size={P ? 40 : 36} fill={CLAUDE.INK_SOFT} /></div>
      </div>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// ArtexGaps — B06
// ===========================================================================
export const artexGapsSchema = z.object({
  title: z.string().default('What it relies on'),
  gaps: z.array(z.string()).default(['exposed admin\nconsole', 'known unpatched\nflaw', 'reused password,\nno MFA', 'secret left in\ncode or logs', 'over-privileged\nkey']),
  end: z.string().default('Nothing new. Just faster.'),
  durationSeconds: z.number().optional(),
});
export const artexGapsMeta = durMeta(5.6);
export const ArtexGaps: React.FC<z.infer<typeof artexGapsSchema>> = ({ title, gaps, end }) => {
  const st = useStage(); const { t, P, S } = st;
  const wA = ease(ramp(t, 0.02, 0.1));
  const gA = (i: number) => ease(ramp(t, 0.12 + i * 0.12, 0.2 + i * 0.12));
  const eA = ease(ramp(t, 0.8, 0.88));
  const rows = P ? 5 : 3, cols = P ? 2 : 4, gap = P ? 20 : 22;
  const top = P ? 260 : 180, bot = P ? 1390 : 880;
  const bwid = (S.w - (cols - 1) * gap) / cols;
  const bh = (bot - top - (rows - 1) * gap) / rows;
  // which bricks are gaps (row, col)
  const holes: [number, number][] = P ? [[0, 0], [1, 1], [2, 0], [3, 1], [4, 0]] : [[0, 1], [0, 3], [1, 0], [1, 2], [2, 1]];
  const isHole = (r: number, c: number) => holes.findIndex(([hr, hc]) => hr === r && hc === c);
  const bricks = [];
  for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
    const k = isHole(r, c);
    const off = !P && r % 2 === 1 ? 0 : 0;
    const x = S.x + c * (bwid + gap) + off, y = top + r * (bh + gap);
    if (k < 0) bricks.push(<div key={`${r}${c}`} style={{ position: 'absolute', left: x, top: y, width: bwid, height: bh, borderRadius: 10, background: PAPER, opacity: wA }} />);
    else bricks.push(
      <Box key={`${r}${c}`} style={{ left: x, top: y, width: bwid, height: bh, display: 'flex', alignItems: 'center', justifyContent: 'center', padding: '10px 20px', ...rise(gA(k)) }}>
        <Serif size={P ? 50 : 48} color={CLAUDE.CARD} style={{ textAlign: 'center', whiteSpace: 'pre' }}>{gaps[k]}</Serif>
      </Box>,
    );
  }
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      {bricks}
      <Abs x={S.x} y={P ? 1450 : 916} a={eA}><Pill text={end} size={P ? 60 : 52} serif accent /></Abs>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// ArtexOdds — B07
// ===========================================================================
export const artexOddsSchema = z.object({
  title: z.string().default('Every step must succeed'),
  title916: z.string().default('Every step\nmust succeed'),
  base: z.string().default('no defences'),
  toy: z.string().default('toy · assumed odds'),
  oneIn: z.string().default('about 1 in'),
  durationSeconds: z.number().optional(),
});
export const artexOddsMeta = durMeta(5.6);
export const ArtexOdds: React.FC<z.infer<typeof artexOddsSchema>> = ({ title, title916, base, toy, oneIn }) => {
  const st = useStage(); const { t, P, S } = st;
  const C = ARTEX.chain;
  const eA = ease(ramp(t, 0.02, 0.12));
  const rowA = (i: number) => ease(ramp(t, 0.14 + i * 0.09, 0.2 + i * 0.09));
  const fA = ease(ramp(t, 0.7, 0.78));
  const p0 = C.stack[0][1];
  const rowsTop = P ? 560 : 300;
  const rh = P ? 140 : 100;
  const labW = P ? 0 : 640;
  const barX = P ? S.x : S.x + labW;
  const barW = P ? S.w - 220 : S.w - labW - 230;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={P ? title916 : title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 300 : 180, width: S.w, display: 'flex', flexWrap: 'wrap', gap: 12, alignItems: 'center', ...rise(eA) }}>
        {C.steps.map(([s, v], i) => (
          <React.Fragment key={i}>
            <Pill text={`${s} ${Math.round(v * 100)} %`} size={P ? 38 : 36} />
            <Pill text={i < C.steps.length - 1 ? '×' : '='} size={P ? 38 : 36} fill={CLAUDE.INK_SOFT} />
          </React.Fragment>
        ))}
        <Pill text={pct(p0)} size={P ? 42 : 40} accent />
      </div>
      {C.stack.map(([name, v], i) => {
        const y = rowsTop + i * rh;
        const a = rowA(i);
        const label = i === 0 ? base : `+ ${name}`;
        return (
          <React.Fragment key={i}>
            <Abs x={S.x} y={P ? y : y + 6} a={a}><Pill text={label} size={P ? 38 : 36} fill={i === 0 ? CLAUDE.INK : GREEN} /></Abs>
            <div style={{ position: 'absolute', left: barX, top: P ? y + 58 : y, width: Math.max(10, barW * (v / p0) * a), height: P ? 60 : 60, borderRadius: 8, background: i === 0 ? TILE : ACC_TEXT, opacity: a > 0 ? 1 : 0 }} />
            <Abs x={barX + Math.max(10, barW * (v / p0)) + 20} y={P ? y + 58 : y + 4} a={a}><Pill text={pct(v)} size={P ? 40 : 38} fill={i === C.stack.length - 1 ? ACC_TEXT : CLAUDE.INK} /></Abs>
          </React.Fragment>
        );
      })}
      <div style={{ position: 'absolute', left: S.x, top: P ? rowsTop + C.stack.length * rh + 20 : 930, display: 'flex', gap: 18, alignItems: 'center', flexWrap: 'wrap', width: S.w, ...rise(fA) }}>
        <PyChip size={P ? 34 : 32} text={toy} />
        <Pill text={`${oneIn} ${C.one_in_before} → ${oneIn} ${fmt(C.one_in_after)}`} size={P ? 40 : 38} accent />
      </div>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// ArtexSpray — B08
// ===========================================================================
export const artexSpraySchema = z.object({
  title: z.string().default('Slow the guessing'),
  ms: z.string().default('Microsoft: peak 2,900 sign-in attempts a minute, 327 accounts'),
  ms916: z.string().default('Microsoft: peak 2,900\nattempts a minute,\n327 accounts'),
  per: z.string().default('guesses per account per day'),
  labels: z.array(z.string()).default(['no limit', 'rate limit', 'lockout']),
  toy: z.string().default('toy rules'),
  logs: z.string().default('sign-in log'),
  lines: z.array(z.string()).default(['09:12  sign-in ok', '09:14  new credential added', '09:15  role changed to admin']),
  test: z.string().default('Test yourself continuously.'),
  testSrc: z.string().default('FBI PSA'),
  durationSeconds: z.number().optional(),
});
export const artexSprayMeta = durMeta(5.6);
export const ArtexSpray: React.FC<z.infer<typeof artexSpraySchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const D = ARTEX.spray;
  const mA = ease(ramp(t, 0.02, 0.1));
  const bA = (i: number) => ease(ramp(t, 0.1 + i * 0.09, 0.18 + i * 0.09));
  const lA = ease(ramp(t, 0.5, 0.58));
  const hi = ramp(t, 0.6, 0.66);
  const tA = ease(ramp(t, 0.76, 0.84));
  const vals = [D.open_per_acct_day, D.rate_per_acct_day, D.lock_per_acct_day];
  const rules = ['', D.rate_limit_rule, D.lockout_rule];
  const col = P ? { x: S.x, w: S.w } : { x: S.x, w: 960 };
  const top = P ? 470 : 300;
  const rh = P ? 170 : 150;
  const barW = col.w - (P ? 40 : 60);
  const log = P ? { x: S.x, y: 1110, w: S.w } : { x: 1110, y: 300, w: S.r - 1110 };
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      <Src text={P ? p.ms916 : p.ms} a={mA} P={P} style={{ left: S.x, top: P ? 300 : 180 }} />
      <Abs x={col.x} y={top - (P ? 10 : 20)} a={bA(0)}><Pill text={p.per} size={P ? 36 : 34} fill={CLAUDE.INK_SOFT} /></Abs>
      {vals.map((v, i) => {
        const y = top + 50 + i * rh, a = bA(i);
        const w = Math.max(12, barW * (v / vals[0]) * a);
        return (
          <React.Fragment key={i}>
            <Abs x={col.x} y={y} a={a} style={{ display: 'flex', gap: 12 }}>
              <Pill text={`${p.labels[i]}  ${fmt(v)}`} size={P ? 42 : 40} accent={i === 0} />
              {rules[i] ? <Pill text={rules[i]} size={P ? 34 : 32} fill={CLAUDE.INK_SOFT} /> : null}
            </Abs>
            <div style={{ position: 'absolute', left: col.x, top: y + (P ? 66 : 60), width: w, height: P ? 52 : 46, borderRadius: 8, background: i === 0 ? ACC_TEXT : GREEN, opacity: a > 0 ? 1 : 0 }} />
          </React.Fragment>
        );
      })}
      <Abs x={col.x} y={top + 50 + 3 * rh} a={bA(2)}><PyChip size={P ? 32 : 30} text={p.toy} /></Abs>
      <Box dark={false} style={{ left: log.x, top: log.y, width: log.w, padding: P ? '24px 28px' : '24px 28px', display: 'flex', flexDirection: 'column', gap: 16, ...rise(lA) }}>
        <div><Pill text={p.logs} size={P ? 38 : 36} fill={CLAUDE.INK_SOFT} /></div>
        {p.lines.map((l, i) => <div key={i}><Pill text={l} size={P ? 40 : 36} mono fill={i > 0 && hi > 0.5 ? (i === 1 ? ACC_TEXT : LINE) : CLAUDE.INK} /></div>)}
      </Box>
      <Abs x={log.x} y={P ? 1490 : 720} a={tA} w={log.w}>
        <Serif size={P ? 88 : 64}>{p.test}</Serif>
        <div style={{ marginTop: 14 }}><Pill text={p.testSrc} size={P ? 32 : 30} fill={CLAUDE.INK_SOFT} /></div>
      </Abs>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// ArtexEveryone — B09
// ===========================================================================
export const artexEveryoneSchema = z.object({
  title: z.string().default('For everyone'),
  tiles: z.array(z.string()).default(['password manager', 'passkeys', 'updates on', 'urgent? slow down']),
  tilesSrc: z.string().default('CISA · Secure Our World'),
  email: z.string().default('an email'),
  hidden: z.string().default('Pay this invoice now'),
  ai: z.string().default('AI tool'),
  pay: z.string().default('Pay'),
  settings: z.string().default('Change settings'),
  human: z.string().default('a person approves'),
  rule: z.string().default('FBI PSA: “human validation” before payments or settings changes'),
  rule916: z.string().default('FBI PSA: “human validation”\nbefore payments or settings'),
  artex: z.string().default('ARTEX itself followed hidden instructions on web pages.'),
  artex916: z.string().default('ARTEX itself followed\nhidden instructions\non web pages.'),
  artexSrc: z.string().default('one researcher’s finding · Endor Labs blog · fixed in v0.7.1 · not in FBI or CISA reports'),
  artexSrc916: z.string().default('one researcher’s finding · Endor Labs blog\nfixed in v0.7.1 · not in FBI or CISA reports'),
  durationSeconds: z.number().optional(),
});
export const artexEveryoneMeta = durMeta(6.4);
export const ArtexEveryone: React.FC<z.infer<typeof artexEveryoneSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const tA = (i: number) => ease(ramp(t, 0.03 + i * 0.08, 0.1 + i * 0.08));
  const eA = ease(ramp(t, 0.44, 0.52));
  const aA = ease(ramp(t, 0.5, 0.58));
  const kA = ease(ramp(t, 0.56, 0.64));
  const hA = ease(ramp(t, 0.68, 0.76));
  const unlock = ramp(t, 0.74, 0.8);
  const rA = ease(ramp(t, 0.7, 0.77));
  const xA = ease(ramp(t, 0.78, 0.85));
  const cols = P ? 2 : 4, gap = P ? 24 : 24;
  const tw = (S.w - (cols - 1) * gap) / cols, th = P ? 230 : 200;
  const ty = P ? 250 : 180;
  const icon = (i: number) => {
    const c = CLAUDE.CARD, s = P ? 60 : 52;
    if (i === 0) return <Key size={s * 0.8} color={c} />;
    if (i === 1) return <Padlock size={s * 0.85} color={c} />;
    if (i === 2) return <Switch on={1} size={s * 0.8} />;
    return (
      <svg viewBox="0 0 40 28" width={s * 1.3} height={s * 0.9}>
        <rect x={2} y={2} width={36} height={24} rx={3} fill={c} />
        <path d="M5 5L20 15L35 5" fill="none" stroke={TILE} strokeWidth={3.5} strokeLinejoin="round" />
      </svg>
    );
  };
  // the AI rule panel
  const ry = P ? 830 : 470;
  const em = P ? { x: S.x, y: ry, w: 460, h: 220 } : { x: S.x, y: ry, w: 470, h: 250 };
  const ai = P ? { x: S.x + 560, y: ry + 20, w: S.w - 560, h: 180 } : { x: 680, y: ry + 35, w: 330, h: 180 };
  const btn = P ? { x: S.x, y: ry + 320 } : { x: 1110, y: ry };
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      {p.tiles.map((s, i) => (
        <Box key={i} style={{ left: S.x + (i % cols) * (tw + gap), top: ty + Math.floor(i / cols) * (th + gap), width: tw, height: th, padding: '22px 24px', display: 'flex', flexDirection: 'column', justifyContent: 'space-between', ...rise(tA(i)) }}>
          <div>{icon(i)}</div>
          <Serif size={P ? 54 : 46} color={CLAUDE.CARD}>{s}</Serif>
        </Box>
      ))}
      <Src text={p.tilesSrc} a={tA(3)} P={P} style={{ left: S.x, top: ty + (P ? 2 * (th + gap) : th + 18) }} />
      {/* AI rule */}
      <Box dark={false} style={{ left: em.x, top: em.y, width: em.w, height: em.h, padding: '22px 26px', display: 'flex', flexDirection: 'column', gap: 16, ...rise(eA) }}>
        <div><Pill text={p.email} size={P ? 36 : 34} fill={CLAUDE.INK_SOFT} /></div>
        <div><Pill text={p.hidden} size={P ? 44 : 42} serif /></div>
      </Box>
      {!P && <Abs x={em.x + em.w + 40} y={ai.y + ai.h / 2 - 30} a={aA}><Arrow size={72} /></Abs>}
      {P && <Abs x={em.x + em.w + 26} y={ai.y + ai.h / 2 - 30} a={aA}><Arrow size={64} /></Abs>}
      <Box style={{ left: ai.x, top: ai.y, width: ai.w, height: ai.h, display: 'flex', alignItems: 'center', justifyContent: 'center', ...rise(aA) }}>
        <Serif size={P ? 72 : 66} color={CLAUDE.CARD}>{p.ai}</Serif>
      </Box>
      {!P && <Abs x={ai.x + ai.w + 30} y={ai.y + ai.h / 2 - 30} a={kA}><Arrow size={60} /></Abs>}
      <div style={{ position: 'absolute', left: btn.x, top: btn.y, display: 'flex', flexDirection: P ? 'row' : 'column', flexWrap: 'wrap', gap: 18, alignItems: 'flex-start', width: P ? S.w : S.r - btn.x, ...rise(kA) }}>
        {[p.pay, p.settings].map((b, i) => (
          <Pill key={i} text={b} size={P ? 48 : 46} fill={unlock > 0.5 ? GREEN : TILE}><Padlock size={(P ? 48 : 46) * 0.7} color={CLAUDE.CARD} open={unlock} /></Pill>
        ))}
        <div style={{ ...rise(hA) }}><Pill text={p.human} size={P ? 48 : 46} accent /></div>
      </div>
      <Src text={P ? p.rule916 : p.rule} a={rA} P={P} style={{ left: S.x, top: P ? 1360 : 744 }} />
      <Box dark={false} style={{ left: S.x, top: P ? 1480 : 810, width: S.w, padding: P ? '22px 26px' : '18px 26px', display: 'flex', flexDirection: 'column', gap: P ? 14 : 12, alignItems: 'flex-start', ...rise(xA) }}>
        <Pill text={P ? p.artex916 : p.artex} size={P ? 44 : 40} />
        <Pill text={P ? p.artexSrc916 : p.artexSrc} size={P ? 32 : 30} fill={CLAUDE.INK_SOFT} />
      </Box>
      <Bug st={st} />
    </AbsoluteFill>
  );
};
