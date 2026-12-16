/**
 * TwinNeverMeet.tsx — reel-local scenes for `yatra-the-twin-youll-never-meet`
 * ("The Twin You'll Never Meet." — Spotify Wrapped 2026's Audio Twin as a marketing lesson:
 * turn customer data into a story people want to tell about themselves).
 *
 * ── WHY THESE ARE NEW COMPONENTS ─────────────────────────────────────────────
 * The human asked for a new video, not a variation. No earlier @Yatra family is reused.
 * Shapes come from this reel's argument: "Your data" struck through into "Your story", a
 * launch date that floods a feed while a fan-built site climbs a most-read list, two
 * listeners joined across the world by taste with both names locked, a four-stage pipe
 * from raw streams to a post, a locked "?" that pulls public asks toward it, a big circle
 * shrinking to a small-brand circle, and a know / don't-know ledger with one source per row.
 *
 * ── ONE COMPONENT, BOTH ASPECTS ──────────────────────────────────────────────
 * Each scene reads the composition size and lays out for 16:9 or 9:16 (re-banded, never
 * scaled). Portrait keeps content above y≈1440 and inside x≤960; the bug moves lower-left.
 * Registered as `TwnX` (1920×1080) and `TwnX916` (1080×1920); length is a PROP —
 * calculateMetadata reads data.durationS (the MEASURED Kokoro length).
 *
 * ── THE SOURCING CONSTRAINT, ENFORCED BY THE TYPES ───────────────────────────
 * Four supplied points, three publishers, no numbers beyond the launch date. So:
 *   · There is NO numeric prop anywhere except the date string, printed verbatim.
 *   · TwnLaunch's list has NO rank prop — the site's position was not reported.
 *   · TwnMatch shows WHICH fields a twin card carries, never values (no invented city/age).
 *   · TwnMystery's posts are wireframes with REQUIRED `note`; no names, no real posts.
 *   · TwnLimits' known items each REQUIRE their own `src`.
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
const TINT = '#F6DCD0';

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
  <div style={{position: 'absolute', left: B.x, top: top ?? (B.pt ? 1350 : SAFE.b - 90), width: B.w - (B.pt ? 0 : 220), fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 27 : 25, lineHeight: 1.3, color: MUTE, opacity}}>
    Source: {source}
  </div>
);

const Aside: React.FC<{B: Box; text: string; opacity: number; top?: number}> = ({B, text, opacity, top}) => (
  <div style={{position: 'absolute', left: B.x, top: top ?? (B.pt ? 1300 : SAFE.b - 132), width: B.w - (B.pt ? 0 : 220), fontFamily: CLAUDE_FONT.ui, fontStyle: 'italic', fontSize: B.pt ? 27 : 26, lineHeight: 1.3, color: MUTE, opacity}}>
    {text}
  </div>
);

const Chip: React.FC<{text: string; hot?: boolean; size?: number}> = ({text, hot, size = 22}) => (
  <span style={{fontFamily: CLAUDE_FONT.ui, fontSize: size, fontWeight: 600, letterSpacing: '.14em', textTransform: 'uppercase', color: hot ? ACC : MUTE, border: `${hot ? 2 : 1}px solid ${hot ? ACC : RULE}`, padding: '8px 16px', display: 'inline-block', whiteSpace: 'nowrap', backgroundColor: hot ? '#FFFFFF' : 'transparent'}}>
    {text}
  </span>
);

const Bar: React.FC<{w: number | string; h?: number; o?: number; c?: string}> = ({w, h = 16, o = 0.16, c = INK}) => (
  <div style={{width: w, height: h, borderRadius: h / 2, backgroundColor: c, opacity: o, flexShrink: 0}} />
);

/** A padlock drawn in CSS — body + shackle. */
const Lock: React.FC<{s: number; color?: string}> = ({s, color = ACC}) => (
  <div style={{position: 'relative', width: s, height: s * 1.15, flexShrink: 0}}>
    <div style={{position: 'absolute', left: s * 0.2, top: 0, width: s * 0.6, height: s * 0.6, borderRadius: `${s * 0.3}px ${s * 0.3}px 0 0`, border: `${Math.max(3, s * 0.12)}px solid ${color}`, borderBottom: 'none', boxSizing: 'border-box'}} />
    <div style={{position: 'absolute', left: 0, top: s * 0.48, width: s, height: s * 0.67, borderRadius: s * 0.12, backgroundColor: color}} />
  </div>
);

/** A listener: head + shoulders silhouette in a ring. */
const Listener: React.FC<{d: number; hot?: boolean}> = ({d, hot}) => (
  <div style={{position: 'relative', width: d, height: d, borderRadius: d / 2, backgroundColor: CARD, border: `4px solid ${hot ? ACC : INK}`, boxSizing: 'border-box', overflow: 'hidden'}}>
    <div style={{position: 'absolute', left: d * 0.34, top: d * 0.2, width: d * 0.32, height: d * 0.32, borderRadius: d, backgroundColor: hot ? ACC : INK, opacity: 0.85}} />
    <div style={{position: 'absolute', left: d * 0.18, top: d * 0.58, width: d * 0.64, height: d * 0.6, borderRadius: d, backgroundColor: hot ? ACC : INK, opacity: 0.85}} />
  </div>
);

/* ═══════════════════════════════════════════════════════════════════════════
   B01 — TwnBluf: "Your data" sets large; on the spoken reframe it is struck through and
   "Your story" sets beside it in the accent; three lines land in narration order.
   ═══════════════════════════════════════════════════════════════════════════ */
export type TwnBlufData = {slideMeta: string; from: string; to: string; lines: string[]};

export const TwnBluf: React.FC<{data: TwnBlufData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const ats = [0.3, 0.52, 0.78];
  const strike = win(p, 0.14, 0.2);
  const to = win(p, 0.18, 0.25);
  const linesTop = B.pt ? B.y + 560 : B.y + 410;
  const step = B.pt ? 250 : 190;
  const big = B.pt ? 128 : 150;
  return (
    <Stage B={B}>
      <Eyebrow B={B} text={data.slideMeta} opacity={win(p, 0, 0.05)} />
      <div style={{position: 'absolute', left: B.x, top: B.y + (B.pt ? 70 : 64), display: 'flex', flexDirection: B.pt ? 'column' : 'row', alignItems: B.pt ? 'flex-start' : 'baseline', gap: B.pt ? 10 : 70}}>
        <span style={{position: 'relative', fontFamily: CLAUDE_FONT.serif, fontSize: big, lineHeight: 1.08, color: INK, opacity: win(p, 0.02, 0.08) * (1 - 0.45 * strike)}}>
          {data.from}
          <span style={{position: 'absolute', left: -6, top: '54%', height: B.pt ? 9 : 10, width: `calc(${(strike * 100).toFixed(1)}% + 12px)`, backgroundColor: INK}} />
        </span>
        <span style={{fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: big, lineHeight: 1.08, color: ACC, opacity: to, transform: `translateY(${18 * (1 - to)}px)`, display: 'inline-block'}}>
          {data.to}
        </span>
      </div>
      <div style={{position: 'absolute', left: B.x, top: linesTop - 50, width: B.w, height: 2, backgroundColor: RULE, opacity: win(p, 0.08, 0.14)}} />
      {data.lines.map((ln, i) => {
        const at = ats[i] ?? 0.2 + i * 0.2;
        const g = win(p, at, at + 0.07);
        return (
          <div key={i} style={{position: 'absolute', left: B.x, top: linesTop + i * step + 20 * (1 - g), width: B.w, display: 'flex', gap: B.pt ? 26 : 40, alignItems: 'baseline', opacity: g}}>
            <div style={{width: B.pt ? 44 : 56, flexShrink: 0, fontFamily: CLAUDE_FONT.mono, fontSize: B.pt ? 40 : 44, color: MUTE}}>{i + 1}</div>
            <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 62 : 76, lineHeight: 1.1, color: INK}}>{ln}</div>
          </div>
        );
      })}
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B02 — TwnLaunch: a date tile + the new-feature chips; a feed of result posts stacks up
   ("within hours"); a most-read list where the fan-built finder row CLIMBS (accent).
   NO rank prop: the site's position was not reported. Date prints verbatim.
   ═══════════════════════════════════════════════════════════════════════════ */
export type TwnLaunchData = {slideMeta: string; title: string; month: string; day: string; dateLine: string; features: string[]; feedLabel: string; listLabel: string; climber: string; note: string; source: string};

export const TwnLaunch: React.FC<{data: TwnLaunchData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const tile = win(p, 0.04, 0.12);
  const feedG = (i: number) => win(p, 0.44 + i * 0.03, 0.48 + i * 0.03);
  const listIn = win(p, 0.62, 0.67);
  const climb = win(p, 0.72, 0.88);
  // geometry
  const tileBox = B.pt ? {x: B.x, y: B.y + 210, w: 300, h: 300} : {x: B.x, y: B.y + 230, w: 380, h: 380};
  const featX = B.pt ? B.x + 340 : B.x;
  const featY = B.pt ? B.y + 230 : B.y + 650;
  const feed = B.pt ? {x: B.x, y: B.y + 560, w: 400, h: 600} : {x: B.x + 470, y: B.y + 230, w: 500, h: 600};
  const list = B.pt ? {x: B.x + 440, y: B.y + 560, w: 466, h: 600} : {x: B.x + 1060, y: B.y + 230, w: 668, h: 600};
  const nPosts = 6;
  const postH = B.pt ? 78 : 78;
  const rows = 5;
  const rowH = B.pt ? 92 : 92;
  const startRow = 4;
  const endRow = 1; // climbs "up the list" — visual only, no rank is printed
  const climberRow = startRow - (startRow - endRow) * climb;
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      {/* date tile */}
      <div style={{position: 'absolute', left: tileBox.x, top: tileBox.y, width: tileBox.w, height: tileBox.h, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 24, boxSizing: 'border-box', overflow: 'hidden', opacity: tile, transform: `translateY(${18 * (1 - tile)}px)`}}>
        <div style={{height: tileBox.h * 0.24, backgroundColor: INK, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: CLAUDE_FONT.ui, fontWeight: 700, letterSpacing: '.24em', fontSize: B.pt ? 30 : 36, color: STAGE}}>{data.month}</div>
        <div style={{textAlign: 'center', fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 150 : 190, lineHeight: 1.05, color: INK}}>{data.day}</div>
        <div style={{position: 'absolute', left: 0, bottom: B.pt ? 18 : 24, width: '100%', textAlign: 'center', fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 22 : 24, color: MUTE}}>{data.dateLine}</div>
      </div>
      {/* feature chips */}
      <div style={{position: 'absolute', left: featX, top: featY, width: B.pt ? B.w - 340 : 380, display: 'flex', flexDirection: 'column', gap: 14}}>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 24 : 22, fontWeight: 600, letterSpacing: '.16em', color: MUTE, opacity: win(p, 0.16, 0.2)}}>NEW THIS YEAR</div>
        {data.features.map((f, i) => (
          <div key={i} style={{opacity: win(p, 0.2 + i * 0.07, 0.25 + i * 0.07)}}>
            <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 44 : 44, color: INK, borderBottom: `2px solid ${RULE}`, paddingBottom: 4}}>{f}</span>
          </div>
        ))}
      </div>
      {/* feed */}
      <div style={{position: 'absolute', left: feed.x, top: feed.y, width: feed.w, height: feed.h, opacity: win(p, 0.4, 0.44)}}>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 24 : 24, fontWeight: 600, letterSpacing: '.14em', color: MUTE, marginBottom: 16}}>{data.feedLabel.toUpperCase()}</div>
        <div style={{position: 'relative', width: feed.w, height: feed.h - 56, overflow: 'hidden', borderRadius: 18, border: `1px solid ${BORDER}`, backgroundColor: '#ECE9E0'}}>
          {Array.from({length: nPosts}).map((_, i) => {
            const g = feedG(i);
            // newest post lands at the top; older ones are pushed down
            const landed = Array.from({length: nPosts}).filter((__, k) => k > i && feedG(k) > 0.5).length;
            return (
              <div key={i} style={{position: 'absolute', left: 16, top: 16 + landed * (postH + 12) - (1 - g) * 40, width: feed.w - 32, height: postH, backgroundColor: CARD, borderRadius: 14, border: `1px solid ${BORDER}`, boxSizing: 'border-box', display: 'flex', alignItems: 'center', gap: 16, padding: '0 18px', opacity: g}}>
                <div style={{width: 44, height: 44, borderRadius: 22, backgroundColor: INK, opacity: 0.25, flexShrink: 0}} />
                <div style={{flex: 1, display: 'flex', flexDirection: 'column', gap: 9}}>
                  <Bar w={`${55 + ((i * 13) % 30)}%`} h={13} o={0.4} />
                  <Bar w={`${70 + ((i * 7) % 22)}%`} h={10} o={0.14} />
                </div>
                <div style={{width: 52, height: 52, borderRadius: 10, backgroundColor: INK, opacity: 0.12, flexShrink: 0}} />
              </div>
            );
          })}
        </div>
      </div>
      {/* most-read list */}
      <div style={{position: 'absolute', left: list.x, top: list.y, width: list.w, height: list.h, opacity: listIn}}>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 24 : 24, fontWeight: 600, letterSpacing: '.14em', color: MUTE, marginBottom: 16}}>{data.listLabel.toUpperCase()}</div>
        <div style={{position: 'relative', width: list.w, height: rows * rowH + 24, backgroundColor: CARD, borderRadius: 18, border: `1px solid ${BORDER}`, boxSizing: 'border-box'}}>
          {Array.from({length: rows - 1}).map((_, i) => {
            // the other rows: slots 0..4 minus the climber's (interpolated) slot
            const base = i < endRow ? i : i + 1;
            const slot = i >= endRow && i < startRow ? base - (1 - climb) : base;
            return (
              <div key={i} style={{position: 'absolute', left: 24, top: 12 + slot * rowH + (rowH - 22) / 2, width: list.w - 48, display: 'flex', alignItems: 'center', gap: 16}}>
                <Bar w={18} h={18} o={0.25} />
                <Bar w={`${58 + ((i * 17) % 30)}%`} h={16} o={0.22} />
              </div>
            );
          })}
          <div style={{position: 'absolute', left: 10, top: 12 + climberRow * rowH + 6, width: list.w - 20, height: rowH - 12, borderRadius: 12, border: `3px solid ${ACC}`, backgroundColor: '#FFFFFF', boxSizing: 'border-box', display: 'flex', alignItems: 'center', gap: 14, padding: '0 16px'}}>
            <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 30 : 32, color: ACC, fontWeight: 700, opacity: climb > 0.05 ? 1 : 0}}>▲</div>
            <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 32 : 38, lineHeight: 1.05, color: INK}}>{data.climber}</div>
          </div>
        </div>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontStyle: 'italic', fontSize: B.pt ? 24 : 24, color: MUTE, marginTop: 14, opacity: win(p, 0.88, 0.92)}}>{data.note}</div>
      </div>
      <Source B={B} source={data.source} opacity={win(p, 0.9, 0.94)} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B04 — TwnMatch: two listeners, far apart, joined by a "same taste" arc; the twin card
   lists WHICH fields you see (no values — none were supplied); the name row and both
   listeners' name tags lock in the accent. REQUIRED stamp + source.
   ═══════════════════════════════════════════════════════════════════════════ */
export type TwnMatchData = {slideMeta: string; title: string; you: string; twin: string; apart: string; taste: string; cardHead: string; fields: string[]; hidden: string; hiddenTag: string; stamp: string; source: string};

export const TwnMatch: React.FC<{data: TwnMatchData}> = ({data}) => {
  const p = useP();
  const frame = useCurrentFrame();
  const B = useBox();
  const nodes = win(p, 0.04, 0.12);
  const arc = win(p, 0.12, 0.24);
  const cardIn = win(p, 0.36, 0.42);
  const locks = win(p, 0.76, 0.82);
  const W = B.pt ? 1080 : 1920;
  const H = B.pt ? 1920 : 1080;
  const d = B.pt ? 150 : 150;
  const area = B.pt ? {x: B.x, y: B.y + 230, w: B.w, h: 400} : {x: B.x, y: B.y + 210, w: 800, h: 600};
  const n1 = {x: area.x + 130, y: area.y + area.h * (B.pt ? 0.55 : 0.52)};
  const n2 = {x: area.x + area.w - 130, y: n1.y};
  const peak = n1.y - (B.pt ? 230 : 300);
  const mx = (n1.x + n2.x) / 2;
  // quadratic arc from n1 top to n2 top, drawn on progressively
  const path = `M ${n1.x} ${n1.y - d / 2} Q ${mx} ${peak - (B.pt ? 30 : 60)} ${n2.x} ${n2.y - d / 2}`;
  const card = B.pt ? {x: B.x, y: B.y + 690, w: B.w, h: 470} : {x: B.x + 900, y: B.y + 210, w: 828, h: 600};
  const rowH = B.pt ? 66 : 82;
  const notes = [0, 1, 2].map((k) => {
    const ph = ((frame / 75 + k / 3) % 1);
    return {t: ph, o: arc * Math.sin(Math.PI * ph)};
  });
  // point on the quadratic curve
  const qpt = (t: number) => {
    const ax = n1.x, ay = n1.y - d / 2, cx = mx, cy = peak - (B.pt ? 30 : 60), bx = n2.x, by = n2.y - d / 2;
    return {x: (1 - t) * (1 - t) * ax + 2 * (1 - t) * t * cx + t * t * bx, y: (1 - t) * (1 - t) * ay + 2 * (1 - t) * t * cy + t * t * by};
  };
  const tag = (x: number, label: string) => (
    <div style={{position: 'absolute', left: x - 130, top: n1.y + d / 2 + 18, width: 260, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10}}>
      <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 44 : 46, color: INK, opacity: nodes}}>{label}</div>
      <div style={{display: 'flex', alignItems: 'center', gap: 10, opacity: locks, transform: `scale(${1.2 - 0.2 * locks})`}}>
        <Lock s={B.pt ? 24 : 26} />
        <span style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 22 : 22, fontWeight: 700, letterSpacing: '.14em', color: ACC}}>{data.hiddenTag.toUpperCase()}</span>
      </div>
    </div>
  );
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <line x1={area.x} y1={n1.y + d / 2 + 4} x2={area.x + area.w} y2={n1.y + d / 2 + 4} stroke={RULE} strokeWidth={2} opacity={nodes} />
        <defs>
          <clipPath id="twnArcClip">
            <rect x={n1.x - d} y={0} width={(n2.x - n1.x + 2 * d) * arc} height={H} />
          </clipPath>
        </defs>
        <path d={path} fill="none" stroke={INK} strokeWidth={4} strokeDasharray="14 12" opacity={0.55} clipPath="url(#twnArcClip)" />
        {notes.map((nt, k) => {
          const pt = qpt(nt.t);
          return <text key={k} x={pt.x} y={pt.y - 14} fontSize={B.pt ? 40 : 46} fill={INK} opacity={nt.o * 0.7} textAnchor="middle" fontFamily="EB Garamond, Georgia, serif">♪</text>;
        })}
      </svg>
      <div style={{position: 'absolute', left: mx - 220, top: ((n1.y - d / 2) + (peak - (B.pt ? 30 : 60))) / 2 - (B.pt ? 100 : 116), width: 440, textAlign: 'center', fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: B.pt ? 40 : 44, color: INK, opacity: win(p, 0.18, 0.24)}}>{data.taste}</div>
      <div style={{position: 'absolute', left: n1.x - d / 2, top: n1.y - d / 2, opacity: nodes}}><Listener d={d} /></div>
      <div style={{position: 'absolute', left: n2.x - d / 2, top: n2.y - d / 2, opacity: nodes}}><Listener d={d} /></div>
      <div style={{position: 'absolute', left: mx - 200, top: n1.y - 22, width: 400, textAlign: 'center', fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 24 : 26, color: MUTE, opacity: win(p, 0.1, 0.16)}}>{data.apart}</div>
      {tag(n1.x, data.you)}
      {tag(n2.x, data.twin)}
      {/* the twin card */}
      <div style={{position: 'absolute', left: card.x, top: card.y, width: card.w, height: card.h, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 22, boxSizing: 'border-box', padding: B.pt ? '26px 32px' : '34px 40px', opacity: cardIn, transform: `translateY(${18 * (1 - cardIn)}px)`}}>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 24 : 24, fontWeight: 600, letterSpacing: '.16em', color: MUTE, marginBottom: B.pt ? 14 : 22}}>{data.cardHead.toUpperCase()}</div>
        {data.fields.map((f, i) => {
          const at = 0.47 + i * 0.05;
          const g = win(p, at, at + 0.05);
          return (
            <div key={i} style={{height: rowH, display: 'flex', alignItems: 'center', gap: 22, borderBottom: `1px solid ${RULE}`, opacity: g}}>
              <div style={{width: 30, height: 30, borderRadius: 15, backgroundColor: INK, flexShrink: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', color: CARD, fontFamily: CLAUDE_FONT.ui, fontSize: 20, fontWeight: 700}}>✓</div>
              <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 40 : 46, color: INK, lineHeight: 1.05}}>{f}</div>
            </div>
          );
        })}
        <div style={{height: rowH + 8, marginTop: 10, display: 'flex', alignItems: 'center', gap: 22, borderRadius: 14, backgroundColor: locks > 0.02 ? TINT : 'transparent', padding: '0 18px', marginLeft: -18, marginRight: -18, opacity: win(p, 0.72, 0.76)}}>
          <Lock s={B.pt ? 30 : 34} />
          <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 42 : 48, color: ACC, lineHeight: 1.05}}>{data.hidden}</div>
        </div>
      </div>
      <Aside B={B} text={data.stamp} opacity={win(p, 0.84, 0.9)} />
      <Source B={B} source={data.source} opacity={win(p, 0.86, 0.92)} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B05 — TwnStory: a paraphrase card (attributed), then a four-stage pipe lights in
   narration order: raw streams → a story (accent) → a screenshot → a post.
   ═══════════════════════════════════════════════════════════════════════════ */
export type TwnStoryData = {slideMeta: string; title: string; paraphrase: string; stages: string[]; source: string};

const StageIcon: React.FC<{k: number; s: number; hot: boolean; frame: number}> = ({k, s, hot, frame}) => {
  if (k === 0) {
    // raw streams: a grid of plain play-rows
    return (
      <div style={{width: s, display: 'flex', flexDirection: 'column', gap: s * 0.07}}>
        {[0, 1, 2, 3, 4, 5].map((i) => (
          <div key={i} style={{display: 'flex', alignItems: 'center', gap: s * 0.06}}>
            <Bar w={s * 0.08} h={s * 0.08} o={0.3} />
            <Bar w={`${40 + ((i * 23 + Math.floor(frame / 20)) % 50)}%`} h={s * 0.06} o={0.2} />
          </div>
        ))}
      </div>
    );
  }
  if (k === 1) {
    // a story: a little twin card
    return (
      <div style={{width: s, height: s * 0.9, borderRadius: s * 0.08, border: `3px solid ${hot ? ACC : INK}`, backgroundColor: hot ? TINT : CARD, boxSizing: 'border-box', padding: s * 0.08, display: 'flex', flexDirection: 'column', gap: s * 0.06}}>
        <div style={{display: 'flex', gap: s * 0.06, alignItems: 'center'}}>
          <div style={{width: s * 0.22, height: s * 0.22, borderRadius: s, backgroundColor: hot ? ACC : INK, opacity: 0.85}} />
          <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: s * 0.2, color: hot ? ACC : INK}}>?</div>
          <div style={{width: s * 0.22, height: s * 0.22, borderRadius: s, backgroundColor: hot ? ACC : INK, opacity: 0.85}} />
        </div>
        <Bar w="90%" h={s * 0.06} o={0.3} />
        <Bar w="70%" h={s * 0.06} o={0.2} />
        <Bar w="80%" h={s * 0.06} o={0.2} />
      </div>
    );
  }
  if (k === 2) {
    // a screenshot: a phone frame with a corner flash
    return (
      <div style={{width: s * 0.56, height: s * 0.96, borderRadius: s * 0.08, border: `4px solid ${INK}`, boxSizing: 'border-box', padding: s * 0.05, position: 'relative'}}>
        <div style={{width: '100%', height: '100%', borderRadius: s * 0.04, backgroundColor: TINT, opacity: 0.8}} />
        <div style={{position: 'absolute', left: -s * 0.08, top: -s * 0.08, width: s * 0.18, height: s * 0.18, borderLeft: `4px solid ${INK}`, borderTop: `4px solid ${INK}`}} />
        <div style={{position: 'absolute', right: -s * 0.08, bottom: -s * 0.08, width: s * 0.18, height: s * 0.18, borderRight: `4px solid ${INK}`, borderBottom: `4px solid ${INK}`}} />
      </div>
    );
  }
  // a post: a feed card with a share arrow
  return (
    <div style={{width: s, display: 'flex', flexDirection: 'column', gap: s * 0.07, alignItems: 'center'}}>
      <div style={{width: s, height: s * 0.62, borderRadius: s * 0.06, border: `3px solid ${INK}`, boxSizing: 'border-box', padding: s * 0.07, display: 'flex', flexDirection: 'column', gap: s * 0.06}}>
        <div style={{display: 'flex', gap: s * 0.05, alignItems: 'center'}}>
          <div style={{width: s * 0.14, height: s * 0.14, borderRadius: s, backgroundColor: INK, opacity: 0.3}} />
          <Bar w="50%" h={s * 0.05} o={0.3} />
        </div>
        <div style={{flex: 1, borderRadius: s * 0.04, backgroundColor: INK, opacity: 0.1}} />
      </div>
      <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: s * 0.22, color: INK, lineHeight: 1}}>↗</div>
    </div>
  );
};

export const TwnStory: React.FC<{data: TwnStoryData}> = ({data}) => {
  const p = useP();
  const frame = useCurrentFrame();
  const B = useBox();
  const para = win(p, 0.06, 0.14);
  const ats = [0.5, 0.64, 0.8, 0.88];
  const boxW = B.pt ? 430 : 372;
  const boxH = B.pt ? 300 : 400;
  const gap = B.pt ? 46 : 80;
  const pos = (i: number) => B.pt
    ? {x: B.x + (i % 2) * (boxW + gap), y: B.y + 500 + Math.floor(i / 2) * (boxH + 60)}
    : {x: B.x + i * (boxW + gap), y: B.y + 430};
  const icon = B.pt ? 150 : 200;
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={{position: 'absolute', left: B.x, top: B.y + (B.pt ? 230 : 190), width: B.w, display: 'flex', gap: 24, alignItems: 'stretch', opacity: para, transform: `translateY(${14 * (1 - para)}px)`}}>
        <div style={{width: 6, backgroundColor: INK, opacity: 0.6, borderRadius: 3, flexShrink: 0}} />
        <div style={{fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: B.pt ? 50 : 54, lineHeight: 1.15, color: INK}}>{data.paraphrase}</div>
      </div>
      {data.stages.map((s, i) => {
        const g = win(p, ats[i], ats[i] + 0.06);
        const hot = i === 1;
        const c = pos(i);
        return (
          <React.Fragment key={i}>
            <div style={{position: 'absolute', left: c.x, top: c.y, width: boxW, height: boxH, backgroundColor: CARD, border: `${hot ? 3 : 1}px solid ${hot ? ACC : BORDER}`, borderRadius: 22, boxSizing: 'border-box', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'space-between', padding: B.pt ? '30px 20px 24px' : '40px 24px 30px', opacity: 0.25 + 0.75 * g, transform: `translateY(${16 * (1 - g)}px)`}}>
              <div style={{height: icon * 1.0, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
                <StageIcon k={i} s={icon} hot={hot} frame={frame} />
              </div>
              <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 44 : 46, color: hot ? ACC : INK, textAlign: 'center', lineHeight: 1.05}}>{s}</div>
            </div>
            {i < data.stages.length - 1 && !(B.pt && i === 1) && (
              <div style={{position: 'absolute', left: c.x + boxW + (gap - 40) / 2, top: c.y + boxH / 2 - 26, fontFamily: CLAUDE_FONT.ui, fontSize: 44, color: INK, opacity: win(p, ats[i + 1] - 0.03, ats[i + 1])}}>→</div>
            )}
          </React.Fragment>
        );
      })}
      {B.pt && (
        <div style={{position: 'absolute', left: B.x + boxW / 2 - 20, top: pos(2).y - 58, fontFamily: CLAUDE_FONT.ui, fontSize: 44, color: INK, opacity: win(p, ats[2] - 0.03, ats[2])}}>↙</div>
      )}
      <Source B={B} source={data.source} opacity={win(p, 0.88, 0.93)} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B06 — TwnMystery: the twin card with its name slot locked as a big accent "?";
   public asks (wireframes — no real posts, no people) stack in and point at it;
   closer line. REQUIRED note.
   ═══════════════════════════════════════════════════════════════════════════ */
export type TwnMysteryData = {slideMeta: string; title: string; cardHead: string; asksLabel: string; who: string; closer: string; note: string};

export const TwnMystery: React.FC<{data: TwnMysteryData}> = ({data}) => {
  const p = useP();
  const frame = useCurrentFrame();
  const B = useBox();
  const cardIn = win(p, 0.04, 0.12);
  const q = win(p, 0.12, 0.2);
  const pulse = 1 + 0.04 * Math.sin(frame / 8) * q;
  const card = B.pt ? {x: B.x, y: B.y + 220, w: B.w, h: 380} : {x: B.x, y: B.y + 210, w: 720, h: 600};
  const asks = B.pt ? {x: B.x, y: B.y + 650, w: B.w} : {x: B.x + 820, y: B.y + 210, w: 908};
  const n = 4;
  const askH = B.pt ? 80 : 86;
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={{position: 'absolute', left: card.x, top: card.y, width: card.w, height: card.h, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 22, boxSizing: 'border-box', padding: B.pt ? 30 : 40, opacity: cardIn, display: 'flex', flexDirection: B.pt ? 'row' : 'column', gap: B.pt ? 34 : 26, alignItems: B.pt ? 'center' : 'flex-start'}}>
        <div style={{width: B.pt ? 300 : 640, height: B.pt ? 300 : 300, borderRadius: 18, backgroundColor: TINT, border: `3px solid ${ACC}`, boxSizing: 'border-box', display: 'flex', alignItems: 'center', justifyContent: 'center', position: 'relative', flexShrink: 0, opacity: 0.3 + 0.7 * q}}>
          <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 230 : 250, lineHeight: 1, color: ACC, transform: `scale(${pulse})`}}>?</div>
          <div style={{position: 'absolute', right: 18, bottom: 18}}><Lock s={B.pt ? 40 : 46} /></div>
        </div>
        <div style={{display: 'flex', flexDirection: 'column', gap: B.pt ? 18 : 18, flex: 1, width: '100%'}}>
          <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 24 : 24, fontWeight: 600, letterSpacing: '.16em', color: MUTE}}>{data.cardHead.toUpperCase()}</div>
          <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 46 : 52, color: INK, lineHeight: 1.05}}>{data.who}</div>
          <Bar w="80%" h={16} o={0.2} />
          <Bar w="60%" h={16} o={0.2} />
        </div>
      </div>
      <div style={{position: 'absolute', left: asks.x, top: asks.y, width: asks.w}}>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 24 : 24, fontWeight: 600, letterSpacing: '.14em', color: MUTE, marginBottom: 18, opacity: win(p, 0.26, 0.3)}}>{data.asksLabel.toUpperCase()}</div>
        {Array.from({length: n}).map((_, i) => {
          const at = 0.3 + i * 0.07;
          const g = win(p, at, at + 0.05);
          const indent = (i % 2) * (B.pt ? 60 : 80);
          return (
            <div key={i} style={{marginLeft: indent, width: asks.w - indent - (B.pt ? 40 : 60), height: askH, marginBottom: 14, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: askH / 2, boxSizing: 'border-box', display: 'flex', alignItems: 'center', gap: 18, padding: '0 26px', opacity: g, transform: `translateX(${(1 - g) * 60}px)`}}>
              <div style={{width: 46, height: 46, borderRadius: 23, backgroundColor: INK, opacity: 0.22, flexShrink: 0}} />
              <div style={{flex: 1, display: 'flex', flexDirection: 'column', gap: 9}}>
                <Bar w={`${50 + ((i * 19) % 35)}%`} h={13} o={0.35} />
                <Bar w={`${30 + ((i * 11) % 30)}%`} h={10} o={0.14} />
              </div>
              <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 52 : 54, color: INK, lineHeight: 1}}>?</div>
            </div>
          );
        })}
      </div>
      <div style={{position: 'absolute', left: B.pt ? B.x : asks.x, top: B.pt ? 1200 : SAFE.b - 220, width: B.pt ? B.w : asks.w - 60, fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: B.pt ? 50 : 54, lineHeight: 1.12, color: INK, opacity: win(p, 0.78, 0.85)}}>{data.closer}</div>
      <Aside B={B} text={data.note} opacity={win(p, 0.84, 0.9)} top={B.pt ? 1330 : SAFE.b - 90} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B07 — TwnLesson: the rule sets (its condition in the accent); a big "Spotify" circle
   shrinks to a small "your brand" circle; two borrowable ideas land beside it.
   ═══════════════════════════════════════════════════════════════════════════ */
export type TwnLessonData = {slideMeta: string; rule: string; condition: string; big: string; small: string; scaleNote: string; ideas: {from: string; to: string}[]; source: string};

export const TwnLesson: React.FC<{data: TwnLessonData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const rule = win(p, 0.03, 0.1);
  const cond = win(p, 0.28, 0.34);
  const shrink = win(p, 0.5, 0.58);
  const W = B.pt ? 1080 : 1920;
  const H = B.pt ? 1920 : 1080;
  const cx = B.pt ? B.x + 220 : B.x + 300;
  const cy = B.pt ? B.y + 570 : B.y + 590;
  const R = B.pt ? 170 : 210;
  const r = B.pt ? 80 : 90;
  const rad = R + (r - R) * shrink;
  const ideas = B.pt ? {x: B.x, y: B.y + 850, w: B.w} : {x: B.x + 680, y: B.y + 300, w: B.w - 680};
  return (
    <Stage B={B}>
      <Eyebrow B={B} text={data.slideMeta} opacity={win(p, 0, 0.05)} />
      <div style={{position: 'absolute', left: B.x, top: B.y + (B.pt ? 64 : 62), width: B.w, fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 64 : 66, lineHeight: 1.1, color: INK, opacity: rule}}>
        {data.rule} <span style={{color: ACC, fontStyle: 'italic', opacity: cond}}>{data.condition}</span>
      </div>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <circle cx={cx} cy={cy} r={R} fill="none" stroke={RULE} strokeWidth={3} strokeDasharray="10 10" opacity={win(p, 0.5, 0.54)} />
        <circle cx={cx} cy={cy} r={rad} fill={INK} opacity={win(p, 0.4, 0.46) * 0.92} />
      </svg>
      <div style={{position: 'absolute', left: cx - R, top: cy - 30, width: 2 * R, textAlign: 'center', fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 44 : 50, color: STAGE, opacity: win(p, 0.4, 0.46) * (1 - shrink)}}>{data.big}</div>
      <div style={{position: 'absolute', left: cx - R, top: cy - R - 66, width: 2 * R, textAlign: 'center', fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 24 : 24, color: MUTE, opacity: shrink}}>{data.big}</div>
      <div style={{position: 'absolute', left: cx - R, top: cy + r + 24, width: 2 * R, textAlign: 'center', fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 44 : 48, color: INK, opacity: shrink}}>{data.small}</div>
      <div style={{position: 'absolute', left: cx - R, top: cy + R + 20, width: 2 * R, textAlign: 'center', fontFamily: CLAUDE_FONT.ui, fontStyle: 'italic', fontSize: B.pt ? 24 : 26, color: MUTE, opacity: win(p, 0.58, 0.62)}}>{data.scaleNote}</div>
      <div style={{position: 'absolute', left: ideas.x, top: ideas.y, width: ideas.w, display: 'flex', flexDirection: 'column', gap: B.pt ? 24 : 56}}>
        {data.ideas.map((it, i) => {
          const at = 0.62 + i * 0.18;
          const g = win(p, at, at + 0.07);
          return (
            <div key={i} style={{backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 20, boxSizing: 'border-box', padding: B.pt ? '24px 28px' : '44px 48px', display: 'flex', alignItems: 'center', gap: B.pt ? 18 : 32, opacity: g, transform: `translateX(${(1 - g) * 50}px)`}}>
              <div style={{fontFamily: CLAUDE_FONT.mono, fontSize: B.pt ? 34 : 38, color: MUTE, flexShrink: 0}}>{i + 1}</div>
              <div style={{display: 'flex', flexDirection: 'column', gap: 8}}>
                <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 30 : 36, color: MUTE}}>{it.from}</div>
                <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 40 : 56, lineHeight: 1.08, color: INK}}>→ {it.to}</div>
              </div>
            </div>
          );
        })}
      </div>
      <Source B={B} source={data.source} opacity={win(p, 0.86, 0.92)} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B08 — TwnLimits: a ledger. Known rows tick in, EACH with its own source (three
   publishers, never merged); open rows for what wasn't reported; REQUIRED falsifier.
   ═══════════════════════════════════════════════════════════════════════════ */
export type TwnKnown = {text: string; src: string};
export type TwnLimitsData = {slideMeta: string; title: string; knownHead: string; known: TwnKnown[]; openHead: string; open: string[]; falsifier: string};

export const TwnLimits: React.FC<{data: TwnLimitsData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const colW = B.pt ? B.w : 1000;
  const top = B.y + (B.pt ? 200 : 210);
  const kStep = B.pt ? 132 : 140;
  const oStep = B.pt ? 66 : 100;
  const oX = B.pt ? B.x : B.x + 1080;
  const oY = B.pt ? top + 76 + data.known.length * kStep + 20 : top;
  const oW = B.pt ? B.w : B.w - 1080;
  const head = (x: number, y: number, w: number, t: string, o: number) => (
    <div style={{position: 'absolute', left: x, top: y, width: w, fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 26 : 26, fontWeight: 700, letterSpacing: '.16em', color: MUTE, opacity: o, borderBottom: `2px solid ${RULE}`, paddingBottom: 12}}>{t.toUpperCase()}</div>
  );
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      {head(B.x, top, colW, data.knownHead, win(p, 0.05, 0.1))}
      {data.known.map((it, i) => {
        const at = 0.07 + i * 0.06;
        const g = win(p, at, at + 0.05);
        return (
          <div key={i} style={{position: 'absolute', left: B.x, top: top + (B.pt ? 76 : 84) + i * kStep, width: colW, display: 'flex', gap: 22, alignItems: 'flex-start', opacity: g}}>
            <div style={{width: 34, height: 34, borderRadius: 8, backgroundColor: INK, color: CARD, fontFamily: CLAUDE_FONT.ui, fontSize: 22, fontWeight: 700, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0, marginTop: 4}}>✓</div>
            <div>
              <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 38 : 40, lineHeight: 1.12, color: INK}}>{it.text}</div>
              <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: 24, color: MUTE, marginTop: 6}}>{it.src}</div>
            </div>
          </div>
        );
      })}
      {head(oX, oY, oW, data.openHead, win(p, 0.32, 0.36))}
      {data.open.map((it, i) => {
        const at = 0.37 + i * 0.09;
        const g = win(p, at, at + 0.05);
        return (
          <div key={i} style={{position: 'absolute', left: oX, top: oY + (B.pt ? 76 : 88) + i * oStep, width: oW, display: 'flex', gap: 22, alignItems: 'center', opacity: g}}>
            <div style={{width: 34, height: 34, borderRadius: 8, border: `2px dashed ${INK}`, boxSizing: 'border-box', flexShrink: 0}} />
            <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 38 : 40, lineHeight: 1.12, color: INK}}>{it}</div>
          </div>
        );
      })}
      <div style={{position: 'absolute', left: B.pt ? B.x : oX, top: B.pt ? 1250 : SAFE.b - 270, width: B.pt ? B.w : oW, fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: B.pt ? 44 : 48, lineHeight: 1.16, color: ACC, opacity: win(p, 0.74, 0.8)}}>{data.falsifier}</div>
    </Stage>
  );
};
