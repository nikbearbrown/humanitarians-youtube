/**
 * NotJustAnAssistant.tsx — reel-local scenes for `yatra-not-just-an-assistant`
 * ("Not Just an Assistant." — a reported internal OpenAI document says about 15% of
 * ChatGPT conversations are people seeking life advice, not work or technical help).
 *
 * ── WHY THESE ARE NEW COMPONENTS ─────────────────────────────────────────────
 * The human asked for a new video, not a variation. No earlier family (Pq*, Ft*, Wwa*,
 * Geo*, …) is reused. Shapes come from this reel's argument: "work" joined by "life",
 * a chat window of work tasks with one empty dashed bubble, a 10×10 grid with 15 cells
 * lit, three illustrative question cards, a circle of people someone might ask with a
 * chat window joining it, a sounding-board ↔ substitute track whose marker never
 * settles, and a know / don't-know ledger.
 *
 * ── ONE COMPONENT, BOTH ASPECTS ──────────────────────────────────────────────
 * Each scene reads the composition size and lays out for 16:9 (side by side) or 9:16
 * (stacked, re-banded — never scaled). Portrait keeps content above y≈1440 and left of
 * x≈960 (platform UI keep-out) and moves the bug lower-left. Root.tsx registers each
 * scene twice: `LaX` at 1920×1080 and `LaX916` at 1080×1920. Length is a PROP:
 * calculateMetadata reads data.durationS (the MEASURED Kokoro length).
 *
 * ── THE SOURCING CONSTRAINT, ENFORCED BY THE TYPES ───────────────────────────
 * ONE supplied figure, no others. So:
 *   · LaWaffle REQUIRES `source` and `stamp` (the figure is reported, from an internal
 *     document) — it cannot render the number without its provenance.
 *   · `value` prints verbatim ("about 15%" keeps its hedge); `cells` only drives drawing.
 *   · The other 85 cells have NO fill and NO category prop — the report's breakdown of
 *     the rest was not supplied, so the grid cannot imply one. They render dashed, with a
 *     required `restLabel` saying so.
 *   · LaTopics REQUIRES `stamp` — its example questions are illustrative, never presented
 *     as real conversations. No numeric prop exists on it.
 *   · LaLine's marker has no position prop: it drifts and never settles, because the
 *     report does not say where the line is.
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
const typed = (text: string, g: number) => text.slice(0, Math.round(text.length * g));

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
    <div style={{position: 'absolute', left: B.x, top: B.y + (B.pt ? 64 : 62), width: B.w, fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 74 : 80, color: INK, lineHeight: 1.06, opacity: win(p, 0.02, 0.08)}}>
      {title}
    </div>
  </>
);

/** Provenance: always muted ink, never the accent. */
const Source: React.FC<{B: Box; source: string; opacity: number; top?: number; prefix?: string}> = ({B, source, opacity, top, prefix = 'Source'}) => (
  <div style={{position: 'absolute', left: B.x, top: top ?? (B.pt ? 1300 : SAFE.b - 128), width: B.w - (B.pt ? 0 : 220), fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 27 : 25, lineHeight: 1.3, color: MUTE, opacity}}>
    {prefix}: {source}
  </div>
);

const Note: React.FC<{B: Box; text: string; opacity: number; top?: number; color?: string}> = ({B, text, opacity, top, color = INK}) => (
  <div style={{position: 'absolute', left: B.x, top: top ?? (B.pt ? 1352 : SAFE.b - 62), width: B.w - (B.pt ? 0 : 220), fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: 42, color, opacity, lineHeight: 1.2}}>
    {text}
  </div>
);

const Chip: React.FC<{text: string; hot?: boolean; size?: number}> = ({text, hot, size = 22}) => (
  <span style={{fontFamily: CLAUDE_FONT.ui, fontSize: size, fontWeight: 600, letterSpacing: '.16em', textTransform: 'uppercase', color: hot ? ACC : MUTE, border: `${hot ? 2 : 1}px solid ${hot ? ACC : RULE}`, padding: '8px 16px', display: 'inline-block', whiteSpace: 'nowrap', backgroundColor: hot ? '#FFFFFF' : 'transparent'}}>
    {text}
  </span>
);

/* ═══════════════════════════════════════════════════════════════════════════
   B01 — LaBluf: "What ChatGPT is for:" → "work" lands; "+ life" joins in the accent on
   the spoken contrast; three numbered lines land in narration order (line `hot` accent).
   ═══════════════════════════════════════════════════════════════════════════ */
export type LaBlufData = {slideMeta: string; lead: string; known: string; added: string; lines: string[]; hot: number};

export const LaBluf: React.FC<{data: LaBlufData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const ats = [0.14, 0.38, 0.72];
  const addAt = 0.38;
  const wordSize = B.pt ? 120 : 128;
  const linesTop = B.pt ? B.y + 480 : B.y + 390;
  const step = B.pt ? 270 : 220;
  const add = win(p, addAt, addAt + 0.07);
  return (
    <Stage B={B}>
      <Eyebrow B={B} text={data.slideMeta} opacity={win(p, 0, 0.05)} />
      <div style={{position: 'absolute', left: B.x, top: B.y + (B.pt ? 76 : 70), width: B.w, display: 'flex', flexDirection: B.pt ? 'column' : 'row', alignItems: B.pt ? 'flex-start' : 'baseline', gap: B.pt ? 6 : 36}}>
        <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 62 : 66, color: MUTE, opacity: win(p, 0.01, 0.06)}}>{data.lead}</div>
        <div style={{display: 'flex', alignItems: 'baseline', gap: 32}}>
          <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: wordSize, lineHeight: 1.05, color: INK, opacity: win(p, 0.04, 0.1)}}>{data.known}</span>
          <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: wordSize, lineHeight: 1.05, color: ACC, opacity: add, transform: `translateY(${18 * (1 - add)}px)`, display: 'inline-block'}}>+ {data.added}</span>
        </div>
      </div>
      <div style={{position: 'absolute', left: B.x, top: linesTop - 56, width: B.w, height: 2, backgroundColor: RULE, opacity: win(p, 0.1, 0.16)}} />
      {data.lines.map((ln, i) => {
        const at = ats[i] ?? 0.2 + i * 0.2;
        const g = win(p, at, at + 0.07);
        const hot = i === data.hot;
        return (
          <div key={i} style={{position: 'absolute', left: B.x, top: linesTop + i * step + 20 * (1 - g), width: B.w, display: 'flex', gap: B.pt ? 26 : 40, alignItems: 'baseline', opacity: g}}>
            <div style={{width: B.pt ? 44 : 56, flexShrink: 0, fontFamily: CLAUDE_FONT.mono, fontSize: B.pt ? 40 : 44, color: hot ? ACC : MUTE}}>{i + 1}</div>
            <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 64 : 86, lineHeight: 1.1, color: hot ? ACC : INK}}>{ln}</div>
          </div>
        );
      })}
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B02 — LaPicture: a chat window fills with work-task bubbles (each tagged WORK), then
   ONE empty dashed bubble in the accent outline: "…and something else". No content in
   it — the next beats say what it holds.
   ═══════════════════════════════════════════════════════════════════════════ */
export type LaPictureData = {slideMeta: string; title: string; tasks: string[]; tag: string; hidden: string; closer: string};

export const LaPicture: React.FC<{data: LaPictureData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const win0 = win(p, 0.04, 0.12);
  const ats = [0.22, 0.34, 0.46];
  const hidAt = 0.8;
  const wTop = B.pt ? B.y + 250 : B.y + 200;
  const wH = B.pt ? 940 : 680;
  const bar = B.pt ? 70 : 64;
  const rowTop = wTop + bar + (B.pt ? 50 : 34);
  const step = B.pt ? 210 : 140;
  const bubbleMax = B.pt ? 660 : 1100;
  const font = B.pt ? 42 : 46;
  const pad = B.pt ? 30 : 44;
  const rows = [...data.tasks.map((t) => ({t, hid: false})), {t: data.hidden, hid: true}];
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={{position: 'absolute', left: B.x, top: wTop, width: B.w, height: wH, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 22, boxSizing: 'border-box', opacity: win0, transform: `translateY(${16 * (1 - win0)}px)`, overflow: 'hidden'}}>
        <div style={{height: bar, borderBottom: `1px solid ${BORDER}`, display: 'flex', alignItems: 'center', gap: 12, paddingLeft: 28}}>
          {[0, 1, 2].map((k) => <div key={k} style={{width: 16, height: 16, borderRadius: 8, backgroundColor: RULE}} />)}
          <div style={{marginLeft: 20, fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 26 : 24, color: MUTE, letterSpacing: '.06em'}}>New chat</div>
        </div>
      </div>
      {rows.map((r, i) => {
        const at = r.hid ? hidAt : ats[i] ?? 0.2 + i * 0.12;
        const g = win(p, at, at + 0.07);
        const y = rowTop + i * step;
        return (
          <div key={i} style={{position: 'absolute', left: B.x + pad, top: y + 14 * (1 - g), width: B.w - 2 * pad, display: 'flex', justifyContent: 'flex-end', alignItems: 'center', gap: 24, opacity: g}}>
            {!r.hid && <Chip text={data.tag} size={B.pt ? 22 : 22} />}
            <div style={{maxWidth: bubbleMax, fontFamily: CLAUDE_FONT.serif, fontSize: font, lineHeight: 1.15, color: r.hid ? ACC : INK, fontStyle: r.hid ? 'italic' : 'normal', backgroundColor: r.hid ? 'transparent' : '#F4F1EA', border: r.hid ? `3px dashed ${ACC}` : `1px solid ${BORDER}`, borderRadius: 28, padding: B.pt ? '22px 30px' : '20px 34px', boxSizing: 'border-box'}}>
              {r.t}
            </div>
          </div>
        );
      })}
      <Note B={B} text={data.closer} opacity={win(p, 0.88, 0.95)} top={B.pt ? 1352 : wTop + wH + 26} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B04 — LaWaffle: one 10×10 grid ("out of every 100 conversations"); exactly `cells`
   fill in the accent; the rest stay dashed and unlabelled by category (REQUIRED
   restLabel). `value` prints verbatim; REQUIRED `stamp` + `source`.
   ═══════════════════════════════════════════════════════════════════════════ */
export type LaWaffleData = {
  slideMeta: string; title: string; value: string; cells: number; aside: string;
  label: string; restLabel: string; stamp: string; source: string;
};

export const LaWaffle: React.FC<{data: LaWaffleData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const cell = B.pt ? 54 : 58;
  const gap = B.pt ? 8 : 9;
  const side = 10 * cell + 9 * gap;
  const top = B.pt ? B.y + 220 : B.y + 190;
  const fillTo = data.cells * win(p, 0.04, 0.14);
  const rest = win(p, 0.44, 0.52);
  const colX = B.pt ? B.x : B.x + side + 110;
  const colW = B.pt ? B.w : B.r - colX;
  const vTop = B.pt ? top + side + 28 : top - 10;
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={{position: 'absolute', left: B.x, top, width: side, height: side, display: 'grid', gridTemplateColumns: `repeat(10, ${cell}px)`, gap, opacity: win(p, 0.0, 0.05)}}>
        {Array.from({length: 100}).map((_, i) => {
          const on = Math.min(1, Math.max(0, fillTo - i));
          const isRest = i >= data.cells;
          return (
            <div key={i} style={{width: cell, height: cell, borderRadius: 8, boxSizing: 'border-box', border: isRest ? `2px dashed ${rest > 0 ? MUTE : RULE}` : `1.5px solid ${RULE}`, opacity: isRest ? 0.55 + 0.2 * rest : 1, position: 'relative'}}>
              <div style={{position: 'absolute', inset: -1.5, borderRadius: 8, backgroundColor: ACC, opacity: 0.92 * on}} />
            </div>
          );
        })}
      </div>
      <div style={{position: 'absolute', left: colX, top: vTop, width: colW}}>
        <div style={{display: 'flex', flexDirection: B.pt ? 'row' : 'column', alignItems: B.pt ? 'baseline' : 'flex-start', gap: B.pt ? 28 : 4}}>
          <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 120 : 176, lineHeight: 1, color: ACC, opacity: win(p, 0.1, 0.17)}}>{data.value}</div>
          <div style={{fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: B.pt ? 46 : 56, color: INK, opacity: win(p, 0.16, 0.22)}}>{data.aside}</div>
        </div>
        <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 44 : 54, lineHeight: 1.14, color: INK, marginTop: B.pt ? 18 : 36, opacity: win(p, 0.3, 0.37)}}>{data.label}</div>
        <div style={{display: 'flex', alignItems: 'center', gap: 18, marginTop: B.pt ? 20 : 36, opacity: rest}}>
          <div style={{width: B.pt ? 34 : 38, height: B.pt ? 34 : 38, borderRadius: 7, border: `2px dashed ${MUTE}`, boxSizing: 'border-box', flexShrink: 0}} />
          <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 30 : 32, color: MUTE}}>{data.restLabel}</div>
        </div>
        <div style={{marginTop: B.pt ? 22 : 40, opacity: win(p, 0.6, 0.67)}}><Chip text={data.stamp} size={B.pt ? 22 : 24} /></div>
      </div>
      <Source B={B} source={data.source} opacity={win(p, 0.72, 0.8)} top={B.pt ? 1340 : SAFE.b - 96} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B05 — LaTopics: three topic cards in narration order; each question TYPES into a
   bubble. REQUIRED `stamp` — the questions are illustrative, never real conversations.
   ═══════════════════════════════════════════════════════════════════════════ */
export type LaTopic = {tag: string; q: string};
export type LaTopicsData = {slideMeta: string; title: string; topics: LaTopic[]; hot: number; stamp: string};

export const LaTopics: React.FC<{data: LaTopicsData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const n = data.topics.length;
  const gapX = 40;
  const top = B.pt ? B.y + 330 : B.y + 230;
  const cw = B.pt ? B.w : (B.w - (n - 1) * gapX) / n;
  const ch = B.pt ? 290 : 600;
  const stepY = B.pt ? 315 : 0;
  const ats = [0.2, 0.36, 0.52];
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      {data.topics.map((t, i) => {
        const at = ats[i] ?? 0.2 + i * 0.16;
        const g = win(p, at, at + 0.06);
        const ty = win(p, at + 0.02, at + 0.16);
        const hot = i === data.hot;
        const x = B.pt ? B.x : B.x + i * (cw + gapX);
        const y = B.pt ? top + i * stepY : top;
        return (
          <div key={i} style={{position: 'absolute', left: x, top: y + 18 * (1 - g), width: cw, height: ch, backgroundColor: CARD, border: `${hot ? 3 : 1}px solid ${hot ? ACC : BORDER}`, borderRadius: 20, boxSizing: 'border-box', padding: B.pt ? '26px 32px' : '36px 36px', opacity: g, display: 'flex', flexDirection: 'column', gap: B.pt ? 18 : 34}}>
            <div><Chip text={t.tag} hot={hot} size={B.pt ? 24 : 24} /></div>
            <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 48 : 64, lineHeight: 1.18, color: INK}}>
              <span>“{typed(t.q, ty)}</span>
              <span style={{opacity: ty >= 1 ? 1 : 0}}>”</span>
            </div>
          </div>
        );
      })}
      <div style={{position: 'absolute', left: B.x, top: B.pt ? top + n * stepY + 10 : top + ch + 40, width: B.w - (B.pt ? 0 : 220), fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 28 : 28, fontStyle: 'italic', color: MUTE, opacity: win(p, 0.7, 0.77)}}>{data.stamp}</div>
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B06 — LaCircle: "You" at the centre; a chat window takes a seat in the accent on
   "where they bring the questions"; then the people someone might once have asked
   light in narration order (friend, mentor, therapist). Nobody is removed.
   ═══════════════════════════════════════════════════════════════════════════ */
export type LaCircleData = {slideMeta: string; oldWord: string; newWord: string; center: string; seats: string[]; newSeat: string; closer: string};

export const LaCircle: React.FC<{data: LaCircleData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const cx = B.pt ? B.x + B.w / 2 : 960;
  const cy = B.pt ? 830 : 610;
  const rx = B.pt ? 300 : 500;
  const ry = B.pt ? 390 : 290;
  const pw = B.pt ? 380 : 420;
  const ph = B.pt ? 110 : 116;
  // seat order: friend (top-left), mentor (top-right), therapist (bottom-right), chat (bottom-left)
  const ang = [-150, -30, 30, 150];
  const posPortrait = [
    {x: cx, y: cy - ry},        // friend — top
    {x: cx, y: cy - ry / 3},    // mentor
    {x: cx, y: cy + ry / 3},    // therapist
    {x: cx, y: cy + ry},        // chat window — bottom
  ];
  const pos = B.pt ? posPortrait : ang.map((a) => ({x: cx + rx * Math.cos((a * Math.PI) / 180), y: cy + ry * Math.sin((a * Math.PI) / 180)}));
  const seatAts = [0.72, 0.8, 0.88];
  const newAt = 0.44;
  const seats = [...data.seats.map((s, i) => ({s, at: seatAts[i] ?? 0.7 + i * 0.08, hot: false})), {s: data.newSeat, at: newAt, hot: true}];
  const youG = win(p, 0.08, 0.16);
  // portrait: the centre node sits to the left of the seat column
  const youX = B.pt ? B.x + 110 : cx;
  const youY = cy;
  const youR = B.pt ? 90 : 96;
  const seatX = (i: number) => (B.pt ? B.x + 300 + pw / 2 : pos[i].x);
  return (
    <Stage B={B}>
      <Eyebrow B={B} text={data.slideMeta} opacity={win(p, 0, 0.05)} />
      <div style={{position: 'absolute', left: B.x, top: B.y + (B.pt ? 64 : 62), width: B.w, fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 78 : 84, color: INK, lineHeight: 1.06, opacity: win(p, 0.02, 0.08)}}>
        Not just {data.oldWord}.
      </div>
      <svg width={B.pt ? 1080 : 1920} height={B.pt ? 1920 : 1080} style={{position: 'absolute', left: 0, top: 0}}>
        {seats.map((st, i) => {
          const g = win(p, st.at, st.at + 0.06);
          const x2 = seatX(i) - (B.pt ? pw / 2 : 0);
          const y2 = pos[i].y;
          return <line key={i} x1={youX} y1={youY} x2={youX + (x2 - youX) * g} y2={youY + (y2 - youY) * g} stroke={st.hot ? ACC : RULE} strokeWidth={st.hot ? 5 : 3} strokeDasharray={st.hot ? 'none' : 'none'} />;
        })}
      </svg>
      <div style={{position: 'absolute', left: youX - youR, top: youY - youR, width: 2 * youR, height: 2 * youR, borderRadius: youR, backgroundColor: INK, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: youG, transform: `scale(${0.85 + 0.15 * youG})`}}>
        <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 50 : 54, color: STAGE}}>{data.center}</span>
      </div>
      {seats.map((st, i) => {
        const g = win(p, st.at, st.at + 0.06);
        const x = seatX(i);
        const y = pos[i].y;
        return (
          <div key={i} style={{position: 'absolute', left: x - pw / 2, top: y - ph / 2 + 14 * (1 - g), width: pw, height: ph, backgroundColor: CARD, border: `${st.hot ? 3 : 1}px solid ${st.hot ? ACC : BORDER}`, borderRadius: ph / 2, boxSizing: 'border-box', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 16, opacity: g}}>
            {st.hot && (
              <div style={{width: 54, height: 40, border: `3px solid ${ACC}`, borderRadius: 8, boxSizing: 'border-box', display: 'flex', alignItems: 'flex-start', gap: 4, padding: '4px 6px'}}>
                {[0, 1, 2].map((k) => <div key={k} style={{width: 6, height: 6, borderRadius: 3, backgroundColor: ACC}} />)}
              </div>
            )}
            <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 46 : 50, color: st.hot ? ACC : INK}}>{st.s}</span>
          </div>
        );
      })}
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B07 — LaLine: a track from "a sounding board" to "a substitute"; the accent marker "?"
   drifts along the middle and NEVER settles — there is no position prop, because the
   report does not say where the line is. 16:9 horizontal, 9:16 vertical.
   ═══════════════════════════════════════════════════════════════════════════ */
export type LaEnd = {tag: string; line: string};
export type LaLineData = {slideMeta: string; title: string; left: LaEnd; right: LaEnd; marker: string; closer: string};

export const LaLine: React.FC<{data: LaLineData}> = ({data}) => {
  const p = useP();
  const frame = useCurrentFrame();
  const B = useBox();
  const draw = win(p, 0.04, 0.14);
  const lG = win(p, 0.2, 0.27);
  const rG = win(p, 0.38, 0.45);
  const mG = win(p, 0.5, 0.57);
  // drift between 38% and 62% of the track, slow — never resolves to a value
  const drift = 0.5 + 0.12 * Math.sin(frame / 34) * Math.cos(frame / 71);
  if (!B.pt) {
    const ty = 560;
    const x0 = B.x + 20;
    const x1 = B.r - 20;
    const mx = x0 + (x1 - x0) * drift;
    return (
      <Stage B={B}>
        <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
        <div style={{position: 'absolute', left: x0, top: ty - 3, width: (x1 - x0) * draw, height: 6, backgroundColor: INK, borderRadius: 3}} />
        <div style={{position: 'absolute', left: x0 - 14, top: ty - 14, width: 28, height: 28, borderRadius: 14, backgroundColor: INK, opacity: draw}} />
        <div style={{position: 'absolute', left: x1 - 14, top: ty - 14, width: 28, height: 28, borderRadius: 14, backgroundColor: INK, opacity: draw >= 0.98 ? 1 : 0}} />
        <div style={{position: 'absolute', left: B.x, top: ty + 50, width: 720, opacity: lG}}>
          <Chip text={data.left.tag} size={24} />
          <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: 56, lineHeight: 1.12, color: INK, marginTop: 20}}>{data.left.line}</div>
        </div>
        <div style={{position: 'absolute', left: B.r - 720, top: ty + 50, width: 720, textAlign: 'right', opacity: rG}}>
          <Chip text={data.right.tag} size={24} />
          <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: 56, lineHeight: 1.12, color: INK, marginTop: 20}}>{data.right.line}</div>
        </div>
        <div style={{position: 'absolute', left: mx - 3, top: ty - 120, width: 6, height: 150, backgroundColor: ACC, opacity: mG}} />
        <div style={{position: 'absolute', left: mx - 52, top: ty - 230, width: 104, height: 104, borderRadius: 52, backgroundColor: ACC, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: mG}}>
          <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: 72, color: '#FFFFFF', lineHeight: 1}}>{data.marker}</span>
        </div>
        <Note B={B} text={data.closer} opacity={win(p, 0.78, 0.85)} />
      </Stage>
    );
  }
  // portrait: vertical track down the left; ends labelled to its right
  const tx = B.x + 50;
  const y0 = B.y + 300;
  const y1 = 1270;
  const my = y0 + (y1 - y0) * drift;
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={{position: 'absolute', left: tx - 3, top: y0, width: 6, height: (y1 - y0) * draw, backgroundColor: INK, borderRadius: 3}} />
      <div style={{position: 'absolute', left: tx - 14, top: y0 - 14, width: 28, height: 28, borderRadius: 14, backgroundColor: INK, opacity: draw}} />
      <div style={{position: 'absolute', left: tx - 14, top: y1 - 14, width: 28, height: 28, borderRadius: 14, backgroundColor: INK, opacity: draw >= 0.98 ? 1 : 0}} />
      <div style={{position: 'absolute', left: tx + 70, top: y0 - 24, width: B.r - tx - 70, opacity: lG}}>
        <Chip text={data.left.tag} size={24} />
        <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: 50, lineHeight: 1.12, color: INK, marginTop: 16}}>{data.left.line}</div>
      </div>
      <div style={{position: 'absolute', left: tx + 70, top: y1 - 200, width: B.r - tx - 70, opacity: rG}}>
        <Chip text={data.right.tag} size={24} />
        <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: 50, lineHeight: 1.12, color: INK, marginTop: 16}}>{data.right.line}</div>
      </div>
      <div style={{position: 'absolute', left: tx - 30, top: my - 3, width: 130, height: 6, backgroundColor: ACC, opacity: mG}} />
      <div style={{position: 'absolute', left: tx + 110, top: my - 50, width: 100, height: 100, borderRadius: 50, backgroundColor: ACC, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: mG}}>
        <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: 68, color: '#FFFFFF', lineHeight: 1}}>{data.marker}</span>
      </div>
      <Note B={B} text={data.closer} opacity={win(p, 0.78, 0.85)} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B08 — LaLimits: what we know vs what we don't know yet; REQUIRES provenance and a
   falsifier string, so the falsifiability beat cannot be authored without them.
   ═══════════════════════════════════════════════════════════════════════════ */
export type LaList = {heading: string; items: string[]};
export type LaLimitsData = {slideMeta: string; title: string; found: LaList; notFound: LaList; provenance: string; falsifier: string};

export const LaLimits: React.FC<{data: LaLimitsData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const colW = B.pt ? B.w : 820;
  const itemStep = B.pt ? 66 : 82;
  const firstY = B.y + (B.pt ? 230 : 250);
  const cols = [
    {list: data.found, x: B.x, y: firstY, at: 0.12, yes: true},
    {list: data.notFound, x: B.pt ? B.x : B.x + 900, y: B.pt ? firstY + 90 + data.found.items.length * itemStep + 50 : firstY, at: 0.46, yes: false},
  ];
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      {cols.map((c, ci) => (
        <React.Fragment key={ci}>
          <div style={{position: 'absolute', left: c.x, top: c.y, width: colW, fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 46 : 50, color: INK, opacity: win(p, 0.05, 0.11), borderBottom: `1px solid ${RULE}`, paddingBottom: 10}}>{c.list.heading}</div>
          {c.list.items.map((it, i) => {
            const at = c.at + i * 0.07;
            return (
              <div key={i} style={{position: 'absolute', left: c.x, top: c.y + (B.pt ? 90 : 104) + i * itemStep, width: colW, display: 'flex', alignItems: 'center', gap: 20, opacity: win(p, at, at + 0.06)}}>
                {c.yes
                  ? <div style={{width: 20, height: 20, borderRadius: 10, backgroundColor: INK, flexShrink: 0}} />
                  : <div style={{width: 20, height: 20, borderRadius: 10, border: `2px solid ${INK}`, boxSizing: 'border-box', flexShrink: 0}} />}
                <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 33 : 37, lineHeight: 1.2, color: INK}}>{it}</div>
              </div>
            );
          })}
        </React.Fragment>
      ))}
      <div style={{position: 'absolute', left: B.x, top: B.pt ? 1130 : SAFE.b - 250, width: B.w - (B.pt ? 0 : 220), fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: B.pt ? 44 : 50, lineHeight: 1.2, color: ACC, opacity: win(p, 0.8, 0.87)}}>{data.falsifier}</div>
      <Source B={B} source={data.provenance} opacity={win(p, 0.84, 0.91)} prefix="Source" />
    </Stage>
  );
};
