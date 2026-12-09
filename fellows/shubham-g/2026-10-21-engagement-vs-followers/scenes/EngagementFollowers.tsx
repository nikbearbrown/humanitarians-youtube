import React from 'react';
import {AbsoluteFill} from 'remotion';
import {z} from 'zod';
import {CLAUDE} from '../tokens/claude';
import {ACCENT, Card, INK, SANS, SERIF, SOFT, STAGE, useBeat} from './SocialAiVisibility';
import {LogoBug} from './ContentRepurpose';
import {Check} from './OneIntoTen';
import {Caption, SparkLine, ty} from './ContentPerformance';

/**
 * EngagementFollowers.tsx — concept illustrations (C3) for the ai-explainer reel
 * "Engagement vs. Followers: 100,000 Followers or 1,000 Customers?" (@Shubh & @HumanitariansAI).
 *
 * Five scenes: two crowds drawn to scale (one square = 1,000 people) → the follower count
 * shrinking at every step (illustrative) → cheap vs effortful signals → the 1,000-true-fans
 * arithmetic (Kevin Kelly's own example) → the ladder from followers to customers.
 *
 * Dual-aspect: every scene reads useVideoConfig() and lays out natively for 1920×1080
 * (SAFE) or 1080×1920 (SAFE916); Root.tsx registers `<Name>` and `<Name>916`. Portrait
 * type clears GATE T's floor (serif ≥ 92, sans ≥ 78); shorter copy comes through the
 * vertical sheet's props. Checker lessons baked in: accent only on long bars / underlines,
 * no number discs, hairline borders, and illustration fills (TILE / TILE_DARK) kept well
 * outside GATE T's INK / MUTE / terracotta colour tolerances.
 *
 * HONESTY: the only figures are the brief's (100,000 vs 1,000) and Kelly's worked example
 * (1,000 × $100 a year = $100,000 a year). The funnel bars carry no numbers and are
 * captioned "Illustrative — not measured".
 */

const dur = {durationSeconds: z.number().default(13)};
const clamp01 = (v: number) => Math.min(1, Math.max(0, v));

/** illustration fills — light taupe crowd, deeper taupe customers (not text colours) */
const TILE = '#ABA38F';
const TILE_DARK = '#946F45';

/** A card with an optional accent bar along its top edge (the house-safe accent). */
const BarCard: React.FC<{style: React.CSSProperties; bar?: number; children?: React.ReactNode}> = ({style, bar = 0, children}) => (
  <Card style={{...style, position: 'absolute', boxSizing: 'border-box', overflow: 'hidden'}}>
    {bar > 0 && <div style={{position: 'absolute', left: 0, top: 0, height: 14, width: `${bar * 100}%`, background: ACCENT}} />}
    {children}
  </Card>
);

// ─────────────────────────────────────────────────────────────────────────────
// B02 — the choice, drawn to scale: 100 squares vs 1 square (1 square = 1,000 people)
// ─────────────────────────────────────────────────────────────────────────────
export const twoCrowdsSchema = z.object({
  ...dur,
  sparkLine: z.string().default('Big crowd, or real customers?'),
  leftNumber: z.string().default('100,000'),
  leftLabel: z.string().default('followers'),
  leftAt: z.number().default(0.15),
  rightNumber: z.string().default('1,000'),
  rightLabel: z.string().default('paying customers'),
  rightAt: z.number().default(0.38),
  scaleNote: z.string().default('1 square = 1,000 people'),
  biggerAt: z.number().default(0.56),
  bigger: z.string().default('100× bigger'),
  cheap: z.string().default('A follow costs nothing.'),
  cheapAt: z.number().default(0.72),
  trust: z.string().default('A purchase means trust.'),
  trustAt: z.number().default(0.86),
});
export type TwoCrowdsProps = z.infer<typeof twoCrowdsSchema>;

export const TwoCrowds: React.FC<TwoCrowdsProps> = (props) => {
  const {portrait, S, pop, ramp} = useBeat(props.durationSeconds);
  const T = ty(portrait);
  const fill = ramp(props.leftAt, 0.12);
  const r = pop(props.rightAt);
  const under = ramp(props.trustAt + 0.03, 0.06);
  const grid = (size: number, gap: number, x: number, y: number) => (
    Array.from({length: 100}, (_, i) => {
      const on = i < Math.round(fill * 100);
      return <div key={i} style={{position: 'absolute', left: x + (i % 10) * (size + gap), top: y + Math.floor(i / 10) * (size + gap),
        width: size, height: size, borderRadius: 4, background: TILE, opacity: on ? 1 : 0}} />;
    })
  );
  const Lines = () => (
    <>
      <div style={{opacity: pop(props.cheapAt), color: SOFT, fontStyle: 'italic'}}>{props.cheap}</div>
      <div style={{opacity: pop(props.trustAt), color: INK, fontWeight: 700, position: 'relative', display: 'inline-block', marginTop: portrait ? 18 : 10}}>
        {props.trust}
        <span style={{position: 'absolute', left: 0, right: 0, bottom: -12, height: 9, borderRadius: 5, background: ACCENT,
          transform: `scaleX(${under})`, transformOrigin: 'left'}} />
      </div>
    </>
  );
  if (portrait) {
    const size = 64, gap = 7, gw = 10 * size + 9 * gap; // 703
    const gx = S.x + (S.w - gw) / 2, gy = S.y + 260 + 130;
    const ry = gy + gw + 70;
    return (
      <AbsoluteFill style={{background: STAGE}}>
        <SparkLine text={props.sparkLine} portrait S={S} />
        <div style={{position: 'absolute', left: S.x, width: S.w, top: gy - 120, textAlign: 'center', fontFamily: SERIF, fontSize: T.serif,
          fontWeight: 700, color: INK, lineHeight: 1, opacity: pop(props.leftAt)}}>{props.leftNumber} <span style={{fontFamily: SANS, fontSize: T.sans, fontWeight: 400, color: SOFT}}>{props.leftLabel}</span></div>
        {grid(size, gap, gx, gy)}
        <div style={{position: 'absolute', left: gx, top: ry, width: size, height: size, borderRadius: 4, background: TILE_DARK, opacity: r}} />
        <div style={{position: 'absolute', left: gx + size + 30, top: ry - 14, fontFamily: SERIF, fontSize: T.serif, fontWeight: 700, color: INK,
          lineHeight: 1, opacity: r}}>{props.rightNumber}</div>
        <div style={{position: 'absolute', left: S.x, width: S.w, top: ry + 120, textAlign: 'center', fontFamily: SERIF, fontSize: T.serif, lineHeight: 1.1}}>
          <Lines />
        </div>
        <Caption text={props.scaleNote} S={S} portrait opacity={pop(props.leftAt)} />
        <LogoBug portrait />
      </AbsoluteFill>
    );
  }
  const size = 64, gap = 7, gw = 10 * size + 9 * gap; // 703
  const gx = S.x + 40, gy = 230;
  const rx = S.x + 1080;
  return (
    <AbsoluteFill style={{background: STAGE}}>
      <SparkLine text={props.sparkLine} portrait={false} S={S} />
      <div style={{position: 'absolute', left: gx, top: 145, fontFamily: SERIF, fontSize: 64, fontWeight: 700, color: INK, lineHeight: 1,
        opacity: pop(props.leftAt)}}>{props.leftNumber} <span style={{fontFamily: SANS, fontSize: 46, fontWeight: 400, color: SOFT}}>{props.leftLabel}</span></div>
      {grid(size, gap, gx, gy)}
      {/* the 100× bracket */}
      <div style={{position: 'absolute', left: gx + gw + 40, top: gy, width: 10, height: gw * ramp(props.biggerAt, 0.06), background: SOFT, borderRadius: 5}} />
      <div style={{position: 'absolute', left: gx + gw + 70, top: gy + gw / 2 - 30, fontFamily: SANS, fontSize: 48, fontWeight: 700, color: SOFT,
        lineHeight: 1, opacity: pop(props.biggerAt)}}>{props.bigger}</div>
      <div style={{position: 'absolute', left: rx, top: 145, fontFamily: SERIF, fontSize: 64, fontWeight: 700, color: INK, lineHeight: 1,
        opacity: r}}>{props.rightNumber} <span style={{fontFamily: SANS, fontSize: 46, fontWeight: 400, color: SOFT}}>{props.rightLabel}</span></div>
      <div style={{position: 'absolute', left: rx, top: gy, width: size, height: size, borderRadius: 4, background: TILE_DARK, opacity: r,
        transform: `scale(${0.6 + 0.4 * r})`}} />
      <div style={{position: 'absolute', left: rx, width: S.r - rx, top: gy + 120, fontFamily: SERIF, fontSize: 68, lineHeight: 1.2}}>
        <Lines />
      </div>
      <Caption text={props.scaleNote} S={S} portrait={false} opacity={pop(props.leftAt)} />
      <LogoBug />
    </AbsoluteFill>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// B03 — the count shrinks at every step (illustrative; no numbers)
// ─────────────────────────────────────────────────────────────────────────────
export const followerFunnelSchema = z.object({
  ...dur,
  sparkLine: z.string().default('The count shrinks at every step.'),
  steps: z.array(z.object({label: z.string(), share: z.number(), at: z.number()})).default([
    {label: 'Followed you', share: 1, at: 0.04},
    {label: 'Saw this post', share: 0.42, at: 0.35},
    {label: 'Engaged', share: 0.16, at: 0.57},
    {label: 'Bought', share: 0.05, at: 0.7},
  ]),
  caption: z.string().default('Illustrative — not measured'),
  captionAt: z.number().default(0.04),
  line: z.string().default('The big number shrinks at every step.'),
  lineAt: z.number().default(0.83),
});
export type FollowerFunnelProps = z.infer<typeof followerFunnelSchema>;

export const FollowerFunnel: React.FC<FollowerFunnelProps> = (props) => {
  const {portrait, S, pop, ramp} = useBeat(props.durationSeconds);
  const T = ty(portrait);
  const n = props.steps.length;
  const top = portrait ? S.y + 260 : 170;
  const labelW = portrait ? 0 : 470;
  const rowH = portrait ? 270 : 150, gap = portrait ? 30 : 28;
  const barX = S.x + labelW, barW = S.w - labelW;
  const barH = portrait ? 110 : 110;
  return (
    <AbsoluteFill style={{background: STAGE}}>
      <SparkLine text={props.sparkLine} portrait={portrait} S={S} />
      {props.steps.map((s, i) => {
        const y = top + i * (rowH + gap);
        const t = pop(s.at), grow = ramp(s.at, 0.06);
        const last = i === n - 1;
        const by = portrait ? y + 120 : y + (rowH - barH) / 2;
        return (
          <React.Fragment key={i}>
            <div style={{position: 'absolute', left: S.x, top: portrait ? y : y, width: portrait ? S.w : labelW - 30, height: portrait ? 100 : rowH,
              display: 'flex', alignItems: 'center', fontFamily: SERIF, fontSize: portrait ? T.serif : 60, fontWeight: 700,
              color: last ? INK : INK, lineHeight: 1, opacity: 0.35 + 0.65 * t}}>{s.label}</div>
            <div style={{position: 'absolute', left: barX, top: by, height: barH, width: Math.max(barH * 0.9, barW * s.share) * grow,
              borderRadius: 14, background: last ? TILE_DARK : TILE, opacity: t}} />
          </React.Fragment>
        );
      })}
      <div style={{position: 'absolute', left: S.x, width: S.w, top: top + n * (rowH + gap) + (portrait ? 10 : 0), textAlign: portrait ? 'center' : 'left',
        fontFamily: SERIF, fontSize: portrait ? T.serif : 60, fontStyle: 'italic', color: INK, lineHeight: 1.05, opacity: pop(props.lineAt)}}>
        {props.line}
        <div style={{height: 9, borderRadius: 5, marginTop: 16, background: ACCENT, width: portrait ? '100%' : 980,
          transform: `scaleX(${ramp(props.lineAt + 0.04, 0.06)})`, transformOrigin: 'left'}} />
      </div>
      <Caption text={props.caption} S={S} portrait={portrait} opacity={pop(props.captionAt)} />
      <LogoBug portrait={portrait} />
    </AbsoluteFill>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// B04 — cheap signals vs signals that cost effort
// ─────────────────────────────────────────────────────────────────────────────
const sig = z.object({label: z.string(), at: z.number()});
export const effortSignalsSchema = z.object({
  ...dur,
  sparkLine: z.string().default('Effort shows who cares.'),
  cheapTitle: z.string().default('CHEAP'),
  cheapNote: z.string().default('one tap'),
  cheap: z.array(sig).default([{label: 'Follows', at: 0.21}, {label: 'Likes', at: 0.25}]),
  effortTitle: z.string().default('COSTS EFFORT'),
  effortNote: z.string().default('who really cares'),
  effort: z.array(sig).default([
    {label: 'Comments', at: 0.39}, {label: 'Saves', at: 0.42}, {label: 'Shares', at: 0.49},
    {label: 'Replies', at: 0.56}, {label: 'Repeat buyers', at: 0.6},
  ]),
  accentAt: z.number().default(0.73),
});
export type EffortSignalsProps = z.infer<typeof effortSignalsSchema>;

export const EffortSignals: React.FC<EffortSignalsProps> = (props) => {
  const {portrait, S, pop, ramp} = useBeat(props.durationSeconds);
  const T = ty(portrait);
  const acc = ramp(props.accentAt, 0.08);
  const cheapIn = pop(props.cheap[0]?.at ?? 0.2), effIn = pop(props.effort[0]?.at ?? 0.4);
  const fade = ramp(props.effort[0]?.at ?? 0.4, 0.15);
  const Item: React.FC<{label: string; at: number; on: boolean; size: number}> = ({label, at, on, size}) => {
    const t = pop(at);
    return (
      <div style={{display: 'flex', alignItems: 'center', gap: 18, opacity: 0.3 + 0.7 * t, height: size * 1.55}}>
        {on ? <span style={{opacity: t}}><Check size={size * 0.95} /></span> : <span style={{width: size * 0.95, height: 8, background: TILE, borderRadius: 4}} />}
        <span style={{fontFamily: SERIF, fontSize: size, fontWeight: 700, color: on ? INK : SOFT, lineHeight: 1}}>{label}</span>
      </div>
    );
  };
  if (portrait) {
    const top = S.y + 260, cH = 460, eH = 890;
    return (
      <AbsoluteFill style={{background: STAGE}}>
        <SparkLine text={props.sparkLine} portrait S={S} />
        <BarCard style={{left: S.x, top, width: S.w, height: cH, padding: '34px 44px', opacity: cheapIn * (1 - 0.35 * fade), background: CLAUDE.FOOTER,
          border: `3px solid ${CLAUDE.BORDER}`}}>
          <div style={{fontFamily: SANS, fontSize: T.sans, fontWeight: 700, letterSpacing: '0.06em', color: SOFT, lineHeight: 1}}>{props.cheapTitle}</div>
          <div style={{marginTop: 20}}>{props.cheap.map((c, i) => <Item key={i} {...c} on={false} size={T.serif} />)}</div>
        </BarCard>
        <BarCard bar={acc} style={{left: S.x, top: top + cH + 40, width: S.w, height: eH, padding: '34px 44px', opacity: effIn, border: `3px solid ${CLAUDE.BORDER}`}}>
          <div style={{fontFamily: SANS, fontSize: T.sans, fontWeight: 700, letterSpacing: '0.06em', color: SOFT, lineHeight: 1}}>{props.effortTitle}</div>
          <div style={{marginTop: 20}}>{props.effort.map((c, i) => <Item key={i} {...c} on size={T.serif} />)}</div>
        </BarCard>
        <LogoBug portrait />
      </AbsoluteFill>
    );
  }
  const top = 165, h = 800, gap = 50, cw = 640, ew = S.w - cw - gap;
  return (
    <AbsoluteFill style={{background: STAGE}}>
      <SparkLine text={props.sparkLine} portrait={false} S={S} />
      <BarCard style={{left: S.x, top, width: cw, height: h, padding: '40px 48px', opacity: cheapIn * (1 - 0.35 * fade), background: CLAUDE.FOOTER}}>
        <div style={{fontFamily: SANS, fontSize: T.sans, fontWeight: 700, letterSpacing: '0.08em', color: SOFT, lineHeight: 1}}>{props.cheapTitle}</div>
        <div style={{fontFamily: SERIF, fontSize: 52, fontStyle: 'italic', color: SOFT, lineHeight: 1, marginTop: 18}}>{props.cheapNote}</div>
        <div style={{marginTop: 40}}>{props.cheap.map((c, i) => <Item key={i} {...c} on={false} size={66} />)}</div>
      </BarCard>
      <BarCard bar={acc} style={{left: S.x + cw + gap, top, width: ew, height: h, padding: '40px 48px', opacity: effIn}}>
        <div style={{fontFamily: SANS, fontSize: T.sans, fontWeight: 700, letterSpacing: '0.08em', color: SOFT, lineHeight: 1}}>{props.effortTitle}</div>
        <div style={{fontFamily: SERIF, fontSize: 52, fontStyle: 'italic', color: SOFT, lineHeight: 1, marginTop: 18, opacity: pop(props.accentAt)}}>{props.effortNote}</div>
        <div style={{marginTop: 30}}>{props.effort.map((c, i) => <Item key={i} {...c} on size={66} />)}</div>
      </BarCard>
      <LogoBug />
    </AbsoluteFill>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// B06 — the 1,000-true-fans arithmetic (Kevin Kelly's own example)
// ─────────────────────────────────────────────────────────────────────────────
export const trueFansMathSchema = z.object({
  ...dur,
  sparkLine: z.string().default('1,000 true fans.'),
  terms: z.array(z.object({big: z.string(), small: z.string(), at: z.number()})).default([
    {big: '1,000', small: 'customers', at: 0.02},
    {big: '× $100', small: 'each, a year', at: 0.13},
    {big: '= $100,000', small: 'a year', at: 0.23},
  ]),
  contrast: z.string().default('100,000 followers who never buy  →  $0'),
  contrastAt: z.number().default(0.76),
  source: z.string().default('Example: Kevin Kelly, “1,000 True Fans”, The Technium, 2008'),
  sourceAt: z.number().default(0.47),
});
export type TrueFansMathProps = z.infer<typeof trueFansMathSchema>;

export const TrueFansMath: React.FC<TrueFansMathProps> = (props) => {
  const {portrait, S, pop, ramp} = useBeat(props.durationSeconds);
  const T = ty(portrait);
  const n = props.terms.length;
  const under = ramp((props.terms[n - 1]?.at ?? 0.23) + 0.05, 0.08);
  const srcIn = pop(props.sourceAt);
  const Term: React.FC<{big: string; small: string; at: number; last: boolean; bigPx: number; smallPx: number}> = ({big, small, at, last, bigPx, smallPx}) => {
    const t = pop(at);
    return (
      <div style={{opacity: t, transform: `translateY(${(1 - t) * 20}px)`, textAlign: 'center'}}>
        <div style={{display: 'inline-block', position: 'relative', fontFamily: SERIF, fontSize: bigPx, fontWeight: 700, color: INK, lineHeight: 1,
          whiteSpace: 'nowrap', fontVariantNumeric: 'lining-nums'}}>
          {big}
          {last && <span style={{position: 'absolute', left: 0, right: 0, bottom: -18, height: 12, borderRadius: 6, background: ACCENT,
            transform: `scaleX(${under})`, transformOrigin: 'left'}} />}
        </div>
        <div style={{fontFamily: SANS, fontSize: smallPx, color: SOFT, lineHeight: 1, marginTop: last ? 40 : 26}}>{small}</div>
      </div>
    );
  };
  if (portrait) {
    const top = S.y + 300;
    return (
      <AbsoluteFill style={{background: STAGE}}>
        <SparkLine text={props.sparkLine} portrait S={S} />
        <div style={{position: 'absolute', left: S.x, width: S.w, top, display: 'flex', flexDirection: 'column', gap: 60}}>
          {props.terms.map((t, i) => <Term key={i} {...t} last={i === n - 1} bigPx={150} smallPx={T.sans} />)}
        </div>
        <div style={{position: 'absolute', left: S.x, width: S.w, top: top + 3 * 314 + 10, textAlign: 'center', fontFamily: SERIF, fontSize: T.serif,
          fontStyle: 'italic', color: SOFT, lineHeight: 1.1, whiteSpace: 'pre-line', opacity: pop(props.contrastAt)}}>{props.contrast}</div>
        <div style={{position: 'absolute', left: S.x, width: S.w, top: S.b - 230, textAlign: 'center', fontFamily: SANS, fontSize: T.sans, color: SOFT,
          lineHeight: 1.1, opacity: srcIn}}>{props.source}</div>
        <LogoBug portrait />
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{background: STAGE}}>
      <SparkLine text={props.sparkLine} portrait={false} S={S} />
      <BarCard style={{left: S.x, top: 175, width: S.w, height: 470, display: 'flex', alignItems: 'center', justifyContent: 'space-evenly', padding: '0 40px'}}>
        {props.terms.map((t, i) => <Term key={i} {...t} last={i === n - 1} bigPx={136} smallPx={48} />)}
      </BarCard>
      <div style={{position: 'absolute', left: S.x, width: S.w, top: 715, textAlign: 'center', fontFamily: SERIF, fontSize: 64, fontStyle: 'italic',
        color: SOFT, lineHeight: 1, opacity: pop(props.contrastAt)}}>{props.contrast}</div>
      <div style={{position: 'absolute', left: S.x, width: S.w, top: 850, textAlign: 'center', fontFamily: SANS, fontSize: 46, color: SOFT, lineHeight: 1,
        opacity: srcIn}}>{props.source}</div>
      <LogoBug />
    </AbsoluteFill>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// B07 — reach first, then trust: followers → conversations → customers
// ─────────────────────────────────────────────────────────────────────────────
export const fanLadderSchema = z.object({
  ...dur,
  sparkLine: z.string().default('Reach first, then trust.'),
  notes: z.array(z.object({title: z.string(), line: z.string(), at: z.number()})).default([
    {title: 'Followers still matter', line: 'reach is how new people find you', at: 0.06},
    {title: 'True fans take years', line: 'trust is earned, one person at a time', at: 0.41},
  ]),
  steps: z.array(z.object({label: z.string(), at: z.number()})).default([
    {label: 'Followers', at: 0.69}, {label: 'Conversations', at: 0.75}, {label: 'Customers', at: 0.84},
  ]),
  line: z.string().default('Don’t chase the count. Earn the customer.'),
});
export type FanLadderProps = z.infer<typeof fanLadderSchema>;

export const FanLadder: React.FC<FanLadderProps> = (props) => {
  const {portrait, S, pop, ramp, width, height} = useBeat(props.durationSeconds);
  const T = ty(portrait);
  const ns = props.steps.length;
  const lastIn = pop(props.steps[ns - 1]?.at ?? 0.9);
  if (portrait) {
    const top = S.y + 260, noteH = 250, gap = 30;
    const sTop = top + 2 * (noteH + gap) + 40, sH = 160, aH = 80;
    return (
      <AbsoluteFill style={{background: STAGE}}>
        <SparkLine text={props.sparkLine} portrait S={S} />
        {props.notes.map((nt, i) => {
          const t = pop(nt.at);
          return (
            <BarCard key={i} style={{left: S.x, top: top + i * (noteH + gap), width: S.w, height: noteH, padding: '0 40px', display: 'flex',
              flexDirection: 'column', justifyContent: 'center', opacity: 0.3 + 0.7 * t, background: CLAUDE.FOOTER, border: `3px solid ${CLAUDE.BORDER}`}}>
              <div style={{fontFamily: SERIF, fontSize: T.serif, fontWeight: 700, color: INK, lineHeight: 1}}>{nt.title}</div>
              <div style={{fontFamily: SANS, fontSize: T.sans, fontStyle: 'italic', color: SOFT, lineHeight: 1.05, marginTop: 16}}>{nt.line}</div>
            </BarCard>
          );
        })}
        <svg width={width} height={height} style={{position: 'absolute', left: 0, top: 0}}>
          {props.steps.slice(1).map((s, i) => {
            const cx = S.x + S.w / 2, y0 = sTop + (i + 1) * sH + i * aH + 12;
            const a = ramp(s.at - 0.03, 0.03);
            return (
              <g key={i} opacity={a}>
                <line x1={cx} y1={y0} x2={cx} y2={y0 + aH - 34} stroke={INK} strokeWidth={8} strokeLinecap="round" />
                <path d={`M ${cx - 22} ${y0 + aH - 44} L ${cx} ${y0 + aH - 22} L ${cx + 22} ${y0 + aH - 44}`} fill="none" stroke={INK} strokeWidth={8}
                  strokeLinecap="round" strokeLinejoin="round" />
              </g>
            );
          })}
        </svg>
        {props.steps.map((s, i) => {
          const t = pop(s.at);
          return (
            <BarCard key={i} bar={i === ns - 1 ? lastIn : 0} style={{left: S.x + 80, top: sTop + i * (sH + aH), width: S.w - 160, height: sH,
              display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: t, border: `3px solid ${CLAUDE.BORDER}`}}>
              <span style={{fontFamily: SERIF, fontSize: T.serif, fontWeight: 700, color: INK, lineHeight: 1}}>{s.label}</span>
            </BarCard>
          );
        })}
        <LogoBug portrait />
      </AbsoluteFill>
    );
  }
  const top = 165, noteH = 250, gap = 40, nw = (S.w - gap) / 2;
  const sTop = 520, sH = 230, arrowW = 110, sw = (S.w - arrowW * (ns - 1)) / ns;
  return (
    <AbsoluteFill style={{background: STAGE}}>
      <SparkLine text={props.sparkLine} portrait={false} S={S} />
      {props.notes.map((nt, i) => {
        const t = pop(nt.at);
        return (
          <BarCard key={i} style={{left: S.x + i * (nw + gap), top, width: nw, height: noteH, padding: '0 44px', display: 'flex', flexDirection: 'column',
            justifyContent: 'center', opacity: 0.3 + 0.7 * t, background: CLAUDE.FOOTER}}>
            <div style={{fontFamily: SERIF, fontSize: 64, fontWeight: 700, color: INK, lineHeight: 1}}>{nt.title}</div>
            <div style={{fontFamily: SERIF, fontSize: 50, fontStyle: 'italic', color: SOFT, lineHeight: 1.1, marginTop: 20}}>{nt.line}</div>
          </BarCard>
        );
      })}
      <svg width={width} height={height} style={{position: 'absolute', left: 0, top: 0}}>
        {props.steps.slice(1).map((s, i) => {
          const x0 = S.x + (i + 1) * sw + i * arrowW + 18, y = sTop + sH / 2;
          const a = ramp(s.at - 0.03, 0.03);
          return (
            <g key={i} opacity={a}>
              <line x1={x0} y1={y} x2={x0 + arrowW - 44} y2={y} stroke={INK} strokeWidth={8} strokeLinecap="round" />
              <path d={`M ${x0 + arrowW - 62} ${y - 22} L ${x0 + arrowW - 40} ${y} L ${x0 + arrowW - 62} ${y + 22}`} fill="none" stroke={INK} strokeWidth={8}
                strokeLinecap="round" strokeLinejoin="round" />
            </g>
          );
        })}
      </svg>
      {props.steps.map((s, i) => {
        const t = pop(s.at);
        return (
          <BarCard key={i} bar={i === ns - 1 ? lastIn : 0} style={{left: S.x + i * (sw + arrowW), top: sTop, width: sw, height: sH, display: 'flex',
            alignItems: 'center', justifyContent: 'center', opacity: t, transform: `translateY(${(1 - t) * 20}px)`}}>
            <span style={{fontFamily: SERIF, fontSize: 60, fontWeight: 700, color: INK, lineHeight: 1, whiteSpace: 'nowrap'}}>{s.label}</span>
          </BarCard>
        );
      })}
      <div style={{position: 'absolute', left: S.x, width: S.w, top: 830, textAlign: 'center', fontFamily: SERIF, fontSize: 60, fontStyle: 'italic',
        color: INK, lineHeight: 1, opacity: lastIn}}>{props.line}</div>
      <LogoBug />
    </AbsoluteFill>
  );
};
