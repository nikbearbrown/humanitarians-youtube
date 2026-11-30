/**
 * AdInTheAnswer.tsx — reel-local scenes for `yatra-the-ad-in-the-answer`
 * ("The Ad in the Answer." — Google is expanding ads inside AI Overviews and AI Mode,
 * internationally for the first time; AI Overviews already appear in 86.7% of
 * business-intent Google searches).
 *
 * ── WHY THESE ARE NEW COMPONENTS ─────────────────────────────────────────────
 * The human asked for a new video, not a variation. "Be the Sentence." (Geo*) used the
 * same 86.7% figure and "Ads in the Picture." (Adp*) covered ChatGPT ads; neither family
 * is reused. Shapes come from this reel's argument: a SPONSORED stamp landing on "the
 * answer", an AI Overview block shoving links down beside an 86.7% meter, a sponsored
 * card sliding INTO an AI answer while the page's old ad slots dim, two surfaces feeding
 * rings that ripple outward, an earned door joined by a paid door, a price tag that reads
 * "$ ?", and a know / don't-know ledger where every known item carries its own source.
 *
 * ── ONE COMPONENT, BOTH ASPECTS ──────────────────────────────────────────────
 * Each scene reads the composition size and lays out for 16:9 or 9:16 (re-banded, never
 * scaled). Portrait keeps content above y≈1440 and left of x≈960; the bug moves
 * lower-left. Registered as `AnsX` (1920×1080) and `AnsX916` (1080×1920); length is a
 * PROP — calculateMetadata reads data.durationS (the MEASURED Kokoro length).
 *
 * ── THE SOURCING CONSTRAINT, ENFORCED BY THE TYPES ───────────────────────────
 * Two supplied points, from two different publishers, months apart. So:
 *   · AnsReach REQUIRES `source`; `value` prints verbatim ("86.7%"), `fill` only draws.
 *     The meter's remainder has NO number prop — 13.3% was never published as a figure.
 *   · AnsLimits' known items each REQUIRE their own `src` — there is no shared source
 *     field, so the Peec AI figure and the Read About AI report can't read as one study.
 *   · AnsInside REQUIRES `stamp` (it is a sketch, not a screenshot) and has no brand prop.
 *   · AnsSpread draws rings, not countries; REQUIRED `marksNote` says markets aren't named.
 *   · AnsPrice has NO price prop at all. The cost was not reported, so "$ ?" is fixed.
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
  <div style={{position: 'absolute', left: B.x, top: top ?? (B.pt ? 1340 : SAFE.b - 96), width: B.w - (B.pt ? 0 : 220), fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 27 : 25, lineHeight: 1.3, color: MUTE, opacity}}>
    Source: {source}
  </div>
);

const Note: React.FC<{B: Box; text: string; opacity: number; top?: number}> = ({B, text, opacity, top}) => (
  <div style={{position: 'absolute', left: B.x, top: top ?? (B.pt ? 1352 : SAFE.b - 62), width: B.w - (B.pt ? 0 : 220), fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: 42, color: INK, opacity, lineHeight: 1.2}}>
    {text}
  </div>
);

const Chip: React.FC<{text: string; hot?: boolean; size?: number}> = ({text, hot, size = 22}) => (
  <span style={{fontFamily: CLAUDE_FONT.ui, fontSize: size, fontWeight: 600, letterSpacing: '.16em', textTransform: 'uppercase', color: hot ? ACC : MUTE, border: `${hot ? 2 : 1}px solid ${hot ? ACC : RULE}`, padding: '8px 16px', display: 'inline-block', whiteSpace: 'nowrap', backgroundColor: hot ? '#FFFFFF' : 'transparent'}}>
    {text}
  </span>
);

const Bar: React.FC<{w: number | string; h?: number; o?: number}> = ({w, h = 16, o = 0.16}) => (
  <div style={{width: w, height: h, borderRadius: h / 2, backgroundColor: INK, opacity: o}} />
);

/** Search bar wireframe with a query typed in. */
const SearchBar: React.FC<{query: string; size: number; opacity: number}> = ({query, size, opacity}) => (
  <div style={{display: 'flex', alignItems: 'center', gap: 18, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 999, padding: `${size * 0.45}px ${size * 0.9}px`, opacity}}>
    <div style={{width: size * 0.7, height: size * 0.7, borderRadius: '50%', border: `3px solid ${MUTE}`, boxSizing: 'border-box', flexShrink: 0}} />
    <span style={{fontFamily: CLAUDE_FONT.ui, fontSize: size, color: INK, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis'}}>{query}</span>
  </div>
);

/* ═══════════════════════════════════════════════════════════════════════════
   B01 — AnsBluf: "The answer" sets large; a SPONSORED stamp drops onto it on the spoken
   contrast; three numbered lines land in narration order (line `hot` in the accent).
   ═══════════════════════════════════════════════════════════════════════════ */
export type AnsBlufData = {slideMeta: string; word: string; stamp: string; lines: string[]; hot: number};

export const AnsBluf: React.FC<{data: AnsBlufData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const ats = [0.14, 0.4, 0.72];
  const st = win(p, 0.4, 0.46);
  const linesTop = B.pt ? B.y + 500 : B.y + 400;
  const step = B.pt ? 270 : 210;
  return (
    <Stage B={B}>
      <Eyebrow B={B} text={data.slideMeta} opacity={win(p, 0, 0.05)} />
      <div style={{position: 'absolute', left: B.x, top: B.y + (B.pt ? 70 : 60), display: 'flex', flexDirection: B.pt ? 'column' : 'row', alignItems: B.pt ? 'flex-start' : 'center', gap: B.pt ? 30 : 56}}>
        <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 140 : 160, lineHeight: 1.05, color: INK, opacity: win(p, 0.02, 0.09)}}>{data.word}</span>
        <span style={{display: 'inline-block', fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 46 : 52, fontWeight: 700, letterSpacing: '.2em', textTransform: 'uppercase', color: ACC, border: `5px solid ${ACC}`, borderRadius: 8, padding: '12px 28px', backgroundColor: '#FFFFFF', opacity: st, transform: `rotate(-5deg) scale(${1.5 - 0.5 * st})`, transformOrigin: 'left center'}}>
          {data.stamp}
        </span>
      </div>
      <div style={{position: 'absolute', left: B.x, top: linesTop - 56, width: B.w, height: 2, backgroundColor: RULE, opacity: win(p, 0.1, 0.16)}} />
      {data.lines.map((ln, i) => {
        const at = ats[i] ?? 0.2 + i * 0.2;
        const g = win(p, at, at + 0.07);
        const hot = i === data.hot;
        return (
          <div key={i} style={{position: 'absolute', left: B.x, top: linesTop + i * step + 20 * (1 - g), width: B.w, display: 'flex', gap: B.pt ? 26 : 40, alignItems: 'baseline', opacity: g}}>
            <div style={{width: B.pt ? 44 : 56, flexShrink: 0, fontFamily: CLAUDE_FONT.mono, fontSize: B.pt ? 40 : 44, color: hot ? ACC : MUTE}}>{i + 1}</div>
            <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 64 : 80, lineHeight: 1.1, color: hot ? ACC : INK}}>{ln}</div>
          </div>
        );
      })}
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B02 — AnsReach: a results page; the AI Overview block slides in at the top and shoves
   the link rows down. Beside it a meter fills to `fill` with `value` printed verbatim.
   The remainder carries no number (REQUIRED source; illustrative-query note).
   ═══════════════════════════════════════════════════════════════════════════ */
export type AnsReachData = {slideMeta: string; title: string; query: string; overview: string; value: string; fill: number; label: string; rest: string; note: string; source: string};

export const AnsReach: React.FC<{data: AnsReachData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const ov = win(p, 0.16, 0.26);
  const meter = win(p, 0.3, 0.44);
  const pg = B.pt ? {x: B.x, y: B.y + 220, w: B.w, h: 560} : {x: B.x, y: B.y + 190, w: 760, h: 630};
  const col = B.pt ? {x: B.x, y: pg.y + pg.h + 50, w: B.w} : {x: B.x + 860, y: B.y + 230, w: B.w - 860};
  const ovH = B.pt ? 190 : 250;
  const rowStep = B.pt ? 62 : 84;
  const pad = B.pt ? 30 : 36;
  const trackH = B.pt ? 40 : 48;
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={{position: 'absolute', left: pg.x, top: pg.y, width: pg.w, height: pg.h, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 20, boxSizing: 'border-box', overflow: 'hidden', opacity: win(p, 0.02, 0.1)}}>
        <div style={{position: 'absolute', left: pad, top: pad, width: pg.w - 2 * pad}}>
          <SearchBar query={data.query} size={B.pt ? 30 : 32} opacity={1} />
        </div>
        <div style={{position: 'absolute', left: pad, top: pad + (B.pt ? 110 : 120), width: pg.w - 2 * pad, height: ovH * ov, overflow: 'hidden', borderRadius: 14, backgroundColor: '#F4F1EA', border: ov > 0.02 ? `1px solid ${BORDER}` : 'none', boxSizing: 'border-box'}}>
          <div style={{padding: B.pt ? '18px 24px' : '24px 28px', display: 'flex', flexDirection: 'column', gap: B.pt ? 16 : 22}}>
            <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 26 : 28, fontWeight: 600, color: INK}}>✦ {data.overview}</div>
            <Bar w="92%" /><Bar w="84%" /><Bar w="70%" />
          </div>
        </div>
        {[0, 1, 2, 3, 4, 5].map((i) => (
          <div key={i} style={{position: 'absolute', left: pad, top: pad + (B.pt ? 130 : 140) + ov * (ovH + 20) + i * rowStep, width: pg.w - 2 * pad, display: 'flex', flexDirection: 'column', gap: 10}}>
            <Bar w={`${46 + ((i * 17) % 30)}%`} h={B.pt ? 16 : 18} o={0.42} />
            <Bar w={`${70 + ((i * 11) % 22)}%`} h={B.pt ? 12 : 13} o={0.14} />
          </div>
        ))}
      </div>
      <div style={{position: 'absolute', left: col.x, top: col.y, width: col.w}}>
        <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 140 : 190, lineHeight: 1, color: ACC, opacity: win(p, 0.36, 0.42)}}>{data.value}</div>
        <div style={{position: 'relative', marginTop: B.pt ? 22 : 34, width: col.w, height: trackH, borderRadius: trackH / 2, border: `2px dashed ${RULE}`, boxSizing: 'border-box', opacity: win(p, 0.28, 0.32)}}>
          <div style={{position: 'absolute', left: -2, top: -2, height: trackH, width: `calc(${(data.fill * meter).toFixed(2)}% + 2px)`, borderRadius: trackH / 2, backgroundColor: ACC}} />
          <div style={{position: 'absolute', right: 0, top: trackH + 10, fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 24 : 24, color: MUTE, opacity: win(p, 0.44, 0.5)}}>{data.rest}</div>
        </div>
        <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 46 : 56, lineHeight: 1.14, color: INK, marginTop: B.pt ? 50 : 66, opacity: win(p, 0.56, 0.63)}}>{data.label}</div>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontStyle: 'italic', fontSize: B.pt ? 26 : 26, color: MUTE, marginTop: B.pt ? 18 : 28, opacity: win(p, 0.7, 0.76)}}>{data.note}</div>
      </div>
      <Source B={B} source={data.source} opacity={win(p, 0.78, 0.85)} top={B.pt ? 1350 : SAFE.b - 96} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B04 — AnsInside: an AI Overview answer with a cited line; a SPONSORED card slides INTO
   the answer between its lines; the old ad slots around the page dim. REQUIRED stamp
   (sketch, not a real screen) + source. No brand prop exists.
   ═══════════════════════════════════════════════════════════════════════════ */
export type AnsInsideData = {slideMeta: string; title: string; query: string; overview: string; citedLabel: string; adLabel: string; adLine: string; stamp: string; source: string};

export const AnsInside: React.FC<{data: AnsInsideData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const open = win(p, 0.04, 0.12);
  const l1 = win(p, 0.12, 0.18);
  const l2 = win(p, 0.16, 0.22);
  const cite = win(p, 0.22, 0.28);
  const ad = win(p, 0.38, 0.48);
  const dim = win(p, 0.6, 0.68);
  const card = B.pt ? {x: B.x, y: B.y + 330, w: B.w, h: 600} : {x: B.x, y: B.y + 270, w: 1300, h: 520};
  const pad = B.pt ? 32 : 40;
  const rowH = B.pt ? 64 : 62;
  const adH = (B.pt ? 210 : 170) * ad;
  const lineTop = card.y + pad + (B.pt ? 76 : 70);
  const rowY = (i: number) => lineTop + i * rowH + (i >= 2 ? adH + (ad > 0 ? 18 * ad : 0) : 0);
  const widths = ['94%', '86%', '90%', '72%'];
  const oldAds = B.pt
    ? [{x: B.x, y: card.y + card.h + 30, w: 440, h: 100}, {x: B.x + 466, y: card.y + card.h + 30, w: 440, h: 100}]
    : [{x: B.x + 1340, y: card.y, w: 388, h: 240}, {x: B.x + 1340, y: card.y + 280, w: 388, h: 240}];
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={{position: 'absolute', left: card.x, top: B.y + (B.pt ? 200 : 170), width: B.pt ? B.w : 1300, opacity: win(p, 0.02, 0.08)}}>
        <SearchBar query={data.query} size={B.pt ? 30 : 30} opacity={1} />
      </div>
      <div style={{position: 'absolute', left: card.x, top: card.y, width: card.w, height: card.h, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 20, boxSizing: 'border-box', opacity: open, transform: `translateY(${16 * (1 - open)}px)`}}>
        <div style={{position: 'absolute', left: pad, top: pad, fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 28 : 30, fontWeight: 600, color: INK}}>✦ {data.overview}</div>
      </div>
      {widths.map((w, i) => {
        const g = i === 0 ? l1 : i === 1 ? l2 : win(p, 0.18 + i * 0.03, 0.24 + i * 0.03);
        return (
          <div key={i} style={{position: 'absolute', left: card.x + pad, top: rowY(i), width: card.w - 2 * pad, display: 'flex', alignItems: 'center', gap: 18, opacity: g}}>
            <div style={{flex: 1}}><Bar w={w} h={B.pt ? 20 : 20} o={0.2} /></div>
            {i === 1 && <div style={{opacity: cite}}><Chip text={data.citedLabel} size={B.pt ? 20 : 20} /></div>}
          </div>
        );
      })}
      <div style={{position: 'absolute', left: card.x + pad, top: lineTop + 2 * rowH, width: card.w - 2 * pad, height: adH, overflow: 'hidden'}}>
        <div style={{height: B.pt ? 210 : 170, border: `3px solid ${ACC}`, borderRadius: 14, boxSizing: 'border-box', backgroundColor: '#FFFFFF', padding: B.pt ? '22px 26px' : '20px 28px', display: 'flex', flexDirection: 'column', gap: B.pt ? 16 : 14, transform: `translateX(${(1 - ad) * 80}px)`}}>
          <div><Chip text={data.adLabel} hot size={B.pt ? 22 : 22} /></div>
          <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 42 : 44, color: INK, lineHeight: 1.1}}>{data.adLine}</div>
        </div>
      </div>
      {oldAds.map((a, i) => (
        <div key={i} style={{position: 'absolute', left: a.x, top: a.y, width: a.w, height: a.h, border: `2px dashed ${MUTE}`, borderRadius: 14, boxSizing: 'border-box', display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: win(p, 0.06, 0.12) * (1 - 0.65 * dim)}}>
          <span style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 24 : 24, fontWeight: 600, letterSpacing: '.16em', color: MUTE}}>AD · AROUND THE PAGE</span>
        </div>
      ))}
      <div style={{position: 'absolute', left: B.x, top: B.pt ? 1200 : SAFE.b - 136, width: B.w - (B.pt ? 0 : 220), fontFamily: CLAUDE_FONT.ui, fontStyle: 'italic', fontSize: B.pt ? 27 : 26, lineHeight: 1.3, color: MUTE, opacity: win(p, 0.76, 0.82)}}>{data.stamp}</div>
      <Source B={B} source={data.source} opacity={win(p, 0.8, 0.86)} top={B.pt ? 1320 : SAFE.b - 90} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B05 — AnsSpread: two surface chips feed a centre node; accent rings ripple outward —
   "internationally, for the first time". Rings, never countries (REQUIRED marksNote).
   ═══════════════════════════════════════════════════════════════════════════ */
export type AnsSpreadData = {slideMeta: string; title: string; surfaces: string[]; center: string; ring: string; marksNote: string; source: string};

export const AnsSpread: React.FC<{data: AnsSpreadData}> = ({data}) => {
  const p = useP();
  const frame = useCurrentFrame();
  const B = useBox();
  const ats = [0.06, 0.24];
  const node = win(p, 0.38, 0.46);
  const ringG = win(p, 0.56, 0.64);
  const cx = B.pt ? B.x + B.w / 2 : 1150;
  const cy = B.pt ? 940 : 590;
  const r0 = B.pt ? 110 : 120;
  const rMax = B.pt ? 260 : 330;
  const chips = B.pt
    ? data.surfaces.map((_, i) => ({x: B.x + i * 476, y: B.y + 300, w: 430, h: 110}))
    : data.surfaces.map((_, i) => ({x: B.x, y: 420 + i * 160, w: 400, h: 110}));
  const W = B.pt ? 1080 : 1920;
  const H = B.pt ? 1920 : 1080;
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        {chips.map((c, i) => {
          const g = win(p, 0.38, 0.46);
          const x1 = B.pt ? c.x + c.w / 2 : c.x + c.w;
          const y1 = B.pt ? c.y + c.h : c.y + c.h / 2;
          return <line key={i} x1={x1} y1={y1} x2={x1 + (cx - x1) * g} y2={y1 + (cy - y1) * g} stroke={RULE} strokeWidth={4} />;
        })}
        {[0, 1, 2].map((k) => {
          const ph = ((frame / 60 + k / 3) % 1);
          const r = r0 + (rMax - r0) * ph;
          return <circle key={k} cx={cx} cy={cy} r={r} fill="none" stroke={ACC} strokeWidth={5} opacity={ringG * (1 - ph) * 0.9} />;
        })}
      </svg>
      {chips.map((c, i) => (
        <div key={i} style={{position: 'absolute', left: c.x, top: c.y, width: c.w, height: c.h, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: c.h / 2, boxSizing: 'border-box', display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: win(p, ats[i] ?? 0.1, (ats[i] ?? 0.1) + 0.06)}}>
          <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 48 : 50, color: INK}}>{data.surfaces[i]}</span>
        </div>
      ))}
      <div style={{position: 'absolute', left: cx - r0, top: cy - r0, width: 2 * r0, height: 2 * r0, borderRadius: r0, backgroundColor: INK, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: 20, boxSizing: 'border-box', opacity: node, transform: `scale(${0.85 + 0.15 * node})`}}>
        <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 36 : 38, lineHeight: 1.1, color: STAGE}}>{data.center}</span>
      </div>
      <div style={{position: 'absolute', left: B.pt ? B.x : 1530, top: B.pt ? cy + rMax + 30 : cy - 110, width: B.pt ? B.w : B.r - 1530, fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: B.pt ? 50 : 46, lineHeight: 1.15, color: ACC, opacity: win(p, 0.6, 0.68)}}>{data.ring}</div>
      <div style={{position: 'absolute', left: B.x, top: B.pt ? 1300 : SAFE.b - 136, width: B.pt ? B.w : 1000, fontFamily: CLAUDE_FONT.ui, fontStyle: 'italic', fontSize: B.pt ? 27 : 26, color: MUTE, opacity: win(p, 0.78, 0.84)}}>{data.marksNote}</div>
      <Source B={B} source={data.source} opacity={win(p, 0.8, 0.86)} top={B.pt ? 1350 : SAFE.b - 90} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B06 — AnsTwoWays: "Before: one way in" — the EARNED door; on "Now there are two" the
   PAID door opens beside it in the accent; each door's need sets beneath it.
   ═══════════════════════════════════════════════════════════════════════════ */
export type AnsWay = {tag: string; line: string; needs: string};
export type AnsTwoWaysData = {slideMeta: string; title: string; earned: AnsWay; paid: AnsWay; before: string; after: string};

const Door: React.FC<{w: number; h: number; hot?: boolean; open: number}> = ({w, h, hot, open}) => (
  <div style={{width: w, height: h, border: `4px solid ${hot ? ACC : INK}`, borderRadius: '12px 12px 0 0', boxSizing: 'border-box', position: 'relative', overflow: 'hidden', backgroundColor: STAGE}}>
    <div style={{position: 'absolute', left: 0, top: 0, width: w - 8, height: h - 4, backgroundColor: hot ? '#F6DCD0' : '#E7E3D8', transformOrigin: 'left center', transform: `scaleX(${1 - 0.55 * open})`}} />
    <div style={{position: 'absolute', right: 14 + (w - 30) * 0.55 * open, top: h / 2, width: 12, height: 12, borderRadius: 6, backgroundColor: hot ? ACC : INK}} />
  </div>
);

export const AnsTwoWays: React.FC<{data: AnsTwoWaysData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const e = win(p, 0.06, 0.14);
  const pd = win(p, 0.4, 0.5);
  const needs = win(p, 0.64, 0.72);
  const swap = win(p, 0.38, 0.44);
  const cards = B.pt
    ? [{x: B.x, y: B.y + 330, w: B.w, h: 440}, {x: B.x, y: B.y + 810, w: B.w, h: 440}]
    : [{x: B.x, y: B.y + 300, w: 820, h: 560}, {x: B.x + 908, y: B.y + 300, w: 820, h: 560}];
  const ways = [data.earned, data.paid];
  const doorW = B.pt ? 170 : 200;
  const doorH = B.pt ? 260 : 320;
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={{position: 'absolute', left: B.x, top: B.y + (B.pt ? 230 : 196), fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 32 : 34, fontWeight: 600, color: MUTE}}>
        <span style={{opacity: 1 - swap, position: 'absolute', whiteSpace: 'nowrap'}}>{data.before}</span>
        <span style={{opacity: swap, position: 'absolute', whiteSpace: 'nowrap', color: INK}}>{data.after}</span>
      </div>
      {ways.map((wy, i) => {
        const g = i === 0 ? e : pd;
        const hot = i === 1;
        const c = cards[i];
        return (
          <div key={i} style={{position: 'absolute', left: c.x, top: c.y + 18 * (1 - g), width: c.w, height: c.h, backgroundColor: CARD, border: `${hot ? 3 : 1}px solid ${hot ? ACC : BORDER}`, borderRadius: 20, boxSizing: 'border-box', padding: B.pt ? 34 : 44, display: 'flex', flexDirection: B.pt ? 'row' : 'column', gap: B.pt ? 40 : 30, alignItems: B.pt ? 'center' : 'flex-start', opacity: g}}>
            <Door w={doorW} h={doorH} hot={hot} open={g} />
            <div style={{display: 'flex', flexDirection: 'column', gap: B.pt ? 16 : 18}}>
              <div><Chip text={wy.tag} hot={hot} size={B.pt ? 24 : 26} /></div>
              <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 52 : 60, lineHeight: 1.1, color: hot ? ACC : INK}}>{wy.line}</div>
              <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 30 : 34, color: MUTE, opacity: needs}}>{wy.needs}</div>
            </div>
          </div>
        );
      })}
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B07 — AnsPrice: a price tag swings in on a string; it reads "$ ?" — there is NO price
   prop, because the cost was not reported; a NOT REPORTED stamp sets beneath.
   ═══════════════════════════════════════════════════════════════════════════ */
export type AnsPriceData = {slideMeta: string; title: string; tag: string; unknown: string; closer: string};

export const AnsPrice: React.FC<{data: AnsPriceData}> = ({data}) => {
  const p = useP();
  const frame = useCurrentFrame();
  const B = useBox();
  const inG = win(p, 0.04, 0.14);
  const q = win(p, 0.28, 0.36);
  const stamp = win(p, 0.54, 0.6);
  const swing = 7 * Math.exp(-frame / 70) * Math.sin(frame / 9);
  const tw = B.pt ? 760 : 720;
  const th = B.pt ? 480 : 380;
  const cx = B.pt ? B.x + B.w / 2 : 960;
  const pin = B.pt ? B.y + 230 : B.y + 170;
  const tagTop = pin + (B.pt ? 110 : 90);
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={{position: 'absolute', left: cx - tw / 2, top: pin, width: tw, height: (tagTop - pin) + th, transformOrigin: `${tw / 2}px 0px`, transform: `rotate(${swing}deg) translateY(${-40 * (1 - inG)}px)`, opacity: inG}}>
        <svg width={tw} height={tagTop - pin + 30} style={{position: 'absolute', left: 0, top: 0}}>
          <line x1={tw / 2} y1={0} x2={tw / 2} y2={tagTop - pin + 24} stroke={INK} strokeWidth={3} />
          <circle cx={tw / 2} cy={4} r={8} fill={INK} />
        </svg>
        <div style={{position: 'absolute', left: 0, top: tagTop - pin, width: tw, height: th, backgroundColor: CARD, border: `4px dashed ${q > 0.05 ? ACC : BORDER}`, borderRadius: 28, boxSizing: 'border-box', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 10, paddingTop: 50}}>
          <div style={{position: 'absolute', left: tw / 2 - 18, top: 20, width: 36, height: 36, borderRadius: 18, border: `3px solid ${INK}`, boxSizing: 'border-box'}} />
          <Chip text={data.tag} size={B.pt ? 26 : 26} />
          <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 240 : 210, lineHeight: 1, color: ACC, opacity: q}}>$ ?</div>
        </div>
      </div>
      <div style={{position: 'absolute', left: cx - 300, top: tagTop + th + (B.pt ? 60 : 36), width: 600, display: 'flex', justifyContent: 'center', opacity: stamp, transform: `scale(${1.3 - 0.3 * stamp})`}}>
        <span style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 34 : 32, fontWeight: 700, letterSpacing: '.2em', textTransform: 'uppercase', color: INK, border: `3px solid ${INK}`, borderRadius: 6, padding: '10px 24px'}}>{data.unknown}</span>
      </div>
      <Note B={B} text={data.closer} opacity={win(p, 0.84, 0.9)} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B08 — AnsLimits: what we know (EACH item REQUIRES its own source — two publishers,
   never merged) vs what we don't know yet; REQUIRED falsifier.
   ═══════════════════════════════════════════════════════════════════════════ */
export type AnsKnown = {text: string; src: string};
export type AnsLimitsData = {slideMeta: string; title: string; found: {heading: string; items: AnsKnown[]}; notFound: {heading: string; items: string[]}; falsifier: string};

export const AnsLimits: React.FC<{data: AnsLimitsData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const colW = B.pt ? B.w : 860;
  const firstY = B.y + (B.pt ? 220 : 240);
  const knownStep = B.pt ? 108 : 118;
  const unkStep = B.pt ? 64 : 82;
  const unkX = B.pt ? B.x : B.x + 960;
  const unkY = B.pt ? firstY + 90 + data.found.items.length * knownStep + 30 : firstY;
  const dot = (filled: boolean) => filled
    ? <div style={{width: 20, height: 20, borderRadius: 10, backgroundColor: INK, flexShrink: 0, marginTop: 10}} />
    : <div style={{width: 20, height: 20, borderRadius: 10, border: `2px solid ${INK}`, boxSizing: 'border-box', flexShrink: 0}} />;
  const headStyle = (x: number, y: number, w: number): React.CSSProperties => ({position: 'absolute', left: x, top: y, width: w, fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 46 : 50, color: INK, opacity: win(p, 0.05, 0.11), borderBottom: `1px solid ${RULE}`, paddingBottom: 10});
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={headStyle(B.x, firstY, colW)}>{data.found.heading}</div>
      {data.found.items.map((it, i) => {
        const at = 0.12 + i * 0.09;
        return (
          <div key={i} style={{position: 'absolute', left: B.x, top: firstY + (B.pt ? 88 : 100) + i * knownStep, width: colW, display: 'flex', alignItems: 'flex-start', gap: 20, opacity: win(p, at, at + 0.06)}}>
            {dot(true)}
            <div>
              <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 33 : 36, lineHeight: 1.2, color: INK}}>{it.text}</div>
              <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 24 : 24, color: MUTE, marginTop: 6}}>{it.src}</div>
            </div>
          </div>
        );
      })}
      <div style={headStyle(unkX, unkY, colW - (B.pt ? 0 : 100))}>{data.notFound.heading}</div>
      {data.notFound.items.map((it, i) => {
        const at = 0.5 + i * 0.07;
        return (
          <div key={i} style={{position: 'absolute', left: unkX, top: unkY + (B.pt ? 88 : 104) + i * unkStep, width: colW - (B.pt ? 0 : 100), display: 'flex', alignItems: 'center', gap: 20, opacity: win(p, at, at + 0.06)}}>
            {dot(false)}
            <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 33 : 36, lineHeight: 1.2, color: INK}}>{it}</div>
          </div>
        );
      })}
      <div style={{position: 'absolute', left: B.x, top: B.pt ? 1300 : SAFE.b - 150, width: B.w - (B.pt ? 0 : 220), fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: B.pt ? 44 : 50, lineHeight: 1.2, color: ACC, opacity: win(p, 0.84, 0.9)}}>{data.falsifier}</div>
    </Stage>
  );
};
