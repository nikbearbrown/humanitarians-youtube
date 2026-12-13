/**
 * ShzScenes.tsx — Remotion components for "How Shazam Finds a Song"
 * (Humanitarians AI fellow explainer, Tanishaa). Registered in Root.tsx under the folder
 * "HowShazamWorks". ShzRows is also used by "How Autocorrect Guesses Your Word".
 *
 * Same look as CmpScenes / GpsScenes. 1920x1080 and native 1080x1920 <Name>916.
 * Rules carried over from Tanishaa's notes: every on-screen phrase is Bella's own words and
 * appears on its measured word; each scene's frame shows faintly from the first word so the
 * screen is never empty; no self-running text. Spectrogram, peaks and hits are real output of
 * youtube/how-shazam-works/demo/fingerprint_demo.py (picture copied to public/shazam/).
 */
import React from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig, interpolate } from 'remotion';
import { z } from 'zod';
import { HaiBug } from './RagScenes';

const BG = '#FAF9F5';
const INK = '#3D3929';
const SOFT = '#6C6959';
const CARD = '#FFFFFF';
const BORDER = '#E5E2D9';
const ACC = '#D97757';
const ACC_TEXT = '#AF4B2D';
const OK = '#3F6B4A';
const SERIF = '"EB Garamond", Georgia, "Times New Roman", serif';
const SANS = '-apple-system, "SF Pro Text", "Segoe UI", "Helvetica Neue", sans-serif';
const MONO = 'ui-monospace, "SF Mono", Menlo, monospace';

const SX = 96;
const PX = 54, PY = 96, PSERIF = 92, PSANS = 72;
const PW = 1080;

const cl = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v));
let FADE = 0.03;
const rise = (t: number, a: number, len = FADE) => {
  const p = cl(interpolate(t, [a, a + len], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }));
  return 1 - Math.pow(1 - p, 3);
};
const useT = () => {
  const frame = useCurrentFrame();
  const { durationInFrames, fps } = useVideoConfig();
  FADE = (0.35 * fps) / Math.max(1, durationInFrames);
  return frame / Math.max(1, durationInFrames - 1);
};
const dur = { durationSeconds: z.number().optional() };
const ghost = (o: number) => 0.4 + 0.6 * o;

const PBug: React.FC = () => (
  <Img src={staticFile('logos/humanitarians/humanitarians-logo-1.svg')}
    style={{ position: 'absolute', right: PX, bottom: PY, height: 60, opacity: 0.32 }} />
);
const Bug: React.FC<{ portrait: boolean }> = ({ portrait }) => (portrait ? <PBug /> : <HaiBug />);
const Line: React.FC<{ text: string; o: number; size: number; color?: string; font?: string; style?: React.CSSProperties }> =
  ({ text, o, size, color = INK, font = SERIF, style }) => (
    <div style={{ fontFamily: font, fontSize: size, lineHeight: 1.15, color, opacity: o, transform: `translateY(${(1 - o) * 18}px)`, ...style }}>{text}</div>
  );
const S = (portrait: boolean, l: number, p: number = PSERIF - 6) => (portrait ? p : l);
const Foot: React.FC<{ text: string; o: number; portrait: boolean; bottom?: number }> = ({ text, o, portrait, bottom }) =>
  text ? (
    <div style={{ position: 'absolute', left: portrait ? PX : SX, right: portrait ? PX : SX + 220, bottom: bottom ?? (portrait ? PY + 200 : 62),
      fontFamily: SANS, fontSize: portrait ? PSANS : 44, lineHeight: 1.2, color: SOFT, opacity: o }}>{text}</div>
  ) : null;

// ===========================================================================
// ShzHook — a phone listening (Apple mark + "Shazam"); key points on their words.
// ===========================================================================
export const shzHookSchema = z.object({
  phoneAt: z.number(), appName: z.string(), appSub: z.string().default(''),
  points: z.array(z.object({ text: z.string(), at: z.number(), accent: z.boolean().default(false) })),
  ...dur,
});
const Phone: React.FC<{ w: number; children?: React.ReactNode }> = ({ w, children }) => (
  <div style={{ width: w, height: w * 1.9, borderRadius: w * 0.14, border: `8px solid ${INK}`, background: CARD, boxSizing: 'border-box',
    display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', position: 'relative' }}>
    <div style={{ position: 'absolute', top: w * 0.07, width: w * 0.28, height: w * 0.05, borderRadius: 20, background: BORDER }} />
    {children}
  </div>
);
const HookScene: React.FC<{ p: z.infer<typeof shzHookSchema>; portrait: boolean }> = ({ p, portrait }) => {
  const t = useT();
  const frame = useCurrentFrame();
  const po = rise(t, p.phoneAt);
  const w = portrait ? 340 : 330;
  const waves = [0, 1, 2].map((i) => {
    const ph = ((frame / 40 + i / 3) % 1);
    return (
      <div key={i} style={{ position: 'absolute', left: '50%', top: '50%', width: w * (1.2 + ph * 0.8), height: w * (1.2 + ph * 0.8),
        marginLeft: -w * (0.6 + ph * 0.4), marginTop: -w * (0.6 + ph * 0.4), borderRadius: '50%', border: `6px solid ${ACC}`,
        opacity: (1 - ph) * 0.8 * po }} />
    );
  });
  return (
    <AbsoluteFill style={{ background: BG }}>
      <div style={{ position: 'absolute', left: portrait ? (PW - w) / 2 : SX + 200, top: portrait ? 170 : 150 }}>
        <div style={{ position: 'relative', opacity: ghost(po) }}>
          {waves}
          <Phone w={w}>
            <Img src={staticFile('logos/apple/apple-01.svg')} style={{ width: w * 0.5, height: w * 0.5 }} />
            <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: portrait ? PSANS : 52, color: INK, marginTop: 20 }}>{p.appName}</div>
          </Phone>
        </div>
      </div>
      <div style={{ position: 'absolute', left: portrait ? PX : SX + 820, right: portrait ? PX : SX, top: portrait ? 1000 : 360 }}>
        {p.points.map((pt, i) => (
          <Line key={i} text={pt.text} o={rise(t, pt.at)} size={S(portrait, 88, PSERIF + 16)} color={pt.accent ? ACC_TEXT : INK}
            style={{ marginBottom: portrait ? 60 : 50 }} />
        ))}
      </div>
      <Bug portrait={portrait} />
    </AbsoluteFill>
  );
};
export const ShzHook: React.FC<z.infer<typeof shzHookSchema>> = (p) => <HookScene p={shzHookSchema.parse(p)} portrait={false} />;
export const ShzHook916: React.FC<z.infer<typeof shzHookSchema>> = (p) => <HookScene p={shzHookSchema.parse(p)} portrait />;

// ===========================================================================
// ShzSpectro — the real spectrogram of the 4 s clip; optionally fades away leaving only
// its peaks (constellation); optionally sprinkles the noisy clip's extra peaks and marks
// which clean peaks survived. Used for B02, B03 and B05.
// ===========================================================================
const pt = z.object({ t: z.number(), hz: z.number() });
export const shzSpectroSchema = z.object({
  img: z.string(), peaks: z.array(pt), maxHz: z.number(), seconds: z.number(),
  imgAt: z.number(), fadeImgAt: z.number().default(2), peaksAt: z.number().default(2),
  timeLabel: z.string(), timeAt: z.number(), pitchLabel: z.string(), pitchAt: z.number(),
  labels: z.array(z.object({ text: z.string(), at: z.number(), accent: z.boolean().default(false) })),
  noise: z.array(pt).default([]), noiseAt: z.number().default(2), survive: z.array(z.boolean()).default([]), surviveAt: z.number().default(2),
  caption: z.string().default(''), captionAt: z.number().default(0),
  ...dur,
});
type Box = { x: number; y: number; w: number; h: number };
const Dots: React.FC<{ peaks: z.infer<typeof pt>[]; box: Box; seconds: number; maxHz: number; r: number; style: (i: number) => React.SVGProps<SVGCircleElement> }> =
  ({ peaks, box, seconds, maxHz, r, style }) => (
    <>
      {peaks.map((q, i) => (q.hz <= maxHz ? (
        <circle key={i} cx={box.x + (q.t / seconds) * box.w} cy={box.y + box.h - (q.hz / maxHz) * box.h} r={r} {...style(i)} />
      ) : null))}
    </>
  );
const plotBox = (portrait: boolean): Box => (portrait ? { x: PX + 70, y: 230, w: PW - 2 * PX - 70, h: 640 } : { x: SX + 90, y: 150, w: 1080, h: 640 });
const Axes: React.FC<{ box: Box; portrait: boolean; time: string; timeO: number; pitch: string; pitchO: number }> = ({ box, portrait, time, timeO, pitch, pitchO }) => (
  <>
    <div style={{ position: 'absolute', left: box.x, top: box.y + box.h + 14, fontFamily: SERIF, fontSize: S(portrait, 64), color: INK, opacity: ghost(timeO) }}>{time}</div>
    <div style={{ position: 'absolute', left: box.x - (portrait ? 70 : 90), top: box.y - (portrait ? 110 : 84), fontFamily: SERIF, fontSize: S(portrait, 64), color: INK, opacity: ghost(pitchO) }}>{pitch}</div>
    <div style={{ position: 'absolute', left: box.x - 8, top: box.y, width: 6, height: box.h + 8, background: INK, opacity: ghost(pitchO) }} />
    <div style={{ position: 'absolute', left: box.x - 8, top: box.y + box.h, width: box.w + 8, height: 6, background: INK, opacity: ghost(timeO) }} />
  </>
);
const SpectroScene: React.FC<{ p: z.infer<typeof shzSpectroSchema>; portrait: boolean }> = ({ p, portrait }) => {
  const t = useT();
  const box = plotBox(portrait);
  const io = rise(t, p.imgAt) * (1 - rise(t, p.fadeImgAt, FADE * 2.5));
  const ko = rise(t, p.peaksAt, FADE * 1.5);
  const no = rise(t, p.noiseAt, FADE * 1.5);
  const so = rise(t, p.surviveAt);
  const W = portrait ? PW : 1920, H = portrait ? 1920 : 1080;
  return (
    <AbsoluteFill style={{ background: BG }}>
      <div style={{ position: 'absolute', left: box.x, top: box.y, width: box.w, height: box.h, border: `2px solid ${BORDER}`, background: CARD, boxSizing: 'border-box' }} />
      <Img src={staticFile(p.img)} style={{ position: 'absolute', left: box.x, top: box.y, width: box.w, height: box.h, opacity: io }} />
      <Axes box={box} portrait={portrait} time={p.timeLabel} timeO={rise(t, p.timeAt)} pitch={p.pitchLabel} pitchO={rise(t, p.pitchAt)} />
      <svg width={W} height={H} style={{ position: 'absolute', left: 0, top: 0 }}>
        <Dots peaks={p.noise} box={box} seconds={p.seconds} maxHz={p.maxHz} r={portrait ? 11 : 10}
          style={() => ({ fill: SOFT, opacity: 0.75 * no })} />
        <Dots peaks={p.peaks} box={box} seconds={p.seconds} maxHz={p.maxHz} r={portrait ? 15 : 14}
          style={(i) => {
            if (!p.survive.length || so < 0.5) return { fill: INK, opacity: ko };
            return p.survive[i] ? { fill: INK, stroke: ACC, strokeWidth: 7, opacity: ko } : { fill: CARD, stroke: SOFT, strokeWidth: 5, opacity: ko };
          }} />
      </svg>
      <div style={{ position: 'absolute', left: portrait ? PX : box.x + box.w + 70, right: portrait ? PX : SX, top: portrait ? box.y + box.h + 150 : 250 }}>
        {p.labels.map((l, i) => (
          <Line key={i} text={l.text} o={rise(t, l.at)} size={S(portrait, 72, PSERIF + 6)} color={l.accent ? ACC_TEXT : INK} style={{ marginBottom: portrait ? 50 : 50 }} />
        ))}
      </div>
      <Foot text={p.caption} o={ghost(rise(t, p.captionAt))} portrait={portrait} />
      <Bug portrait={portrait} />
    </AbsoluteFill>
  );
};
export const ShzSpectro: React.FC<z.infer<typeof shzSpectroSchema>> = (p) => <SpectroScene p={shzSpectroSchema.parse(p)} portrait={false} />;
export const ShzSpectro916: React.FC<z.infer<typeof shzSpectroSchema>> = (p) => <SpectroScene p={shzSpectroSchema.parse(p)} portrait />;

// ===========================================================================
// ShzPair — the constellation; one anchor star joined to a later star; the code card fills
// in part by part (first pitch, second pitch, time between); then every star gets paired.
// ===========================================================================
export const shzPairSchema = z.object({
  peaks: z.array(pt), maxHz: z.number(), seconds: z.number(), img: z.string().default(''),
  pairAt: z.number(), parts: z.array(z.object({ text: z.string(), at: z.number() })),
  fingerprint: z.string(), fingerprintAt: z.number(),
  ...dur,
});
const PairScene: React.FC<{ p: z.infer<typeof shzPairSchema>; portrait: boolean }> = ({ p, portrait }) => {
  const t = useT();
  const box: Box = portrait ? { x: PX + 20, y: 140, w: PW - 2 * PX - 40, h: 560 } : { x: SX + 40, y: 150, w: 980, h: 640 };
  const pk = p.peaks.filter((q) => q.hz <= p.maxHz);
  const ai = Math.max(0, pk.findIndex((q) => q.t >= 1.2 && q.hz < 500));
  const bi = Math.max(0, pk.findIndex((q, i) => i > ai && q.t > pk[ai].t && q.hz < 500 && q.hz !== pk[ai].hz));
  const A = pk[ai], B = pk[bi];
  const X = (q: z.infer<typeof pt>) => box.x + (q.t / p.seconds) * box.w;
  const Y = (q: z.infer<typeof pt>) => box.y + box.h - (q.hz / p.maxHz) * box.h;
  const po = rise(t, p.pairAt), fo = rise(t, p.fingerprintAt, FADE * 2);
  const vals = [`${Math.round(A.hz)} Hz`, `${Math.round(B.hz)} Hz`, `${(B.t - A.t).toFixed(2)} s`];
  const W = portrait ? PW : 1920, H = portrait ? 1920 : 1080;
  const links: [number, number][] = [];
  pk.forEach((q, i) => { let n = 0; for (let j = i + 1; j < pk.length && n < 2; j++) if (pk[j].t > q.t) { links.push([i, j]); n++; } });
  return (
    <AbsoluteFill style={{ background: BG }}>
      <div style={{ position: 'absolute', left: box.x, top: box.y, width: box.w, height: box.h, border: `2px solid ${BORDER}`, background: CARD, boxSizing: 'border-box' }} />
      <svg width={W} height={H} style={{ position: 'absolute', left: 0, top: 0 }}>
        {links.map(([i, j], k) => (
          <line key={k} x1={X(pk[i])} y1={Y(pk[i])} x2={X(pk[j])} y2={Y(pk[j])} stroke={ACC} strokeWidth={3} opacity={0.7 * fo} />
        ))}
        {pk.map((q, i) => <circle key={i} cx={X(q)} cy={Y(q)} r={portrait ? 13 : 12} fill={INK} />)}
        <line x1={X(A)} y1={Y(A)} x2={X(A) + (X(B) - X(A)) * po} y2={Y(A) + (Y(B) - Y(A)) * po} stroke={ACC_TEXT} strokeWidth={8} strokeLinecap="round" />
        <circle cx={X(A)} cy={Y(A)} r={portrait ? 22 : 20} fill="none" stroke={ACC_TEXT} strokeWidth={6} opacity={po} />
        <circle cx={X(B)} cy={Y(B)} r={portrait ? 22 : 20} fill="none" stroke={ACC_TEXT} strokeWidth={6} opacity={po} />
      </svg>
      <div style={{ position: 'absolute', left: portrait ? PX : box.x + box.w + 70, right: portrait ? PX : SX, top: portrait ? box.y + box.h + 70 : 170 }}>
        <div style={{ background: CARD, border: `4px solid ${po > 0.5 ? ACC_TEXT : BORDER}`, borderRadius: 22, padding: portrait ? '24px 34px' : '26px 34px', opacity: ghost(po) }}>
          {p.parts.map((pa, i) => {
            const o = rise(t, pa.at);
            return (
              <div key={i} style={{ marginBottom: i < 2 ? (portrait ? 24 : 26) : 0 }}>
                <Line text={pa.text} o={ghost(o)} size={S(portrait, 58)} />
                <Line text={vals[i]} o={o} size={S(portrait, 54, PSANS + 8)} font={MONO} color={ACC_TEXT} />
              </div>
            );
          })}
        </div>
        <Line text={p.fingerprint} o={fo} size={S(portrait, 80, PSERIF + 10)} color={ACC_TEXT} style={{ marginTop: portrait ? 40 : 46 }} />
      </div>
      <Bug portrait={portrait} />
    </AbsoluteFill>
  );
};
export const ShzPair: React.FC<z.infer<typeof shzPairSchema>> = (p) => <PairScene p={shzPairSchema.parse(p)} portrait={false} />;
export const ShzPair916: React.FC<z.infer<typeof shzPairSchema>> = (p) => <PairScene p={shzPairSchema.parse(p)} portrait />;

// ===========================================================================
// ShzMatch — real hits from the demo, time in the clip (x) vs time in the song (y), one
// panel per song. Wrong song: a few scattered hits. Right song: hits on a line; the line
// that wins is drawn on "that line is the answer".
// ===========================================================================
export const shzMatchSchema = z.object({
  lookAt: z.number(),
  panels: z.array(z.object({ name: z.string(), pairs: z.array(z.array(z.number())), right: z.boolean(), at: z.number(), label: z.string() })),
  answerAt: z.number(), answer: z.string(), caption: z.string().default(''),
  ...dur,
});
const MatchScene: React.FC<{ p: z.infer<typeof shzMatchSchema>; portrait: boolean }> = ({ p, portrait }) => {
  const t = useT();
  const lo = rise(t, p.lookAt), ao = rise(t, p.answerAt, FADE * 2);
  const CLIP = 4, SONG = 12;
  const pw = portrait ? 520 : 600, ph = portrait ? 520 : 560;
  const panel = (pn: z.infer<typeof shzMatchSchema>['panels'][number], k: number) => {
    const o = rise(t, pn.at);
    const X = (x: number) => (x / CLIP) * pw, Y = (y: number) => ph - (y / SONG) * ph;
    const best = pn.right ? (() => {
      const c: Record<string, number> = {};
      pn.pairs.forEach(([a, b]) => { const k2 = (b - a).toFixed(1); c[k2] = (c[k2] || 0) + 1; });
      return Number(Object.entries(c).sort((x, y) => y[1] - x[1])[0][0]);
    })() : 0;
    return (
      <div key={k} style={{ display: 'flex', flexDirection: portrait ? 'row' : 'column', gap: portrait ? 30 : 24, alignItems: portrait ? 'center' : 'flex-start' }}>
        <div style={{ position: 'relative', width: pw, height: ph, flex: 'none' }}>
          <div style={{ position: 'absolute', inset: 0, background: CARD, border: `3px solid ${pn.right && ao > 0.5 ? ACC_TEXT : BORDER}`, borderRadius: 12, opacity: ghost(lo) }} />
          <svg width={pw} height={ph} style={{ position: 'absolute', left: 0, top: 0 }}>
            {pn.right ? <line x1={X(0)} y1={Y(best)} x2={X(CLIP)} y2={Y(best + CLIP)} stroke={ACC_TEXT} strokeWidth={8} opacity={ao} strokeLinecap="round" /> : null}
            {pn.pairs.map(([a, b], i) => <circle key={i} cx={X(a)} cy={Y(b)} r={portrait ? 13 : 12} fill={INK} opacity={o} />)}
          </svg>
        </div>
        <div style={{ width: portrait ? undefined : pw }}>
          <Line text={pn.name} o={ghost(lo)} size={S(portrait, 50, PSANS)} font={SANS} color={SOFT} style={{ marginBottom: 10 }} />
          <Line text={pn.label} o={o} size={S(portrait, 64, PSERIF - 6)} color={pn.right ? ACC_TEXT : INK} />
        </div>
      </div>
    );
  };
  return (
    <AbsoluteFill style={{ background: BG }}>
      <div style={{ position: 'absolute', left: portrait ? PX : SX + 60, right: portrait ? PX : SX + 60, top: portrait ? PY + 40 : 90, display: 'flex',
        flexDirection: portrait ? 'column' : 'row', gap: portrait ? 60 : 180, justifyContent: 'center' }}>
        {p.panels.map(panel)}
      </div>
      <div style={{ position: 'absolute', left: portrait ? PX : SX, right: portrait ? PX : SX, top: portrait ? 1300 : 800, textAlign: portrait ? 'left' : 'center' }}>
        <Line text={p.answer} o={ao} size={S(portrait, 72, PSERIF + 6)} color={ACC_TEXT} />
      </div>
      <Foot text={p.caption} o={ghost(lo)} portrait={portrait} bottom={portrait ? PY + 200 : 62} />
      <Bug portrait={portrait} />
    </AbsoluteFill>
  );
};
export const ShzMatch: React.FC<z.infer<typeof shzMatchSchema>> = (p) => <MatchScene p={shzMatchSchema.parse(p)} portrait={false} />;
export const ShzMatch916: React.FC<z.infer<typeof shzMatchSchema>> = (p) => <MatchScene p={shzMatchSchema.parse(p)} portrait />;

// ===========================================================================
// ShzRows — a heading and result rows "left → right", each on its words; the right side
// can wait for its own word (rightAt); an optional ghosted alternative (alt, altAt); the left
// can be struck through once the right appears (typos). Shared with AcScenes.
// ===========================================================================
export const shzRowsSchema = z.object({
  head: z.string(), headAt: z.number(),
  rows: z.array(z.object({
    left: z.string(), right: z.string(), at: z.number(), rightAt: z.number().optional(),
    alt: z.string().default(''), altAt: z.number().default(2), accent: z.boolean().default(false), strike: z.boolean().default(false),
  })),
  footnote: z.string().default(''), footShort: z.string().optional(), mono: z.boolean().default(false),
  ...dur,
});
const RowsScene: React.FC<{ p: z.infer<typeof shzRowsSchema>; portrait: boolean }> = ({ p, portrait }) => {
  const t = useT();
  const ho = rise(t, p.headAt);
  const many = p.rows.length >= 5;
  const fs = portrait ? (many ? PSERIF - 8 : PSERIF) : (many ? 60 : 68);
  const lf = p.mono ? MONO : SERIF;
  return (
    <AbsoluteFill style={{ background: BG }}>
      <div style={{ position: 'absolute', left: portrait ? PX : SX, right: portrait ? PX : SX, top: portrait ? PY + 30 : 80 }}>
        <Line text={p.head} o={ghost(ho)} size={S(portrait, 84, PSERIF + 16)} style={{ marginBottom: portrait ? 70 : (many ? 40 : 60) }} />
        {p.rows.map((r, i) => {
          const o = rise(t, r.at), ro = rise(t, r.rightAt ?? r.at), ao = rise(t, r.altAt);
          const right = (
            <span style={{ display: 'inline-flex', gap: 24, alignItems: 'baseline', flexWrap: 'wrap' }}>
              <span style={{ fontFamily: r.accent || !p.mono ? SERIF : MONO, color: r.accent ? ACC_TEXT : OK, opacity: ro }}>{r.right}</span>
              {r.alt ? <span style={{ fontFamily: SERIF, color: SOFT, fontStyle: 'italic', opacity: ao }}>{r.alt}</span> : null}
            </span>
          );
          const left = (
            <span style={{ fontFamily: r.accent ? SERIF : lf, textDecoration: r.strike && ro > 0.5 ? `underline wavy ${ACC_TEXT}` : 'none', textDecorationThickness: 4, textUnderlineOffset: 14 }}>{r.left}</span>
          );
          return portrait ? (
            <div key={i} style={{ fontSize: fs, lineHeight: 1.15, color: INK, marginBottom: many ? 34 : 50 }}>
              <div style={{ opacity: o }}>{left}</div>
              <div style={{ opacity: ro, paddingLeft: 56 }}>{right}</div>
            </div>
          ) : (
            <div key={i} style={{ display: 'flex', alignItems: 'baseline', fontSize: fs, lineHeight: 1.2, color: INK, marginBottom: many ? 22 : 38, opacity: o }}>
              <div style={{ width: 1000, flex: 'none' }}>{left}</div>
              <div style={{ width: 110, flex: 'none', color: SOFT, opacity: ro }}>→</div>
              <div style={{ flex: 1 }}>{right}</div>
            </div>
          );
        })}
      </div>
      <Foot text={portrait && p.footShort !== undefined ? p.footShort : p.footnote} o={ghost(ho)} portrait={portrait} />
      <Bug portrait={portrait} />
    </AbsoluteFill>
  );
};
export const ShzRows: React.FC<z.infer<typeof shzRowsSchema>> = (p) => <RowsScene p={shzRowsSchema.parse(p)} portrait={false} />;
export const ShzRows916: React.FC<z.infer<typeof shzRowsSchema>> = (p) => <RowsScene p={shzRowsSchema.parse(p)} portrait />;
