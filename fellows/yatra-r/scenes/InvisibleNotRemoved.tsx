/**
 * InvisibleNotRemoved.tsx — reel-local scenes for `yatra-invisible-not-removed`
 * ("Invisible, Not Removed." — Instagram limits the reach of realistic AI content that isn't
 * disclosed; the cost of getting caught is invisibility, not removal).
 *
 * ── WHY THESE ARE NEW COMPONENTS ─────────────────────────────────────────────
 * The human asked for a new video, not a variation. No earlier @Yatra family is reused.
 * Shapes come from this reel's argument: a photo that "looks real?" taking an AI label, a
 * sorting test that drops content into "needs a label" / "no label needed", reach rings whose
 * outer "new audiences" ring goes dark, a photo earning a "Captured with a camera" badge
 * through a crop and a brightness nudge, a Facebook label swap with two Pages' distribution,
 * a removed post vs a post that fades for new viewers, and a single-source ledger.
 *
 * ── ONE COMPONENT, BOTH ASPECTS ──────────────────────────────────────────────
 * Registered as `InvX` (1920×1080) and `InvX916` (1080×1920); length is a PROP —
 * calculateMetadata reads data.durationS (the MEASURED Kokoro length). Portrait keeps
 * content above y≈1440.
 *
 * ── THE SOURCING CONSTRAINT, ENFORCED BY THE TYPES ───────────────────────────
 * One source (TechCrunch, Dec 2, 2026), no statistics supplied. So:
 *   · There is NO numeric prop anywhere except the announcement date string.
 *   · InvPage's bars carry no values and REQUIRE `note` (bars illustrative).
 *   · InvReach has no threshold prop — how many repeats triggers the profile limit was not reported.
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


/** A "photo": sky, sun, two hills. Pure shapes — never a real image. */
const Photo: React.FC<{w: number; h: number; ghost?: number; bright?: number}> = ({w, h, ghost = 0, bright = 0}) => (
  <div style={{position: 'relative', width: w, height: h, borderRadius: 18, overflow: 'hidden', border: `1px solid ${BORDER}`, boxSizing: 'border-box', backgroundColor: '#E6DFD0'}}>
    <svg width={w} height={h} style={{position: 'absolute', left: 0, top: 0}}>
      <rect x={0} y={0} width={w} height={h} fill="#E9E3D5" />
      <circle cx={w * 0.72} cy={h * 0.3} r={Math.min(w, h) * 0.11} fill="#D9C9A8" />
      <polygon points={`0,${h} ${w * 0.32},${h * 0.42} ${w * 0.62},${h}`} fill="#9C927E" />
      <polygon points={`${w * 0.38},${h} ${w * 0.7},${h * 0.5} ${w},${h * 0.82} ${w},${h}`} fill="#7E7462" />
      <rect x={0} y={h * 0.86} width={w} height={h * 0.14} fill="#5F584A" />
    </svg>
    <div style={{position: 'absolute', inset: 0, backgroundColor: '#FFFFFF', opacity: 0.22 * bright}} />
    <div style={{position: 'absolute', inset: 0, backgroundColor: STAGE, opacity: ghost}} />
  </div>
);

/** A small label tag in the platform's style — the disclosure / badge chip. */
const Tag: React.FC<{text: string; hot?: boolean; size: number; icon?: string}> = ({text, hot, size, icon = '✦'}) => (
  <span style={{display: 'inline-flex', alignItems: 'center', gap: size * 0.4, fontFamily: CLAUDE_FONT.ui, fontSize: size, fontWeight: 600, color: hot ? '#FFFFFF' : INK, backgroundColor: hot ? ACC : CARD, border: hot ? 'none' : `1px solid ${BORDER}`, borderRadius: 999, padding: `${size * 0.35}px ${size * 0.8}px`, whiteSpace: 'nowrap', boxShadow: '0 2px 8px rgba(61,57,41,0.12)'}}>
    <span>{icon}</span>{text}
  </span>
);

/* ═══════════════════════════════════════════════════════════════════════════
   B01 — InvBluf: "Looks real?" sets large; a photo card beside it; on "say so" an AI label
   drops onto the photo (accent); three lines land in narration order.
   ═══════════════════════════════════════════════════════════════════════════ */
export type InvBlufData = {slideMeta: string; ask: string; answer: string; label: string; lines: string[]};

export const InvBluf: React.FC<{data: InvBlufData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const ans = win(p, 0.5, 0.56);
  const lab = win(p, 0.52, 0.58);
  const ats = [0.56, 0.72, 0.86];
  const ph = B.pt ? {x: B.x, y: B.y + 250, w: B.w, h: 440} : {x: B.x + 1100, y: B.y + 150, w: 628, h: 520};
  const linesTop = B.pt ? B.y + 760 : B.y + 340;
  const lw = B.pt ? B.w : 960;
  const step = B.pt ? 150 : 180;
  return (
    <Stage B={B}>
      <Eyebrow B={B} text={data.slideMeta} opacity={win(p, 0, 0.05)} />
      <div style={{position: 'absolute', left: B.x, top: B.y + (B.pt ? 64 : 60), display: 'flex', alignItems: 'baseline', gap: B.pt ? 26 : 36, flexWrap: 'wrap', width: B.pt ? B.w : 1000}}>
        <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 100 : 120, lineHeight: 1.05, color: INK, opacity: win(p, 0.02, 0.08)}}>{data.ask}</span>
        <span style={{fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: B.pt ? 100 : 120, lineHeight: 1.05, color: ACC, opacity: ans, display: 'inline-block', transform: `translateY(${16 * (1 - ans)}px)`}}>{data.answer}</span>
      </div>
      <div style={{position: 'absolute', left: ph.x, top: ph.y, opacity: win(p, 0.04, 0.1)}}>
        <Photo w={ph.w} h={ph.h} />
        <div style={{position: 'absolute', left: 24, top: 24 - 30 * (1 - lab), opacity: lab}}>
          <Tag text={data.label} hot size={B.pt ? 34 : 34} />
        </div>
      </div>
      {data.lines.map((ln, i) => {
        const g = win(p, ats[i], ats[i] + 0.07);
        return (
          <div key={i} style={{position: 'absolute', left: B.x, top: linesTop + i * step + 18 * (1 - g), width: lw, display: 'flex', gap: B.pt ? 24 : 34, alignItems: 'baseline', opacity: g}}>
            <div style={{width: B.pt ? 40 : 48, flexShrink: 0, fontFamily: CLAUDE_FONT.mono, fontSize: B.pt ? 38 : 42, color: MUTE}}>{i + 1}</div>
            <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 54 : 62, lineHeight: 1.12, color: INK}}>{ln}</div>
          </div>
        );
      })}
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B02 — InvRule: the test card ("could it be mistaken for a real photo?"); content chips
   drop from the test into two bins — NEEDS A LABEL (accent) vs NO LABEL NEEDED.
   ═══════════════════════════════════════════════════════════════════════════ */
export type InvRuleData = {slideMeta: string; title: string; date: string; test: string; yesHead: string; yes: string[]; noHead: string; no: string[]; source: string};

export const InvRule: React.FC<{data: InvRuleData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const test = win(p, 0.12, 0.18);
  const binsIn = win(p, 0.28, 0.33);
  const yesAt = [0.36];
  const noAt = [0.68, 0.76, 0.84];
  const testBox = B.pt ? {x: B.x, y: B.y + 230, w: B.w, h: 150} : {x: B.x + 330, y: B.y + 200, w: 1068, h: 120};
  const bins = B.pt
    ? [{x: B.x, y: B.y + 430, w: B.w, h: 260}, {x: B.x, y: B.y + 730, w: B.w, h: 470}]
    : [{x: B.x, y: B.y + 390, w: 820, h: 460}, {x: B.x + 908, y: B.y + 390, w: 820, h: 460}];
  const chipH = B.pt ? 96 : 96;
  const item = (txt: string, at: number, bin: number, k: number, hot: boolean) => {
    const g = win(p, at, at + 0.07);
    const bx = bins[bin];
    const tx = bx.x + 36;
    const ty = bx.y + (B.pt ? 96 : 110) + k * (chipH + 22);
    const sx = testBox.x + testBox.w / 2 - 200;
    const sy = testBox.y + testBox.h - 20;
    const x = sx + (tx - sx) * g;
    const y = sy + (ty - sy) * g;
    return (
      <div key={txt} style={{position: 'absolute', left: x, top: y, width: bx.w - 72, height: chipH, backgroundColor: CARD, border: `${hot ? 3 : 1}px solid ${hot ? ACC : BORDER}`, borderRadius: 16, boxSizing: 'border-box', display: 'flex', alignItems: 'center', padding: '0 26px', fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 42 : 44, color: hot ? ACC : INK, opacity: Math.min(1, g * 3)}}>
        {txt}
      </div>
    );
  };
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={{position: 'absolute', right: B.pt ? 1080 - B.r : 1920 - SAFE.r, top: B.y + (B.pt ? 6 : 76), opacity: win(p, 0.04, 0.09)}}>
        <Chip text={data.date} size={B.pt ? 22 : 24} />
      </div>
      <div style={{position: 'absolute', left: testBox.x, top: testBox.y, width: testBox.w, height: testBox.h, backgroundColor: INK, borderRadius: 18, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: '0 30px', boxSizing: 'border-box', opacity: test, transform: `scale(${0.96 + 0.04 * test})`}}>
        <span style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 46 : 50, lineHeight: 1.1, color: STAGE}}>{data.test}</span>
      </div>
      {bins.map((bx, i) => (
        <div key={i} style={{position: 'absolute', left: bx.x, top: bx.y, width: bx.w, height: bx.h, border: `2px ${i === 0 ? 'solid' : 'dashed'} ${i === 0 ? ACC : RULE}`, borderRadius: 22, boxSizing: 'border-box', backgroundColor: i === 0 ? '#FBF1EC' : 'transparent', opacity: binsIn}}>
          <div style={{position: 'absolute', left: 36, top: B.pt ? 30 : 36, fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 26 : 28, fontWeight: 700, letterSpacing: '.14em', color: i === 0 ? ACC : MUTE}}>{(i === 0 ? data.yesHead : data.noHead).toUpperCase()}</div>
        </div>
      ))}
      {data.yes.map((t, k) => item(t, yesAt[k] ?? 0.3, 0, k, true))}
      {data.no.map((t, k) => item(t, noAt[k] ?? 0.6 + k * 0.1, 1, k, false))}
      <Source B={B} source={data.source} opacity={win(p, 0.86, 0.92)} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B04 — InvReach: reach rings (your post · followers · new audiences). On the unlabeled
   post the outer ring goes dark (accent label); steps stack: one post → the whole profile →
   you're notified → two ways back. No threshold prop (not reported).
   ═══════════════════════════════════════════════════════════════════════════ */
export type InvReachData = {slideMeta: string; title: string; core: string; inner: string; outer: string; cut: string; steps: {when: string; then: string}[]; notify: string; fixes: string[]; source: string};

export const InvReach: React.FC<{data: InvReachData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const rings = win(p, 0.04, 0.12);
  const cut = win(p, 0.16, 0.24);
  const stepAt = [0.12, 0.46];
  const notifyAt = 0.72;
  const fixAt = [0.84, 0.92];
  const W = B.pt ? 1080 : 1920;
  const H = B.pt ? 1920 : 1080;
  const cx = B.pt ? B.x + B.w / 2 : B.x + 330;
  const cy = B.pt ? B.y + 430 : B.y + 530;
  const R = B.pt ? 200 : 280;
  const r = B.pt ? 125 : 175;
  const c0 = B.pt ? 60 : 78;
  const col = B.pt ? {x: B.x, y: B.y + 690, w: B.w} : {x: B.x + 760, y: B.y + 200, w: B.w - 760};
  const stepH = B.pt ? 150 : 168;
  const gap = B.pt ? 18 : 24;
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <circle cx={cx} cy={cy} r={R} fill={cut > 0.02 ? '#ECE8DF' : '#E4DFD2'} stroke={cut > 0.02 ? ACC : RULE} strokeWidth={4} strokeDasharray={cut > 0.02 ? '14 12' : '0'} opacity={rings} />
        <circle cx={cx} cy={cy} r={r} fill="#D9D3C4" opacity={rings} />
        <circle cx={cx} cy={cy} r={c0} fill={INK} opacity={rings} />
      </svg>
      <div style={{position: 'absolute', left: cx - c0, top: cy - 20, width: 2 * c0, textAlign: 'center', fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 22 : 24, fontWeight: 600, color: STAGE, opacity: rings}}>{data.core}</div>
      <div style={{position: 'absolute', left: cx - r, top: cy + c0 + (B.pt ? 10 : 22), width: 2 * r, textAlign: 'center', fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 30 : 36, color: INK, opacity: rings}}>{data.inner}</div>
      <div style={{position: 'absolute', left: cx - R, top: cy - R + (B.pt ? 22 : 34), width: 2 * R, textAlign: 'center', fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 30 : 36, color: INK, opacity: rings * (1 - 0.6 * cut), textDecoration: cut > 0.5 ? 'line-through' : 'none'}}>{data.outer}</div>
      <div style={{position: 'absolute', left: B.pt ? B.x : cx - R, top: cy + R + (B.pt ? 12 : 16), width: B.pt ? B.w : 2 * R, textAlign: 'center', fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 26 : 28, whiteSpace: 'nowrap', fontWeight: 700, color: ACC, opacity: cut}}>{data.cut}</div>
      <div style={{position: 'absolute', left: col.x, top: col.y, width: col.w, display: 'flex', flexDirection: 'column', gap}}>
        {data.steps.map((s, i) => {
          const g = win(p, stepAt[i] ?? 0.2, (stepAt[i] ?? 0.2) + 0.06);
          return (
            <div key={i} style={{height: stepH, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 18, boxSizing: 'border-box', padding: B.pt ? '18px 26px' : '24px 32px', display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 10, opacity: g, transform: `translateX(${(1 - g) * 40}px)`}}>
              <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 28 : 30, color: MUTE}}>{s.when}</div>
              <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 42 : 48, lineHeight: 1.08, color: INK}}>→ {s.then}</div>
            </div>
          );
        })}
        <div style={{height: stepH, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 18, boxSizing: 'border-box', padding: B.pt ? '18px 26px' : '24px 32px', display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 14, opacity: win(p, notifyAt, notifyAt + 0.06)}}>
          <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 28 : 30, color: MUTE}}>🔔 {data.notify}</div>
          <div style={{display: 'flex', gap: 16, flexWrap: 'wrap'}}>
            {data.fixes.map((f, i) => (
              <span key={i} style={{opacity: win(p, fixAt[i] ?? 0.8, (fixAt[i] ?? 0.8) + 0.05)}}><Tag text={f} size={B.pt ? 26 : 28} icon="↺" /></span>
            ))}
          </div>
        </div>
      </div>
      <Source B={B} source={data.source} opacity={win(p, 0.9, 0.95)} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B05 — InvCamera: a photo is cropped (frame brackets close in) and brightened; both edits
   tick "still counts"; the CAPTURED WITH A CAMERA badge stamps on (accent).
   ═══════════════════════════════════════════════════════════════════════════ */
export type InvCameraData = {slideMeta: string; title: string; badge: string; covers: string; editsHead: string; edits: string[]; source: string};

export const InvCamera: React.FC<{data: InvCameraData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const badge = win(p, 0.26, 0.33);
  const crop = win(p, 0.7, 0.78);
  const bright = win(p, 0.84, 0.92);
  const ph = B.pt ? {x: B.x, y: B.y + 230, w: B.w, h: 600} : {x: B.x, y: B.y + 200, w: 900, h: 640};
  const col = B.pt ? {x: B.x, y: B.y + 880, w: B.w} : {x: B.x + 1000, y: B.y + 230, w: B.w - 1000};
  const inset = 40 * crop;
  const br = (pos: React.CSSProperties) => <div style={{position: 'absolute', width: 70, height: 70, ...pos}} />;
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={{position: 'absolute', left: ph.x, top: ph.y, opacity: win(p, 0.04, 0.1)}}>
        <Photo w={ph.w} h={ph.h} bright={bright} />
        <div style={{position: 'absolute', left: inset, top: inset, right: inset, bottom: inset, opacity: win(p, 0.68, 0.72)}}>
          {br({left: 0, top: 0, borderLeft: `6px solid ${INK}`, borderTop: `6px solid ${INK}`})}
          {br({right: 0, top: 0, borderRight: `6px solid ${INK}`, borderTop: `6px solid ${INK}`})}
          {br({left: 0, bottom: 0, borderLeft: `6px solid ${INK}`, borderBottom: `6px solid ${INK}`})}
          {br({right: 0, bottom: 0, borderRight: `6px solid ${INK}`, borderBottom: `6px solid ${INK}`})}
        </div>
        <div style={{position: 'absolute', left: 30, top: 30, opacity: badge, transform: `scale(${1.25 - 0.25 * badge})`, transformOrigin: 'left top'}}>
          <Tag text={data.badge} hot size={B.pt ? 32 : 34} icon="◉" />
        </div>
      </div>
      <div style={{position: 'absolute', left: col.x, top: col.y, width: col.w}}>
        <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 46 : 52, lineHeight: 1.12, color: INK, opacity: win(p, 0.4, 0.46)}}>{data.covers}</div>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 24 : 26, fontWeight: 700, letterSpacing: '.14em', color: MUTE, marginTop: B.pt ? 30 : 50, marginBottom: 18, opacity: win(p, 0.6, 0.64), borderBottom: `2px solid ${RULE}`, paddingBottom: 10}}>{data.editsHead.toUpperCase()}</div>
        {data.edits.map((e, i) => {
          const at = [0.7, 0.84][i] ?? 0.9;
          const g = win(p, at, at + 0.06);
          return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 20, marginBottom: 18, opacity: g}}>
              <div style={{width: 40, height: 40, borderRadius: 10, backgroundColor: INK, color: CARD, fontFamily: CLAUDE_FONT.ui, fontSize: 24, fontWeight: 700, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>✓</div>
              <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 44 : 50, color: INK}}>{e}</div>
            </div>
          );
        })}
      </div>
      <Source B={B} source={data.source} opacity={win(p, 0.86, 0.92)} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B06 — InvPage: on Facebook the old label is struck and the new one sets; two Pages run
   distribution bars — the proactive one holds, the unlabeled one shrinks (accent).
   Bars carry NO values (REQUIRED note).
   ═══════════════════════════════════════════════════════════════════════════ */
export type InvPageData = {slideMeta: string; title: string; scope: string; oldLabel: string; newLabel: string; pages: {who: string; outcome: string}[]; note: string; source: string};

export const InvPage: React.FC<{data: InvPageData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const strike = win(p, 0.34, 0.4);
  const nl = win(p, 0.38, 0.45);
  const rowsIn = [win(p, 0.58, 0.64), win(p, 0.76, 0.81)];
  const shrink = win(p, 0.82, 0.93);
  const swap = B.pt ? {x: B.x, y: B.y + 220, w: B.w, h: 260} : {x: B.x, y: B.y + 200, w: B.w, h: 170};
  const rowY = (i: number) => B.pt ? B.y + 540 + i * 300 : B.y + 410 + i * 214;
  const rowH = B.pt ? 270 : 190;
  const barW = B.pt ? B.w - 60 : 1000;
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={{position: 'absolute', left: swap.x, top: swap.y, width: swap.w, height: swap.h, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 20, boxSizing: 'border-box', padding: B.pt ? '24px 30px' : '0 40px', display: 'flex', flexDirection: B.pt ? 'column' : 'row', alignItems: B.pt ? 'flex-start' : 'center', justifyContent: B.pt ? 'center' : 'flex-start', gap: B.pt ? 16 : 40, opacity: win(p, 0.04, 0.1)}}>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 26 : 28, color: MUTE, width: B.pt ? 'auto' : 420, lineHeight: 1.25}}>{data.scope}</div>
        <div style={{display: 'flex', alignItems: 'center', gap: 28}}>
          <span style={{position: 'relative', display: 'inline-block', opacity: 1 - 0.5 * strike}}>
            <Tag text={data.oldLabel} size={B.pt ? 30 : 32} />
            <span style={{position: 'absolute', left: -6, top: '50%', height: 5, width: `calc(${(strike * 100).toFixed(1)}% + 12px)`, backgroundColor: INK}} />
          </span>
          <span style={{fontFamily: CLAUDE_FONT.ui, fontSize: 40, color: INK, opacity: nl}}>→</span>
          <span style={{opacity: nl, transform: `scale(${1.15 - 0.15 * nl})`, display: 'inline-block'}}><Tag text={data.newLabel} size={B.pt ? 30 : 32} icon="◆" /></span>
        </div>
      </div>
      {data.pages.map((pg, i) => {
        const g = rowsIn[i] ?? 1;
        const hot = i === 1;
        const fill = hot ? 1 - 0.55 * shrink : 1;
        return (
          <div key={i} style={{position: 'absolute', left: B.x, top: rowY(i), width: B.w, height: rowH, backgroundColor: CARD, border: `${hot && shrink > 0.05 ? 3 : 1}px solid ${hot && shrink > 0.05 ? ACC : BORDER}`, borderRadius: 20, boxSizing: 'border-box', padding: B.pt ? '26px 30px' : '28px 40px', opacity: g, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: B.pt ? 18 : 16}}>
            <div style={{display: 'flex', alignItems: 'center', gap: 18}}>
              <div style={{width: 48, height: 48, borderRadius: 12, backgroundColor: INK, opacity: 0.25}} />
              <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 42 : 46, color: INK}}>{pg.who}</div>
            </div>
            <div style={{display: 'flex', flexDirection: B.pt ? 'column' : 'row', alignItems: B.pt ? 'flex-start' : 'center', gap: B.pt ? 14 : 34}}>
              <div style={{width: barW, height: 30, borderRadius: 15, border: `2px dashed ${RULE}`, boxSizing: 'border-box', position: 'relative'}}>
                <div style={{position: 'absolute', left: -2, top: -2, height: 30, width: `${(fill * 100).toFixed(1)}%`, borderRadius: 15, backgroundColor: hot && shrink > 0.05 ? ACC : INK, opacity: hot ? 1 : 0.7}} />
              </div>
              <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 30 : 32, fontWeight: 600, color: hot && shrink > 0.05 ? ACC : INK, whiteSpace: 'nowrap', opacity: hot ? win(p, 0.86, 0.9) : win(p, 0.64, 0.7)}}>{pg.outcome}</div>
            </div>
          </div>
        );
      })}
      <Aside B={B} text={data.note} opacity={win(p, 0.9, 0.94)} />
      <Source B={B} source={data.source} opacity={win(p, 0.92, 0.96)} />
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B07 — InvCost: "not a ban" chip; two cards — REMOVAL (a post with an X, struck: not this)
   vs INVISIBILITY (the post stays for followers but fades for new viewers — accent).
   ═══════════════════════════════════════════════════════════════════════════ */
export type InvCostData = {slideMeta: string; title: string; notBan: string; notHead: string; notLine: string; isHead: string; isLine: string; followers: string; newViewers: string};

export const InvCost: React.FC<{data: InvCostData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const ban = win(p, 0.06, 0.12);
  const left = win(p, 0.66, 0.7);
  const leftStrike = win(p, 0.7, 0.74);
  const right = win(p, 0.72, 0.77);
  const fade = win(p, 0.86, 0.96);
  const cards = B.pt
    ? [{x: B.x, y: B.y + 330, w: B.w, h: 380}, {x: B.x, y: B.y + 740, w: B.w, h: 540}]
    : [{x: B.x, y: B.y + 300, w: 760, h: 600}, {x: B.x + 840, y: B.y + 300, w: 888, h: 600}];
  const thumb = B.pt ? 270 : 350;
  return (
    <Stage B={B}>
      <Head B={B} meta={data.slideMeta} title={data.title} p={p} />
      <div style={{position: 'absolute', left: B.x, top: B.y + (B.pt ? 230 : 200), opacity: ban}}>
        <Tag text={data.notBan} size={B.pt ? 30 : 32} icon="✓" />
      </div>
      {/* removal — not this */}
      <div style={{position: 'absolute', left: cards[0].x, top: cards[0].y, width: cards[0].w, height: cards[0].h, backgroundColor: CARD, border: `1px solid ${BORDER}`, borderRadius: 22, boxSizing: 'border-box', padding: B.pt ? 30 : 40, opacity: left * (1 - 0.35 * leftStrike), display: 'flex', flexDirection: B.pt ? 'row' : 'column', gap: B.pt ? 30 : 30, alignItems: B.pt ? 'center' : 'flex-start'}}>
        <div style={{position: 'relative', flexShrink: 0}}>
          <Photo w={thumb} h={thumb} ghost={0.55} />
          <svg width={thumb} height={thumb} style={{position: 'absolute', left: 0, top: 0}}>
            <line x1={thumb * 0.2} y1={thumb * 0.2} x2={thumb * 0.8} y2={thumb * 0.8} stroke={INK} strokeWidth={8} />
            <line x1={thumb * 0.8} y1={thumb * 0.2} x2={thumb * 0.2} y2={thumb * 0.8} stroke={INK} strokeWidth={8} />
          </svg>
        </div>
        <div>
          <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 26 : 28, fontWeight: 700, letterSpacing: '.14em', color: MUTE}}>{data.notHead.toUpperCase()}</div>
          <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 46 : 52, color: INK, marginTop: 12, textDecoration: leftStrike > 0.5 ? 'line-through' : 'none'}}>{data.notLine}</div>
        </div>
      </div>
      {/* invisibility — this */}
      <div style={{position: 'absolute', left: cards[1].x, top: cards[1].y, width: cards[1].w, height: cards[1].h, backgroundColor: CARD, border: `3px solid ${ACC}`, borderRadius: 22, boxSizing: 'border-box', padding: B.pt ? 30 : 40, opacity: right}}>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 26 : 28, fontWeight: 700, letterSpacing: '.14em', color: ACC}}>{data.isHead.toUpperCase()}</div>
        <div style={{fontFamily: CLAUDE_FONT.serif, fontSize: B.pt ? 46 : 52, color: INK, marginTop: 12}}>{data.isLine}</div>
        <div style={{display: 'flex', gap: B.pt ? 30 : 40, marginTop: B.pt ? 28 : 40}}>
          {[0, 1].map((k) => (
            <div key={k} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14}}>
              <Photo w={thumb} h={thumb} ghost={k === 1 ? 0.85 * fade : 0} />
              <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: B.pt ? 26 : 28, color: k === 1 ? ACC : MUTE, fontWeight: 600, opacity: win(p, 0.8, 0.84)}}>{k === 0 ? data.followers : data.newViewers}</div>
            </div>
          ))}
        </div>
      </div>
    </Stage>
  );
};

/* ═══════════════════════════════════════════════════════════════════════════
   B08 — InvLimits: reported vs not reported (one source — TechCrunch — so one source
   line); REQUIRED falsifier.
   ═══════════════════════════════════════════════════════════════════════════ */
export type InvLimitsData = {slideMeta: string; title: string; knownHead: string; known: string[]; openHead: string; open: string[]; falsifier: string; source: string};

export const InvLimits: React.FC<{data: InvLimitsData}> = ({data}) => {
  const p = useP();
  const B = useBox();
  const panels = B.pt
    ? [{x: B.x, y: B.y + 210, w: B.w, h: 470}, {x: B.x, y: B.y + 700, w: B.w, h: 300}]
    : [{x: B.x, y: B.y + 200, w: 900, h: 520}, {x: B.x + 960, y: B.y + 200, w: 768, h: 520}];
  const kStep = B.pt ? 96 : 108;
  const oStep = B.pt ? 70 : 108;
  const panel = (i: number, head: string, items: string[], ats: number[], step: number, filled: boolean) => {
    const P = panels[i];
    return (
      <div style={{position: 'absolute', left: P.x, top: P.y, width: P.w, height: P.h, backgroundColor: filled ? CARD : 'transparent', border: filled ? `1px solid ${BORDER}` : `2px dashed ${RULE}`, borderRadius: 22, boxSizing: 'border-box', padding: B.pt ? '26px 30px' : '34px 40px', opacity: win(p, ats[0] - 0.04, ats[0])}}>
        <div style={{fontFamily: CLAUDE_FONT.ui, fontSize: 26, fontWeight: 700, letterSpacing: '.16em', color: MUTE, marginBottom: B.pt ? 18 : 24}}>{head.toUpperCase()}</div>
        {items.map((t, k) => (
          <div key={k} style={{height: step, display: 'flex', alignItems: 'center', gap: 20, opacity: win(p, ats[k] ?? 0.5, (ats[k] ?? 0.5) + 0.05)}}>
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
      {panel(0, data.knownHead, data.known, [0.06, 0.12, 0.18, 0.24], kStep, true)}
      {panel(1, data.openHead, data.open, [0.26, 0.36, 0.46], oStep, false)}
      <div style={{position: 'absolute', left: B.x, top: B.pt ? 1130 : SAFE.b - 210, width: B.w - (B.pt ? 0 : 220), fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: B.pt ? 44 : 50, lineHeight: 1.15, color: ACC, opacity: win(p, 0.62, 0.68)}}>{data.falsifier}</div>
      <Source B={B} source={data.source} opacity={win(p, 0.7, 0.76)} />
    </Stage>
  );
};
