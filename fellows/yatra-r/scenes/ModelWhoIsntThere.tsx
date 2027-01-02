/**
 * ModelWhoIsntThere.tsx — reel-local scenes for `yatra-the-model-who-isnt-there`
 * ("The Model Who Isn't There." — fashion brands blend real and AI-generated models; real
 * models and their agencies push for disclosure and pay; New York and the EU start to require it).
 *
 * ── WHY THESE ARE NEW COMPONENTS ─────────────────────────────────────────────
 * The human asked for a new video, not a variation. No earlier @Yatra family is reused.
 * Shapes come from this reel's argument: two identical model cards where one turns out to be
 * AI, a product feed passing a quality-control sweep beside a planned real-vs-synthetic test,
 * three brands' three approaches (an AI twin with permission, one garment restyled, a feed
 * filling with synthetic tiles), a likeness-licence flow with DISCLOSE / PAY attached, two law
 * cards with stamps, a product card whose "real or AI?" slot stays empty, and a ledger.
 *
 * ── ONE COMPONENT, BOTH ASPECTS ──────────────────────────────────────────────
 * Registered as `MdlX` (1920×1080) and `MdlX916` (1080×1920); length is a PROP —
 * calculateMetadata reads data.durationS (the MEASURED Kokoro length). Portrait keeps
 * content above y≈1440.
 *
 * ── THE SOURCING CONSTRAINT, ENFORCED BY THE TYPES ───────────────────────────
 * No statistics were supplied. There is NO numeric prop anywhere: MdlFeed's sales/returns test
 * has no values and REQUIRES `testNote` ("no results reported"); MdlBrands' "much of" stays words.
 * MdlDemand has no `source` prop: the agency-demands point was supplied without a publisher.
 */
import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {SAFE, SAFE916} from '../tokens/layout';
import {CLAUDE, CLAUDE_FONT} from '../tokens/claude';

const STAGE = '#F2F0E9';
const RULE = '#D8D4C8';
const MUTE = '#7A7265';
const INK = CLAUDE.INK;
const ACC = CLAUDE.SPARK;
const CARD = CLAUDE.CARD;
const BORDER = CLAUDE.BORDER;
const GARMENTS = ['#7E7462', '#A89878', '#5F584A', '#B9AC93'];

const ease = (t: number) => 1 - Math.pow(1 - Math.min(1, Math.max(0, t)), 3);
const win = (p: number, a: number, b: number) => ease((p - a) / (b - a));

const useP = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  return Math.min(1, Math.max(0, frame / Math.max(1, durationInFrames - 1)));
};

type Box = {pt: boolean; x: number; y: number; w: number; r: number; b: number};
const useBox = (): Box => {
  const {width, height} = useVideoConfig();
  if (height > width) {
    return {pt: true, x: SAFE916.x, y: SAFE916.y, w: 906, r: SAFE916.x + 906, b: 1440};
  }
  return {pt: false, x: SAFE.x, y: SAFE.y, w: SAFE.w, r: SAFE.r, b: SAFE.b};
};

const Stage: React.FC<{B: Box; children: React.ReactNode}> = ({B, children}) => (
  <AbsoluteFill style={{backgroundColor: STAGE}}>
    {children}
    {B.pt ? (
      <div style={{position: 'absolute', left: B.x, top: B.b + 40, fontFamily: CLAUDE_FONT.serif, fontSize: 30, color: INK, opacity: 0.3, letterSpacing: '.04em'}}>@Yatra</div>
    ) : (
      <div style={{position: 'absolute', right: 1920 - SAFE.r, bottom: 1080 - SAFE.b, fontFamily: CLAUDE_FONT.serif, fontSize: 26, color: INK, opacity: 0.3, letterSpacing: '.04em'}}>@Yatra</div>
    )}
  </AbsoluteFill>
);

const Eyebrow: React.FC<{B: Box; text: string; opacity?: number}> = ({B, text, opacity = 1}) => (
  <div style={{position: 'absolute', left: B.x, top: B.y + 6, width: B.w, fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 26 : 22, letterSpacing: '.18em', color: MUTE, fontWeight: 600, opacity}}>
    {text.toUpperCase()}
  </div>
);

const Head: React.FC<{B: Box; meta: string; title: string; p: number}> = ({B, meta, title, p}) => (
  <>
    <Eyebrow B={B} text={meta} opacity={win(p, 0.0, 0.06)} />
    <div style={{position: 'absolute', left: B.x, top: B.y + (B.pt ? 64 : 62), width: B.w, fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 72 : 80, color: INK, lineHeight: 1.06, opacity: win(p, 0.02, 0.08)}}>
      {title}
    </div>
  </>
);

/** Provenance: always muted ink, never the accent. */
const Source: React.FC<{B: Box; source: string; opacity: number; top?: number}> = ({B, source, opacity, top}) => (
  <div style={{position: 'absolute', left: B.x, top: top ?? (B.pt ? 1370 : SAFE.b - 70), width: B.w - (B.pt ? 0 : 220), fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 27 : 25, lineHeight: 1.3, color: MUTE, opacity}}>
    Source: {source}
  </div>
);

/** A label tag in a platform style. */
const Tag: React.FC<{text: string; hot?: boolean; dark?: boolean; size: number; icon?: string}> = ({text, hot, dark, size, icon}) => (
  <span style={{display: 'inline-flex', alignItems: 'center', gap: size * 0.4, fontFamily: CLAUDE_FONT.ui, fontSize: size, fontWeight: 600, color: hot || dark ? '#FFFFFF' : INK, backgroundColor: hot ? ACC : dark ? INK : CARD, border: hot || dark ? 'none' : `1px solid ${BORDER}`, borderRadius: 999, padding: `${size * 0.32}px ${size * 0.75}px`, whiteSpace: 'nowrap', boxShadow: '0 2px 8px rgba(61,57,41,0.12)'}}>
    {icon ? <span>{icon}</span> : null}{text}
  </span>
);

/**
 * A "model" — pure shapes (head, hair, shoulders, garment) on a photo card. Never a real image,
 * never a real person. Real and AI versions are drawn IDENTICALLY on purpose: that is the point.
 * `dashed` outlines the AI twin where the narration names it as a copy.
 */
const Figure: React.FC<{w: number; h: number; garment?: string; dashed?: boolean; ghost?: number; bg?: string}> = ({w, h, garment = GARMENTS[0], dashed, ghost = 0, bg = '#E9E3D5'}) => {
  const hr = Math.min(w, h) * 0.13;
  const hx = w / 2;
  const hy = h * 0.3;
  return (
    <div style={{position: 'relative', width: w, height: h, borderRadius: 16, overflow: 'hidden', border: dashed ? `3px dashed ${INK}` : `1px solid ${BORDER}`, boxSizing: 'border-box', backgroundColor: bg}}>
      <svg width={w} height={h} style={{position: 'absolute', left: 0, top: 0}}>
        <rect x={0} y={h * 0.78} width={w} height={h * 0.22} fill="#DCD4C3" />
        <rect x={hx - hr * 0.35} y={hy + hr * 0.7} width={hr * 0.7} height={hr * 0.9} fill="#C9B79C" />
        <polygon points={`${w * 0.2},${h} ${w * 0.3},${hy + hr * 1.45} ${w * 0.7},${hy + hr * 1.45} ${w * 0.8},${h}`} fill={garment} />
        <circle cx={hx} cy={hy} r={hr} fill="#C9B79C" />
        <path d={`M ${hx - hr * 1.05} ${hy + hr * 0.35} A ${hr * 1.05} ${hr * 1.1} 0 0 1 ${hx + hr * 1.05} ${hy + hr * 0.35} L ${hx + hr * 0.8} ${hy - hr * 0.15} L ${hx - hr * 0.8} ${hy - hr * 0.15} Z`} fill="#5A4E40" />
      </svg>
      <div style={{position: 'absolute', inset: 0, backgroundColor: STAGE, opacity: ghost}} />
    </div>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B01 — MdlBluf: "Real model?" sets beside two IDENTICAL model cards; on "Not always." one
   card's hidden tag flips to AI-generated (accent); three lines land in narration order.
   ═══════════════════════════════════════════════════════════════════════════ */
export type MdlBlufData = {slideMeta: string; ask: string; answer: string; realLabel: string; aiLabel: string; lines: string[]; durationS?: number};

export const MdlBluf: React.FC<{data: MdlBlufData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const ans = win(p, 0.3, 0.36);
  const flip = win(p, 0.32, 0.38);
  const ats = [0.46, 0.66, 0.86];
  const cw = B.pt ? 436 : 330;
  const ch = B.pt ? 420 : 640;
  const cards = B.pt ? [{x: B.x, y: B.y + 300}, {x: B.x + 470, y: B.y + 300}] : [{x: B.x + 1030, y: B.y + 210}, {x: B.x + 1398, y: B.y + 210}];
  const linesTop = B.pt ? B.y + 790 : B.y + 330;
  const lw = B.pt ? B.w : 940;
  const step = B.pt ? 160 : 190;
  return (
    <Stage B={B}>
      <Eyebrow B={B} text={data.slideMeta} opacity={win(p, 0, 0.05)} />
      <div style={{position: 'absolute', left: B.x, top: B.y + (B.pt ? 60 : 56), display: 'flex', alignItems: 'baseline', gap: B.pt ? 26 : 36, flexWrap: 'wrap', width: B.pt ? B.w : 1700}}>
        <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 96 : 120, lineHeight: 1.05, color: INK, opacity: win(p, 0.02, 0.08)}}>{data.ask}</span>
        <span style={{fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: B.pt ? 96 : 120, lineHeight: 1.05, color: ACC, opacity: ans, display: 'inline-block', transform: `translateY(${16 * (1 - ans)}px)`}}>{data.answer}</span>
      </div>
      {cards.map((c, i) => (
        <div key={i} style={{position: 'absolute', left: c.x, top: c.y, opacity: win(p, 0.04 + i * 0.03, 0.1 + i * 0.03)}}>
          <Figure w={cw} h={ch} garment={GARMENTS[i === 0 ? 0 : 0]} />
          <div style={{position: 'absolute', left: 0, right: 0, bottom: 22, display: 'flex', justifyContent: 'center'}}>
            {flip < 0.5 ? (
              <span style={{opacity: 1 - flip * 2}}><Tag text="?" size={B.pt ? 32 : 32} /></span>
            ) : (
              <span style={{opacity: (flip - 0.5) * 2}}><Tag text={i === 0 ? data.realLabel : data.aiLabel} hot={i === 1} size={B.pt ? 32 : 32} /></span>
            )}
          </div>
        </div>
      ))}
      {data.lines.map((ln, i) => {
        const g = win(p, ats[i], ats[i] + 0.07);
        return (
          <div key={i} style={{position: 'absolute', left: B.x, top: linesTop + i * step + 18 * (1 - g), width: lw, display: 'flex', gap: B.pt ? 24 : 34, alignItems: 'baseline', opacity: g}}>
            <div style={{width: B.pt ? 40 : 48, flexShrink: 0, fontFamily: CLAUDE_FONT.mono, fontSize: B.pt ? 38 : 42, color: MUTE}}>{i + 1}</div>
            <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 56 : 62, lineHeight: 1.12, color: INK}}>{ln}</div>
          </div>
        );
      })}
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B02 — MdlFeed: a product feed of six model cards; tags reveal REAL / AI; a quality-control
   sweep passes over every card and checks it; beside it the PLANNED test — real vs synthetic,
   measured against sales and returns (accent), with NO values (REQUIRED testNote).
   ═══════════════════════════════════════════════════════════════════════════ */
export type MdlFeedData = {slideMeta: string; title: string; realLabel: string; aiLabel: string; qc: string; qcNote: string; testHead: string; testA: string; testB: string; metrics: string[]; testNote: string; source: string; durationS?: number};

export const MdlFeed: React.FC<{data: MdlFeedData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const isAI = [false, true, false, true, true, false];
  const tags = win(p, 0.2, 0.28);
  const sweep = win(p, 0.36, 0.58);
  const test = win(p, 0.62, 0.68);
  const met = win(p, 0.78, 0.84);
  const cols = 3;
  const gap = B.pt ? 33 : 24;
  const cw = B.pt ? 280 : 245;
  const ch = B.pt ? 240 : 300;
  const g0 = {x: B.x, y: B.y + (B.pt ? 210 : 200)};
  const gridW = cols * cw + (cols - 1) * gap;
  const gridH = 2 * ch + gap;
  const panel = B.pt ? {x: B.x, y: B.y + 790, w: B.w, h: 440} : {x: B.x + 830, y: B.y + 200, w: B.w - 830, h: 680};
  const sweepY = g0.y - 10 + (gridH + 20) * sweep;
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      {isAI.map((ai, i) => {
        const cx = g0.x + (i % cols) * (cw + gap);
        const cy = g0.y + Math.floor(i / cols) * (ch + gap);
        const checked = sweep > 0.02 && sweepY > cy + ch * 0.5;
        return (
          <div key={i} style={{position: 'absolute', left: cx, top: cy, opacity: win(p, 0.04 + i * 0.015, 0.09 + i * 0.015)}}>
            <Figure w={cw} h={ch} garment={GARMENTS[i % 4]} />
            <div style={{position: 'absolute', left: 14, top: 14, opacity: tags}}>
              <Tag text={ai ? data.aiLabel : data.realLabel} dark={ai} size={B.pt ? 24 : 22} />
            </div>
            <div style={{position: 'absolute', right: 14, bottom: 14, width: 46, height: 46, borderRadius: 12, backgroundColor: INK, color: CARD, fontFamily: CLAUDE_FONT.ui, fontSize: 26, fontWeight: 700, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: checked ? 1 : 0}}>✓</div>
          </div>
        );
      })}
      {/* the QC sweep */}
      <div style={{position: 'absolute', left: g0.x - 12, top: sweepY, width: gridW + 24, height: 6, borderRadius: 3, backgroundColor: INK, opacity: sweep > 0.01 && sweep < 0.99 ? 0.75 : 0}} />
      <div style={{position: 'absolute', left: g0.x, top: g0.y + gridH + (B.pt ? 16 : 26), width: gridW, display: 'flex', alignItems: 'baseline', gap: 18, opacity: win(p, 0.36, 0.42)}}>
        <span style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 28 : 28, fontWeight: 700, letterSpacing: '.14em', color: INK}}>✓ {data.qc.toUpperCase()}</span>
        <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 36 : 36, color: MUTE}}>· {data.qcNote}</span>
      </div>
      {/* the planned test */}
      <div style={{position: 'absolute', left: panel.x, top: panel.y, width: panel.w, height: panel.h, border: `2px dashed ${RULE}`, borderRadius: 22, boxSizing: 'border-box', padding: B.pt ? '24px 30px' : '34px 40px', opacity: test}}>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 26 : 28, fontWeight: 700, letterSpacing: '.16em', color: MUTE}}>{data.testHead.toUpperCase()}</div>
        <div style={{display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginTop: B.pt ? 18 : 34}}>
          {[data.testA, data.testB].map((t, k) => (
            <div key={k} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 12, width: B.pt ? 330 : 330}}>
              <Figure w={B.pt ? 120 : 200} h={B.pt ? 130 : 250} garment={GARMENTS[k + 1]} dashed={k === 1} />
              <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 38 : 42, color: INK, textAlign: 'center'}}>{t}</div>
            </div>
          ))}
        </div>
        <svg width={B.pt ? 846 : 848} height={B.pt ? 4 : 4} style={{display: 'block', marginTop: B.pt ? 14 : 24}}>
          <line x1={0} y1={2} x2={B.pt ? 846 : 848} y2={2} stroke={RULE} strokeWidth={3} />
        </svg>
        <div style={{display: 'flex', alignItems: 'center', gap: 18, marginTop: B.pt ? 16 : 26, opacity: met, flexWrap: 'wrap'}}>
          <span style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 28 : 30, color: MUTE}}>measured against</span>
          {data.metrics.map((m, k) => <Tag key={k} text={m} hot size={B.pt ? 30 : 32} />)}
        </div>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontStyle: 'italic', fontSize: B.pt ? 27 : 28, color: MUTE, marginTop: B.pt ? 14 : 24, opacity: win(p, 0.88, 0.92)}}>{data.testNote}</div>
      </div>
      <Source B={B} source={data.source} opacity={win(p, 0.9, 0.95)} top={B.pt ? undefined : SAFE.b - 42} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B03 — MdlBrands: three brands, three approaches. H&M: a real model casts an AI twin with a
   permission check between them (accent). Zara: one figure's garment cycles outfits. Zalando:
   a marketing grid fills with synthetic tiles. "Much of" stays words — no count.
   ═══════════════════════════════════════════════════════════════════════════ */
export type MdlBrandsData = {slideMeta: string; title: string; brands: {name: string; how: string; detail: string; kind: 'twin' | 'restyle' | 'spread'}[]; source: string; durationS?: number};

export const MdlBrands: React.FC<{data: MdlBrandsData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const ats = [0.14, 0.44, 0.72];
  const colW = B.pt ? B.w : (B.w - 2 * 40) / 3;
  const colH = B.pt ? 330 : 660;
  const pos = (i: number) => (B.pt ? {x: B.x, y: B.y + 205 + i * 350} : {x: B.x + i * (colW + 40), y: B.y + 190});
  const vw = B.pt ? 330 : colW - 60;
  const vh = B.pt ? 260 : 300;

  const visual = (kind: string, at: number) => {
    const g = win(p, at, at + 0.06);
    if (kind === 'twin') {
      const fw = B.pt ? 120 : 150;
      const fh = B.pt ? 170 : 220;
      const perm = win(p, at + 0.08, at + 0.14);
      return (
        <div style={{position: 'relative', width: vw, height: vh, display: 'flex', alignItems: 'center', justifyContent: 'space-between'}}>
          <Figure w={fw} h={fh} garment={GARMENTS[0]} />
          <div style={{width: B.pt ? 56 : 64, height: B.pt ? 56 : 64, borderRadius: 999, backgroundColor: ACC, color: '#FFFFFF', fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 32 : 36, fontWeight: 700, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: perm, transform: `scale(${1.3 - 0.3 * perm})`}}>✓</div>
          <div style={{opacity: g, transform: `translateX(${-40 * (1 - g)}px)`}}><Figure w={fw} h={fh} garment={GARMENTS[0]} dashed /></div>
        </div>
      );
    }
    if (kind === 'restyle') {
      const cyc = win(p, at, at + 0.24);
      const idx = Math.min(3, Math.floor(cyc * 4));
      return (
        <div style={{width: vw, height: vh, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: B.pt ? 24 : 30}}>
          <Figure w={B.pt ? 150 : 170} h={B.pt ? 220 : 250} garment={GARMENTS[idx]} />
          <div style={{display: 'flex', flexDirection: 'column', gap: 14}}>
            {GARMENTS.map((c, k) => (
              <div key={k} style={{width: 44, height: 44, borderRadius: 999, backgroundColor: c, border: k === idx ? `4px solid ${INK}` : '4px solid transparent', boxSizing: 'border-box', opacity: g}} />
            ))}
          </div>
        </div>
      );
    }
    const cols = 4;
    const rows = 3;
    const tg = 10;
    const tw = Math.floor((Math.min(vw, B.pt ? 330 : 420) - (cols - 1) * tg) / cols);
    const th = Math.floor((vh - (rows - 1) * tg) / rows);
    const fill = win(p, at, at + 0.16);
    const shown = Math.round(fill * cols * rows);
    return (
      <div style={{width: vw, height: vh, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <div style={{display: 'grid', gridTemplateColumns: `repeat(${cols}, ${tw}px)`, gap: tg}}>
          {Array.from({length: cols * rows}).map((_, k) => {
            const synth = k < shown && k % 5 !== 3;
            return (
              <div key={k} style={{width: tw, height: th, borderRadius: 8, border: synth ? `2px dashed ${INK}` : `1px solid ${BORDER}`, boxSizing: 'border-box', backgroundColor: synth ? '#E3DCCD' : CARD, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: CLAUDE_FONT.ui, fontSize: 18, fontWeight: 700, color: MUTE}}>
                {synth ? 'AI' : ''}
              </div>
            );
          })}
        </div>
      </div>
    );
  };

  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      {data.brands.map((br, i) => {
        const P = pos(i);
        const at = ats[i] ?? 0.5;
        const on = win(p, Math.max(0.04, at - 0.06), at);
        return (
          <div key={i} style={{position: 'absolute', left: P.x, top: P.y, width: colW, height: colH, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 22, boxSizing: 'border-box', padding: B.pt ? '22px 26px' : '30px 30px', display: 'flex', flexDirection: B.pt ? 'row' : 'column', gap: B.pt ? 26 : 14, alignItems: B.pt ? 'center' : 'flex-start', opacity: 0.35 + 0.65 * on}}>
            {B.pt ? visual(br.kind, at) : null}
            <div style={{display: 'flex', flexDirection: 'column', gap: B.pt ? 10 : 12, flex: B.pt ? 1 : undefined}}>
              <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 56 : 64, lineHeight: 1, color: INK}}>{br.name}</div>
              {!B.pt ? <div style={{marginTop: 10}}>{visual(br.kind, at)}</div> : null}
              <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 38 : 42, lineHeight: 1.1, color: INK, marginTop: B.pt ? 0 : 10, opacity: win(p, at + 0.02, at + 0.08)}}>{br.how}</div>
              <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 27 : 28, lineHeight: 1.25, color: MUTE, opacity: win(p, at + 0.04, at + 0.1)}}>{br.detail}</div>
            </div>
          </div>
        );
      })}
      <Source B={B} source={data.source} opacity={win(p, 0.92, 0.96)} top={B.pt ? 1385 : undefined} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B05 — MdlDemand: flow real model → likeness, licensed → AI version. DISCLOSE stamps an
   "AI-generated" tag on the AI version; PAY (accent) flows back from the licence to the real
   model. No source prop — the agency point was supplied without a publisher.
   ═══════════════════════════════════════════════════════════════════════════ */
export type MdlDemandData = {slideMeta: string; title: string; model: string; likeness: string; twin: string; demands: {head: string; line: string; tag: string}[]; durationS?: number};

export const MdlDemand: React.FC<{data: MdlDemandData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const flow = win(p, 0.06, 0.16);
  const arrow = win(p, 0.1, 0.22);
  const d1 = win(p, 0.4, 0.46);
  const d2 = win(p, 0.7, 0.78);
  const fw = B.pt ? 250 : 300;
  const fh = B.pt ? 300 : 390;
  const top = B.y + (B.pt ? 200 : 190);
  const n1 = {x: B.pt ? B.x : B.x + 80, y: top};
  const n2 = {x: B.pt ? B.r - fw : B.r - 80 - fw, y: top};
  const ax0 = n1.x + fw + 24;
  const ax1 = n2.x - 24;
  const ay = top + fh * 0.42;
  const W = B.pt ? 1080 : 1920;
  const H = B.pt ? 1920 : 1080;
  const cardsTop = top + fh + (B.pt ? 80 : 84);
  const cards = B.pt
    ? [{x: B.x, y: cardsTop, w: B.w, h: 270}, {x: B.x, y: cardsTop + 300, w: B.w, h: 300}]
    : [{x: B.x, y: cardsTop, w: 834, h: 240}, {x: B.x + 894, y: cardsTop, w: 834, h: 240}];
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <marker id="mdlArrowInk" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill={INK} /></marker>
          <marker id="mdlArrowAcc" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill={ACC} /></marker>
        </defs>
        <line x1={ax0} y1={ay} x2={ax0 + (ax1 - ax0) * arrow} y2={ay} stroke={INK} strokeWidth={5} markerEnd={arrow > 0.95 ? 'url(#mdlArrowInk)' : undefined} />
        <line x1={ax1} y1={ay + (B.pt ? 110 : 120)} x2={ax1 - (ax1 - ax0) * d2} y2={ay + (B.pt ? 110 : 120)} stroke={ACC} strokeWidth={6} strokeDasharray="16 10" markerEnd={d2 > 0.95 ? 'url(#mdlArrowAcc)' : undefined} opacity={d2 > 0.01 ? 1 : 0} />
      </svg>
      <div style={{position: 'absolute', left: ax0, top: ay - (B.pt ? 96 : 70), width: ax1 - ax0, textAlign: 'center', fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 34 : 42, lineHeight: 1.1, color: INK, opacity: arrow}}>{data.likeness}</div>
      <div style={{position: 'absolute', left: ax0, top: ay + (B.pt ? 128 : 140), width: ax1 - ax0, textAlign: 'center', fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 30 : 34, fontWeight: 700, letterSpacing: '.12em', color: ACC, opacity: d2}}>{data.demands[1]?.tag.toUpperCase()}</div>
      {[{n: n1, label: data.model, dashed: false}, {n: n2, label: data.twin, dashed: true}].map((o, i) => (
        <div key={i} style={{position: 'absolute', left: o.n.x, top: o.n.y, width: fw, opacity: i === 0 ? flow : arrow}}>
          <Figure w={fw} h={fh} garment={GARMENTS[0]} dashed={o.dashed} />
          <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 34 : 38, color: INK, textAlign: 'center', marginTop: 10}}>{o.label}</div>
          {i === 1 ? (
            <div style={{position: 'absolute', left: 0, right: 0, top: 16, display: 'flex', justifyContent: 'center', opacity: d1, transform: `scale(${1.25 - 0.25 * d1})`}}>
              <Tag text={data.demands[0]?.tag ?? ''} dark size={B.pt ? 24 : 26} />
            </div>
          ) : null}
        </div>
      ))}
      {data.demands.map((dm, i) => {
        const C = cards[i];
        const g = i === 0 ? d1 : d2;
        const hot = i === 1;
        return (
          <div key={i} style={{position: 'absolute', left: C.x, top: C.y, width: C.w, height: C.h, backgroundColor: CARD, border: `${hot ? 3 : 1}px solid ${hot ? ACC : BORDER}`, borderRadius: 22, boxSizing: 'border-box', padding: B.pt ? '26px 32px' : '34px 40px', opacity: g, transform: `translateY(${20 * (1 - g)}px)`, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 14}}>
            <div style={{display: 'flex', alignItems: 'baseline', gap: 18}}>
              <span style={{fontFamily: CLAUDE_FONT.mono, fontSize: B.pt ? 34 : 38, color: MUTE}}>{i + 1}</span>
              <span style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 30 : 32, fontWeight: 700, letterSpacing: '.16em', color: hot ? ACC : INK}}>{dm.head.toUpperCase()}</span>
            </div>
            <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 46 : 50, lineHeight: 1.12, color: INK}}>{dm.line}</div>
          </div>
        );
      })}
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B06 — MdlLaw: two law cards (New York · Fashion Workers Act; EU · AI Act), each stamped as
   it is named — CONSENT (accent), DISCLOSE (ink).
   ═══════════════════════════════════════════════════════════════════════════ */
export type MdlLawData = {slideMeta: string; title: string; laws: {where: string; name: string; rule: string; stamp: string}[]; source: string; durationS?: number};

export const MdlLaw: React.FC<{data: MdlLawData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const ats = [0.2, 0.6];
  const cards = B.pt
    ? [{x: B.x, y: B.y + 210, w: B.w, h: 500}, {x: B.x, y: B.y + 740, w: B.w, h: 500}]
    : [{x: B.x, y: B.y + 200, w: 834, h: 640}, {x: B.x + 894, y: B.y + 200, w: 834, h: 640}];
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      {data.laws.map((lw, i) => {
        const C = cards[i];
        const at = ats[i] ?? 0.5;
        const g = win(p, Math.max(0.05, at - 0.12), at - 0.04);
        const st = win(p, at, at + 0.06);
        const hot = i === 0;
        return (
          <div key={i} style={{position: 'absolute', left: C.x, top: C.y, width: C.w, height: C.h, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 22, boxSizing: 'border-box', padding: B.pt ? '34px 36px' : '44px 48px', opacity: 0.3 + 0.7 * g}}>
            <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 28 : 30, fontWeight: 700, letterSpacing: '.16em', color: MUTE}}>{lw.where.toUpperCase()}</div>
            <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 68 : 72, lineHeight: 1.05, color: INK, marginTop: 16}}>{lw.name}</div>
            <div style={{width: 120, height: 4, backgroundColor: RULE, marginTop: B.pt ? 24 : 34, marginBottom: B.pt ? 24 : 34}} />
            <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 46 : 50, lineHeight: 1.15, color: INK, maxWidth: C.w - 96, opacity: win(p, at - 0.04, at + 0.02)}}>{lw.rule}</div>
            <div style={{position: 'absolute', right: B.pt ? 36 : 48, bottom: B.pt ? 34 : 48, opacity: st, transform: `scale(${1.4 - 0.4 * st}) rotate(-6deg)`, transformOrigin: 'right bottom'}}>
              <div style={{border: `5px solid ${hot ? ACC : INK}`, color: hot ? ACC : INK, borderRadius: 14, padding: B.pt ? '10px 24px' : '12px 28px', fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 38 : 44, fontWeight: 800, letterSpacing: '.16em'}}>{lw.stamp.toUpperCase()}</div>
            </div>
          </div>
        );
      })}
      <Source B={B} source={data.source} opacity={win(p, 0.88, 0.93)} top={B.pt ? 1370 : undefined} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B07 — MdlQuestion: a product card with a blank "Real or AI?" slot that stays empty —
   "Not disclosed"; the shopper's question sets large, accent on its hinge phrase.
   ═══════════════════════════════════════════════════════════════════════════ */
export type MdlQuestionData = {slideMeta: string; slot: string; empty: string; questionPre: string; questionHot: string; questionPost: string; durationS?: number};

export const MdlQuestion: React.FC<{data: MdlQuestionData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const card = win(p, 0.04, 0.12);
  const empty = win(p, 0.3, 0.36);
  const q = win(p, 0.5, 0.6);
  const C = B.pt ? {x: B.x + 103, y: B.y + 80, w: 700, h: 700, fh: 470} : {x: B.x, y: B.y + 90, w: 600, h: 860, fh: 560};
  const Q = B.pt ? {x: B.x, y: B.y + 830, w: B.w, fs: 66} : {x: B.x + 700, y: B.y + 230, w: B.w - 700, fs: 82};
  return (
    <Stage B={B}>
      <Eyebrow B={B} text={data.slideMeta} opacity={win(p, 0, 0.05)} />
      <div style={{position: 'absolute', left: C.x, top: C.y, width: C.w, height: C.h, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 24, boxSizing: 'border-box', padding: 26, opacity: card, transform: `translateY(${20 * (1 - card)}px)`}}>
        <Figure w={C.w - 52} h={C.fh} garment={GARMENTS[1]} />
        <div style={{display: 'flex', flexDirection: 'column', gap: 14, marginTop: 26}}>
          <div style={{width: '70%', height: 22, borderRadius: 11, backgroundColor: INK, opacity: 0.2}} />
          <div style={{width: '40%', height: 22, borderRadius: 11, backgroundColor: INK, opacity: 0.12}} />
        </div>
        <div style={{position: 'absolute', left: 26, right: 26, bottom: 26, height: B.pt ? 96 : 110, border: `3px dashed ${INK}`, borderRadius: 16, boxSizing: 'border-box', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 26px'}}>
          <span style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 30 : 32, fontWeight: 700, color: INK}}>{data.slot}</span>
          <span style={{fontFamily: CLAUDE_FONT.ui, fontStyle: 'italic', fontSize: B.pt ? 30 : 32, color: MUTE, opacity: empty}}>{data.empty}</span>
        </div>
      </div>
      <div style={{position: 'absolute', left: Q.x, top: Q.y + 24 * (1 - q), width: Q.w, fontFamily: CLAUDE_FONT.serif, fontSize: Q.fs, lineHeight: 1.14, color: INK, opacity: q}}>
        {data.questionPre} <span style={{color: ACC, fontStyle: 'italic'}}>{data.questionHot}</span> {data.questionPost}
      </div>
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B08 — MdlLimits: reported vs not reported (one publisher for the brand + law points);
   REQUIRED falsifier.
   ═══════════════════════════════════════════════════════════════════════════ */
export type MdlLimitsData = {slideMeta: string; title: string; knownHead: string; known: string[]; openHead: string; open: string[]; falsifier: string; source: string; durationS?: number};

export const MdlLimits: React.FC<{data: MdlLimitsData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const panels = B.pt
    ? [{x: B.x, y: B.y + 200, w: B.w, h: 560}, {x: B.x, y: B.y + 790, w: B.w, h: 250}]
    : [{x: B.x, y: B.y + 190, w: 1000, h: 540}, {x: B.x + 1060, y: B.y + 190, w: 668, h: 540}];
  const kStep = B.pt ? 116 : 108;
  const oStep = B.pt ? 76 : 130;
  const panel = (i: number, head: string, items: string[], ats: number[], step: number, filled: boolean) => {
    const P = panels[i];
    return (
      <div style={{position: 'absolute', left: P.x, top: P.y, width: P.w, height: P.h, backgroundColor: filled ? CARD : 'transparent', border: filled ? `1px solid ${BORDER}` : `2px dashed ${RULE}`, borderRadius: 22, boxSizing: 'border-box', padding: B.pt ? '26px 30px' : '34px 40px', opacity: win(p, ats[0] - 0.04, ats[0])}}>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: 26, fontWeight: 700, letterSpacing: '.16em', color: MUTE, marginBottom: B.pt ? 14 : 20}}>{head.toUpperCase()}</div>
        {items.map((t, k) => (
          <div key={k} style={{minHeight: step, display: 'flex', alignItems: 'center', gap: 20, opacity: win(p, ats[k] ?? 0.5, (ats[k] ?? 0.5) + 0.05)}}>
            <div style={{width: 32, height: 32, borderRadius: 8, flexShrink: 0, backgroundColor: filled ? INK : 'transparent', border: filled ? 'none' : `2px dashed ${INK}`, boxSizing: 'border-box', color: CARD, fontFamily: CLAUDE_FONT.ui, fontSize: 20, fontWeight: 700, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{filled ? '✓' : ''}</div>
            <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 38 : 40, lineHeight: 1.12, color: INK}}>{t}</div>
          </div>
        ))}
      </div>
    );
  };
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      {panel(0, data.knownHead, data.known, [0.06, 0.14, 0.22, 0.3], kStep, true)}
      {panel(1, data.openHead, data.open, [0.4, 0.5], oStep, false)}
      <div style={{position: 'absolute', left: B.x, top: B.pt ? 1180 : SAFE.b - 200, width: B.w - (B.pt ? 0 : 220), fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: B.pt ? 46 : 52, lineHeight: 1.15, color: ACC, opacity: win(p, 0.7, 0.76)}}>{data.falsifier}</div>
      <Source B={B} source={data.source} opacity={win(p, 0.8, 0.86)} />
    </Stage>
  );
};
