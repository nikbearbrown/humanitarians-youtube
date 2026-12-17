import React from 'react';
import { AbsoluteFill, Img, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';

/**
 * RetinaHeart — concept beats for "What Your Eyes Say About Your Heart" (ai-explainer, claude-hai). Every component
 * lays itself out for 16:9 (1920x1080) or 9:16 (1080x1920) from useVideoConfig, so one component backs the landscape
 * id and its *916 id.
 *
 *   RetinaEye       a drawn eye; a camera flash; the view moves through the pupil to a drawn retina whose blood
 *                   vessels draw on; labels; "no needle · no blood test"; the word "oculomics"
 *   RetinaSignals   a 2018 study: the retina in the middle, its predictions (age, sex, smoking, blood pressure, heart
 *                   events) land one by one with their published numbers
 *   RetinaPipeline  an FDA record card, then the device's flow: photo + age + sex → AI model → statistical model →
 *                   low / moderate / high 10-year risk
 *   RetinaRows      icon rows (who it is for, how to use it) plus an optional quoted source card
 *   RetinaBars      a cohort stat and three bars that grow to the observed event rate of each risk group
 *   RetinaLimits    a c-index scale from chance to perfect; a calibration axis (predicted ÷ observed) with two ranges
 *   RetinaBloom     a quote card, then the retina with spokes to what it can estimate: cleared vs research stage
 *
 * The retina and eye are drawings (labelled "Illustration"), never photographs. Reveals are driven by `cues`
 * (seconds from the beat start), placed on the spoken phrases by make_sheet.py. Palette: the Claude fidelity palette;
 * terracotta is the one accent. Brand: the channel handle as ink serif TEXT, never a logo image. Icons come from
 * icons/svg (inner markup in `icons`), company marks from icons/logos (data URIs in `logos`).
 *
 * Type floor (GATE T, 1.9% of frame height): landscape sans >= 40, serif >= 50, caps labels >= 30;
 * portrait sans 72, serif 92, caps labels 52. Portrait content stays inside y 420-1660.
 */

const SERIF = CLAUDE_FONT.serif;
const SANS = CLAUDE_FONT.ui;
const OK = '#3F7D4E';
const OK_BG = '#E4EFE3';
const WARN = '#A44A32';
const ART = '#8E2244';   // drawn artery
const VEIN = '#7A1F3C';  // drawn vein

const base = {
  handle: z.string().default('@HumanitariansAI'),
  icons: z.record(z.string(), z.string()).default({}),
  logos: z.record(z.string(), z.string()).default({}),
  title: z.string().default(''),
  titleP: z.string().default(''),
  source: z.string().default(''),
  sourceP: z.string().default(''),
  cues: z.array(z.number()).default([]),
  durationSeconds: z.number().optional(),
};
type Base = { handle: string; icons: Record<string, string>; logos: Record<string, string>; title: string; titleP: string;
  source: string; sourceP: string; cues: number[] };

const Ctx = React.createContext<{ handle: string; icons: Record<string, string>; logos: Record<string, string> }>({ handle: '@HumanitariansAI', icons: {}, logos: {} });

function useClock() {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const portrait = height > width;
  const t = frame / fps;
  const reveal = (at: number | undefined, soft = false) =>
    at === undefined ? 1 : Math.min(1, spring({ frame: frame - Math.round(at * fps), fps,
      config: soft ? { damping: 30, stiffness: 80, mass: 1 } : { damping: 22, stiffness: 140, mass: 0.7 } }));
  const ramp = (a: number, b: number) => interpolate(t, [a, b], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return { frame, fps, width, height, portrait, t, reveal, ramp };
}

const Ico: React.FC<{ n: string; size: number; color?: string; sw?: number; style?: React.CSSProperties }> = ({ n, size, color = CLAUDE.INK, sw = 2, style }) => {
  const { icons } = React.useContext(Ctx);
  return <svg viewBox="0 0 24 24" width={size} height={size} fill="none" stroke={color} strokeWidth={sw} strokeLinecap="round"
    strokeLinejoin="round" style={{ flexShrink: 0, ...style }} dangerouslySetInnerHTML={{ __html: icons[n] ?? '' }} />;
};

const Logo: React.FC<{ n: string; w: number; h: number; style?: React.CSSProperties }> = ({ n, w, h, style }) => {
  const { logos } = React.useContext(Ctx);
  return logos[n] ? <Img src={logos[n]} style={{ width: w, height: h, objectFit: 'contain', flexShrink: 0, ...style }} /> : null;
};

const cardStyle: React.CSSProperties = { background: CLAUDE.CARD, border: `2px solid ${CLAUDE.BORDER}`, borderRadius: 22,
  boxShadow: '0 8px 24px rgba(61,57,41,0.08)', boxSizing: 'border-box' };

const Handle: React.FC = () => {
  const { handle } = React.useContext(Ctx);
  const { portrait } = useClock();
  return <div style={{ position: 'absolute', fontFamily: SERIF, color: CLAUDE.INK, lineHeight: 1, whiteSpace: 'nowrap',
    ...(portrait ? { left: 54, top: 100, fontSize: 86 } : { right: 96, bottom: 62, fontSize: 36 }) }}>{handle}</div>;
};

// Source line: lower left on 16:9 (beside the handle), bottom row on 9:16.
const Source: React.FC<{ text: string; textP?: string; o?: number }> = ({ text, textP, o = 1 }) => {
  const { portrait } = useClock();
  const s = portrait ? (textP || '') : text;
  if (!s) return null;
  return <div style={{ position: 'absolute', opacity: o, fontFamily: SANS, color: CLAUDE.INK_SOFT, lineHeight: 1.15,
    ...(portrait ? { left: 54, right: 54, top: 1690, fontSize: 52, letterSpacing: 2, textAlign: 'center' } : { left: 96, right: 560, bottom: 60, fontSize: 40 }) }}>{s}</div>;
};

const Stage: React.FC<{ title: string; titleP?: string; source?: string; sourceP?: string; srcO?: number; children?: React.ReactNode }> = ({ title, titleP, source = '', sourceP = '', srcO = 1, children }) => {
  const { portrait, reveal } = useClock();
  const o = reveal(0);
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      {portrait
        ? <div style={{ position: 'absolute', left: 54, right: 54, top: 236, opacity: o, fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK,
            lineHeight: 1.04, textAlign: 'center' }}>{titleP || title}</div>
        : <div style={{ position: 'absolute', left: 96, right: 96, top: 66, opacity: o, fontFamily: SERIF, fontSize: 64, color: CLAUDE.INK,
            lineHeight: 1.1 }}>{title}</div>}
      {children}
      <Source text={source} textP={sourceP} o={srcO} />
      <Handle />
    </AbsoluteFill>
  );
};

const withCtx = <T extends Base>(Inner: React.FC<T>): React.FC<T> => (props) => (
  <Ctx.Provider value={{ handle: props.handle ?? '@HumanitariansAI', icons: props.icons ?? {}, logos: props.logos ?? {} }}>
    <Inner {...props} />
  </Ctx.Provider>
);

const rise = (o: number, dy = 24): React.CSSProperties => ({ opacity: o, transform: `translateY(${(1 - o) * dy}px)` });

// ─────────────────────────────────────────────────────────────────────────────
// Drawings: the retina (fundus) and the eye. 1000x1000 viewBox; a right eye, so the optic disc sits to the right.

const VESSELS: { d: string; kind: 'a' | 'v'; w: number }[] = [
  { d: 'M640,470 C560,330 420,280 190,300', kind: 'a', w: 11 },
  { d: 'M640,530 C560,680 420,730 190,720', kind: 'a', w: 11 },
  { d: 'M655,458 C585,295 430,232 170,246', kind: 'v', w: 15 },
  { d: 'M655,542 C585,712 430,786 170,780', kind: 'v', w: 15 },
  { d: 'M672,478 C760,400 850,360 940,330', kind: 'a', w: 8 },
  { d: 'M672,522 C760,600 850,650 940,690', kind: 'a', w: 8 },
  { d: 'M690,490 C790,470 880,452 975,440', kind: 'v', w: 10 },
  { d: 'M690,510 C790,535 880,560 975,580', kind: 'v', w: 10 },
  { d: 'M455,297 C425,355 405,398 392,432', kind: 'a', w: 6 },
  { d: 'M455,722 C425,662 405,620 392,588', kind: 'a', w: 6 },
  { d: 'M330,282 C305,215 282,168 250,112', kind: 'v', w: 9 },
  { d: 'M330,742 C305,812 282,860 250,912', kind: 'v', w: 9 },
  { d: 'M540,382 C495,418 462,452 440,474', kind: 'a', w: 5 },
  { d: 'M540,640 C495,605 462,572 440,548', kind: 'a', w: 5 },
  { d: 'M260,300 C220,350 190,390 120,420', kind: 'a', w: 6 },
  { d: 'M260,720 C220,670 190,630 120,600', kind: 'a', w: 6 },
];
export const FUNDUS_DISC = { x: 650, y: 500 };
export const FUNDUS_MACULA = { x: 380, y: 510 };

const Fundus: React.FC<{ id: string; left: number; top: number; size: number; draw?: number; o?: number; scale?: number }> = ({ id, left, top, size, draw = 1, o = 1, scale = 1 }) => (
  <svg viewBox="0 0 1000 1000" width={size} height={size} style={{ position: 'absolute', left, top, opacity: o,
    transform: `scale(${scale})`, transformOrigin: '50% 50%' }}>
    <defs>
      <radialGradient id={`${id}-g`} cx="45%" cy="50%" r="60%">
        <stop offset="0%" stopColor="#E2A6AC" /><stop offset="70%" stopColor="#D08492" /><stop offset="100%" stopColor="#B8687C" />
      </radialGradient>
      <radialGradient id={`${id}-m`} cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="#8A3A56" stopOpacity="0.75" /><stop offset="100%" stopColor="#8A3A56" stopOpacity="0" />
      </radialGradient>
      <clipPath id={`${id}-c`}><circle cx="500" cy="500" r="488" /></clipPath>
    </defs>
    <circle cx="500" cy="500" r="490" fill={`url(#${id}-g)`} />
    <g clipPath={`url(#${id}-c)`}>
      <circle cx={FUNDUS_MACULA.x} cy={FUNDUS_MACULA.y} r="95" fill={`url(#${id}-m)`} />
      {VESSELS.map((v, i) => (
        <path key={i} d={v.d} pathLength={1} fill="none" stroke={v.kind === 'a' ? ART : VEIN} strokeWidth={v.w} strokeLinecap="round"
          strokeDasharray="1 1" strokeDashoffset={1 - Math.max(0, Math.min(1, draw * 1.25 - i * 0.015))} />
      ))}
      <circle cx={FUNDUS_DISC.x} cy={FUNDUS_DISC.y} r="68" fill="#FBEBDD" />
      <circle cx={FUNDUS_DISC.x + 6} cy={FUNDUS_DISC.y} r="30" fill="#FFF7EF" />
    </g>
    <circle cx="500" cy="500" r="490" fill="none" stroke={CLAUDE.INK} strokeOpacity="0.25" strokeWidth="6" />
  </svg>
);

const EyeDrawing: React.FC<{ left: number; top: number; size: number; o?: number; scale?: number }> = ({ left, top, size, o = 1, scale = 1 }) => (
  <svg viewBox="0 0 1000 1000" width={size} height={size} style={{ position: 'absolute', left, top, opacity: o,
    transform: `scale(${scale})`, transformOrigin: '50% 50%' }}>
    <path d="M60,500 Q500,150 940,500 Q500,850 60,500 Z" fill={CLAUDE.CARD} stroke={CLAUDE.INK} strokeWidth="12" strokeLinejoin="round" />
    <circle cx="500" cy="500" r="185" fill="#8C8270" />
    <circle cx="500" cy="500" r="185" fill="none" stroke={CLAUDE.INK} strokeWidth="8" />
    <circle cx="500" cy="500" r="82" fill={CLAUDE.INK} />
    <circle cx="555" cy="445" r="28" fill="#FFFFFF" />
  </svg>
);

const Tag: React.FC<{ text: string; size: number; style?: React.CSSProperties }> = ({ text, size, style }) => (
  <div style={{ fontFamily: SANS, fontSize: size, color: CLAUDE.INK_SOFT, letterSpacing: 2, textTransform: 'uppercase', ...style }}>{text}</div>
);

// ─────────────────────────────────────────────────────────────────────────────
// 1. RetinaEye — cues: [eye, flash, vessels, labels, noNeedle, oculomics]

export const retinaEyeSchema = z.object({
  ...base,
  vesselsLabel: z.string().default('blood vessels'),
  discLabel: z.string().default('optic disc'),
  chips: z.array(z.object({ icon: z.string(), t: z.string() })).default([]),
  term: z.string().default('oculomics'),
  termSub: z.string().default(''),
  termSubP: z.string().default(''),
});

const EyeInner: React.FC<z.infer<typeof retinaEyeSchema>> = ({ title, titleP, source, sourceP, vesselsLabel, discLabel, chips, term, termSub, termSubP, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const eyeIn = reveal(cues[0]);
  const zoom = ramp(cues[1] ?? 0, (cues[1] ?? 0) + 0.9);
  const flashO = interpolate(ramp(cues[1] ?? 0, (cues[1] ?? 0) + 0.6), [0, 0.3, 1], [0, 0.85, 0]);
  const draw = ramp(cues[2] ?? 0, (cues[2] ?? 0) + 2.2);
  const labIn = reveal(cues[3]);
  const termIn = reveal(cues[5]);
  const F = pv ? { left: 190, top: 480, size: 700 } : { left: 150, top: 175, size: 700 };
  const px = (p: { x: number; y: number }) => ({ x: F.left + p.x * F.size / 1000, y: F.top + p.y * F.size / 1000 });
  const disc = px(FUNDUS_DISC);
  const vessel = px({ x: 300, y: 268 });
  const lab = pv ? 52 : 40;
  return (
    <Stage title={title} titleP={titleP} source={source} sourceP={sourceP} srcO={eyeIn}>
      <EyeDrawing left={F.left} top={F.top} size={F.size} o={eyeIn * (1 - zoom)} scale={1 + 2.2 * zoom} />
      <Fundus id="eye" left={F.left} top={F.top} size={F.size} o={zoom} scale={0.35 + 0.65 * zoom} draw={draw} />
      <div style={{ position: 'absolute', left: F.left, top: F.top, width: F.size, height: F.size, borderRadius: '50%', background: '#FFFFFF', opacity: flashO }} />
      <svg width="100%" height="100%" style={{ position: 'absolute', inset: 0, opacity: labIn }}>
        <line x1={disc.x} y1={disc.y} x2={pv ? disc.x + 60 : F.left + F.size + 40} y2={pv ? F.top + F.size + 40 : disc.y} stroke={CLAUDE.INK} strokeWidth={3} />
        <line x1={vessel.x} y1={vessel.y} x2={pv ? vessel.x - 40 : F.left + F.size + 40} y2={pv ? F.top - 4 : F.top + 120} stroke={CLAUDE.INK} strokeWidth={3} />
      </svg>
      {pv ? <>
        <div style={{ position: 'absolute', left: disc.x - 40, top: F.top + F.size + 44, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, opacity: labIn }}>{discLabel}</div>
        <div style={{ position: 'absolute', left: 54, top: F.top - 8, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, opacity: labIn, lineHeight: 1, transform: 'translateY(-100%)' }}>{vesselsLabel}</div>
      </> : <>
        <div style={{ position: 'absolute', left: F.left + F.size + 56, top: disc.y - 28, fontFamily: SANS, fontSize: 44, color: CLAUDE.INK, opacity: labIn }}>{discLabel}</div>
        <div style={{ position: 'absolute', left: F.left + F.size + 56, top: F.top + 92, fontFamily: SANS, fontSize: 44, color: CLAUDE.INK, opacity: labIn }}>{vesselsLabel}</div>
      </>}
      <Tag text="Illustration" size={lab} style={pv ? { position: 'absolute', left: 54, top: 1250, opacity: zoom } : { position: 'absolute', left: F.left, top: F.top + F.size + 8, opacity: zoom }} />
      {/* chips + the term */}
      {pv
        ? <div style={{ position: 'absolute', left: 54, right: 54, top: 1360, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 22 }}>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 14, ...rise(reveal(cues[4])) }}>
              {chips.map((c, i) => <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 16, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, whiteSpace: 'nowrap' }}>
                <Ico n={c.icon} size={76} sw={2} />{c.t}</div>)}
            </div>
            <div style={{ fontFamily: SERIF, fontSize: 110, color: CLAUDE.INK, lineHeight: 1, ...rise(termIn) }}>{term}.</div>
                      </div>
        : <div style={{ position: 'absolute', left: 1250, right: 96, top: 400, display: 'flex', flexDirection: 'column', gap: 34 }}>
            {chips.map((c, i) => <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 22, fontFamily: SANS, fontSize: 54, color: CLAUDE.INK,
              ...rise(reveal((cues[4] ?? 0) + i * 0.5)) }}><Ico n={c.icon} size={64} sw={2} />{c.t}</div>)}
            <div style={{ marginTop: 40, ...rise(termIn) }}>
              <div style={{ fontFamily: SERIF, fontSize: 96, color: CLAUDE.INK, lineHeight: 1 }}>{term}.</div>
              <div style={{ fontFamily: SANS, fontSize: 42, color: CLAUDE.INK_SOFT, marginTop: 16, lineHeight: 1.25 }}>{termSub}</div>
            </div>
          </div>}
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 2. RetinaSignals — cues: [study, card 0..n-1]

export const retinaSignalsSchema = z.object({
  ...base,
  logo: z.string().default(''),
  study: z.string().default(''),
  studyP: z.string().default(''),
  cards: z.array(z.object({ icon: z.string(), label: z.string(), value: z.string(), sub: z.string().default(''), labelP: z.string().default('') })).default([]),
  note: z.string().default(''),
  noteP: z.string().default(''),
});

const SignalsInner: React.FC<z.infer<typeof retinaSignalsSchema>> = ({ title, titleP, source, sourceP, logo, study, studyP, cards, note, noteP, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const sIn = reveal(cues[0]);
  const draw = ramp(cues[0] ?? 0, (cues[0] ?? 0) + 1.6);
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={sIn}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 420, display: 'flex', alignItems: 'center', gap: 36, ...rise(sIn) }}>
          <Fundus id="sig" left={0} top={0} size={300} draw={draw} o={1} />
          <div style={{ width: 300, height: 300, flexShrink: 0 }} />
          <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
            {logo && <Logo n={logo} w={300} h={100} style={{ objectPosition: 'left center' }} />}
            <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.1 }}>{studyP || study}</div>
          </div>
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 770, display: 'flex', flexDirection: 'column', gap: 26 }}>
          {cards.map((c, i) => (
            <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 24, ...rise(reveal(cues[1 + i])) }}>
              <Ico n={c.icon} size={80} sw={2} />
              <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, flex: 1, lineHeight: 1.05 }}>{c.labelP || c.label}</div>
              <div style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK, lineHeight: 1, whiteSpace: 'nowrap' }}>{c.value}</div>
            </div>
          ))}
          {noteP && <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, lineHeight: 1.15, marginTop: 6, opacity: reveal(cues[1 + cards.length]) }}>{noteP}</div>}
        </div>
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={sIn}>
      <div style={{ position: 'absolute', left: 96, top: 200, width: 560, ...rise(sIn) }}>
        <Fundus id="sig" left={40} top={0} size={480} draw={draw} />
        <div style={{ position: 'absolute', top: 500, left: 0, width: 560, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14 }}>
          {logo && <Logo n={logo} w={260} h={86} />}
          <div style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.INK, textAlign: 'center', lineHeight: 1.2 }}>{study}</div>
        </div>
      </div>
      <div style={{ position: 'absolute', left: 740, right: 96, top: 196, display: 'flex', flexDirection: 'column', gap: 20 }}>
        {cards.map((c, i) => (
          <div key={i} style={{ ...cardStyle, display: 'flex', alignItems: 'center', gap: 26, padding: '14px 30px', ...rise(reveal(cues[1 + i])) }}>
            <Ico n={c.icon} size={56} sw={2} />
            <div style={{ flex: 1, fontFamily: SANS, fontSize: 44, color: CLAUDE.INK, lineHeight: 1.15 }}>
              <span style={{ fontWeight: 600 }}>{c.label}</span>
              {c.sub && <span style={{ fontSize: 40, color: CLAUDE.INK_SOFT, marginLeft: 16 }}>{c.sub}</span>}
            </div>
            <div style={{ fontFamily: SERIF, fontSize: 72, color: CLAUDE.INK, lineHeight: 1, whiteSpace: 'nowrap' }}>{c.value}</div>
          </div>
        ))}
        {note && <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, lineHeight: 1.2, opacity: reveal(cues[1 + cards.length]) }}>{note}</div>}
      </div>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 3. RetinaPipeline — cues: [record, photo, ageSex, ai, stat, out 0..2]

export const retinaPipelineSchema = z.object({
  ...base,
  record: z.array(z.string()).default([]),
  recordP: z.array(z.string()).default([]),
  logo: z.string().default(''),
  inputs: z.array(z.string()).default(['Color fundus photo', 'Age', 'Sex']),
  inputsP: z.array(z.string()).default([]),
  models: z.array(z.object({ head: z.string(), sub: z.string(), subP: z.string().default('') })).default([]),
  outTitle: z.string().default(''),
  outTitleP: z.string().default(''),
  outs: z.array(z.object({ label: z.string(), range: z.string() })).default([]),
});

const Arrow: React.FC<{ x1: number; y1: number; x2: number; y2: number; o: number }> = ({ x1, y1, x2, y2, o }) => {
  const ang = Math.atan2(y2 - y1, x2 - x1);
  const h = 18;
  const p1 = `${x2 - h * Math.cos(ang - 0.45)},${y2 - h * Math.sin(ang - 0.45)}`;
  const p2 = `${x2 - h * Math.cos(ang + 0.45)},${y2 - h * Math.sin(ang + 0.45)}`;
  return (
    <svg width="100%" height="100%" style={{ position: 'absolute', inset: 0, opacity: o, overflow: 'visible' }}>
      <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={CLAUDE.INK} strokeWidth={4} strokeLinecap="round" />
      <polygon points={`${x2},${y2} ${p1} ${p2}`} fill={CLAUDE.INK} />
    </svg>
  );
};

const PipelineInner: React.FC<z.infer<typeof retinaPipelineSchema>> = ({ title, titleP, source, sourceP, record, recordP, logo, inputs, inputsP, models, outTitle, outTitleP, outs, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const rIn = reveal(cues[0]), pIn = reveal(cues[1]), asIn = reveal(cues[2]), aiIn = reveal(cues[3]), stIn = reveal(cues[4]);
  const draw = ramp(cues[1] ?? 0, (cues[1] ?? 0) + 1.4);
  const outIn = (i: number) => reveal(cues[5 + i]);
  const tone = (i: number) => (i === 2 ? CLAUDE.SPARK : CLAUDE.INK_SOFT);
  if (pv) {
    const ins = inputsP.length ? inputsP : inputs;
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={rIn}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 400, ...cardStyle, padding: '16px 30px', ...rise(rIn) }}>
          {(recordP.length ? recordP : record).map((l, i) => <div key={i} style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 20,
            fontFamily: SANS, fontSize: 72, fontWeight: i === 0 ? 600 : 400, color: i === 0 ? CLAUDE.INK : CLAUDE.INK_SOFT, lineHeight: 1.12 }}>
            {l}{i === 0 && logo && <Logo n={logo} w={300} h={50} style={{ objectPosition: 'right center' }} />}</div>)}
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 700, display: 'flex', alignItems: 'center', gap: 28 }}>
          <div style={{ position: 'relative', width: 170, height: 170, flexShrink: 0, opacity: pIn }}><Fundus id="pipe" left={0} top={0} size={170} draw={draw} /></div>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 4 }}>
            <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, opacity: pIn }}>{ins[0]}</div>
            <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, opacity: asIn }}>+ {ins.slice(1).join(' + ')}</div>
          </div>
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 900, ...cardStyle, padding: '14px 28px' }}>
          {models.map((m, i) => (
            <div key={i} style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.15, ...rise(i === 0 ? aiIn : stIn) }}>
              <span style={{ fontWeight: 600 }}>{m.head}</span> {m.subP || m.sub}</div>
          ))}
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 1215, opacity: outIn(0) }}>
          <Tag text={outTitleP || outTitle} size={52} style={{ textAlign: 'center', marginBottom: 14 }} />
          <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
            {outs.map((o, i) => (
              <div key={i} style={{ ...cardStyle, borderLeft: `14px solid ${tone(i)}`, padding: '2px 30px', display: 'flex', alignItems: 'baseline', justifyContent: 'space-between', ...rise(outIn(i)) }}>
                <div style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK, lineHeight: 1.05 }}>{o.label}</div>
                <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT }}>{o.range}</div>
              </div>
            ))}
          </div>
        </div>
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={rIn}>
      <div style={{ position: 'absolute', left: 96, right: 96, top: 178, ...cardStyle, padding: '20px 34px', display: 'flex', alignItems: 'center', gap: 40, ...rise(rIn) }}>
        {logo && <Logo n={logo} w={330} h={38} />}
        <div style={{ width: 2, height: 60, background: CLAUDE.BORDER }} />
        <div style={{ display: 'flex', gap: 34, flexWrap: 'wrap' }}>
          {record.map((l, i) => <div key={i} style={{ fontFamily: SANS, fontSize: 42, fontWeight: i === 0 ? 600 : 400, color: i === 0 ? CLAUDE.INK : CLAUDE.INK_SOFT }}>{l}</div>)}
        </div>
      </div>
      {/* inputs */}
      <div style={{ position: 'absolute', left: 96, top: 360, width: 400, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18 }}>
        <div style={{ position: 'relative', width: 300, height: 300, opacity: pIn }}><Fundus id="pipe" left={0} top={0} size={300} draw={draw} /></div>
        <div style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.INK, opacity: pIn }}>{inputs[0]}</div>
        <div style={{ display: 'flex', gap: 20, opacity: asIn }}>
          {inputs.slice(1).map((s, i) => <div key={i} style={{ ...cardStyle, padding: '10px 26px', fontFamily: SANS, fontSize: 44, color: CLAUDE.INK }}>+ {s}</div>)}
        </div>
      </div>
      <Arrow x1={510} y1={600} x2={590} y2={600} o={aiIn} />
      {/* models */}
      <div style={{ position: 'absolute', left: 600, top: 400, width: 520, display: 'flex', flexDirection: 'column', gap: 64 }}>
        {models.map((m, i) => (
          <div key={i} style={{ ...cardStyle, padding: '22px 30px', ...rise(i === 0 ? aiIn : stIn) }}>
            <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 46, color: CLAUDE.INK }}>{m.head}</div>
            <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, marginTop: 6, lineHeight: 1.2 }}>{m.sub}</div>
          </div>
        ))}
      </div>
      <Arrow x1={860} y1={604} x2={860} y2={658} o={stIn} />
      <Arrow x1={1130} y1={600} x2={1210} y2={600} o={outIn(0)} />
      {/* outputs */}
      <div style={{ position: 'absolute', left: 1220, right: 96, top: 350, display: 'flex', flexDirection: 'column', gap: 20 }}>
        <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, lineHeight: 1.2, opacity: outIn(0) }}>{outTitle}</div>
        {outs.map((o, i) => (
          <div key={i} style={{ ...cardStyle, borderLeft: `14px solid ${tone(i)}`, padding: '16px 28px', display: 'flex', alignItems: 'baseline', justifyContent: 'space-between', ...rise(outIn(i)) }}>
            <div style={{ fontFamily: SERIF, fontSize: 64, color: CLAUDE.INK, lineHeight: 1 }}>{o.label}</div>
            <div style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.INK_SOFT }}>{o.range}</div>
          </div>
        ))}
      </div>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 4. RetinaRows — cues: [row 0..n-1, quote]

export const retinaRowsSchema = z.object({
  ...base,
  rows: z.array(z.object({ icon: z.string().default(''), num: z.string().default(''), t: z.string(), sub: z.string().default(''),
    tP: z.string().default(''), subP: z.string().default('') })).default([]),
  quote: z.string().default(''),
  quoteP: z.string().default(''),
  quoteBy: z.string().default(''),
  quoteByP: z.string().default(''),
});

const RowsInner: React.FC<z.infer<typeof retinaRowsSchema>> = ({ title, titleP, source, sourceP, rows, quote, quoteP, quoteBy, quoteByP, cues }) => {
  const { portrait: pv, reveal } = useClock();
  const qIn = reveal(cues[rows.length]);
  const Badge: React.FC<{ r: { icon: string; num: string }; s: number }> = ({ r, s }) => r.num
    ? <div style={{ width: s, height: s, borderRadius: s / 2, background: CLAUDE.INK, color: CLAUDE.PAGE, fontFamily: SANS, fontWeight: 700,
        fontSize: s * 0.55, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0 }}>{r.num}</div>
    : <Ico n={r.icon} size={s} sw={2} />;
  if (pv) {
    const q = quoteP || quote;
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={reveal(cues[0])}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 430, display: 'flex', flexDirection: 'column', gap: 44 }}>
          {rows.map((r, i) => (
            <div key={i} style={{ display: 'flex', alignItems: 'flex-start', gap: 28, ...rise(reveal(cues[i])) }}>
              <Badge r={r} s={92} />
              <div>
                <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.08, whiteSpace: 'pre-line' }}>{r.tP || r.t}</div>
                {(r.subP) && <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, lineHeight: 1.1, marginTop: 6 }}>{r.subP}</div>}
              </div>
            </div>
          ))}
          {q && <div style={{ ...cardStyle, borderLeft: `12px solid ${CLAUDE.SPARK}`, padding: '24px 30px', ...rise(qIn) }}>
            <div style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK, lineHeight: 1.08 }}>{q}</div>
            {quoteByP && <Tag text={quoteByP} size={52} style={{ marginTop: 14 }} />}
          </div>}
        </div>
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={reveal(cues[0])}>
      <div style={{ position: 'absolute', left: 96, width: quote ? 920 : 1700, top: rows.some((r) => r.sub) ? 200 : 230, display: 'flex', flexDirection: 'column', gap: rows.some((r) => r.sub) ? 42 : 64 }}>
        {rows.map((r, i) => (
          <div key={i} style={{ display: 'flex', alignItems: 'flex-start', gap: 30, ...rise(reveal(cues[i])) }}>
            <Badge r={r} s={72} />
            <div>
              <div style={{ fontFamily: SANS, fontSize: 54, color: CLAUDE.INK, lineHeight: 1.15, whiteSpace: 'pre-line' }}>{r.t}</div>
              {r.sub && <div style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.INK_SOFT, lineHeight: 1.2, marginTop: 8 }}>{r.sub}</div>}
            </div>
          </div>
        ))}
      </div>
      {quote && <div style={{ position: 'absolute', left: 1090, right: 96, top: 240, ...cardStyle, borderLeft: `12px solid ${CLAUDE.SPARK}`, padding: '48px 50px', ...rise(qIn) }}>
        <div style={{ fontFamily: SERIF, fontSize: quote.length > 110 ? 52 : 64, color: CLAUDE.INK, lineHeight: 1.2 }}>{quote}</div>
        {quoteBy && <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, marginTop: 24, lineHeight: 1.2 }}>{quoteBy}</div>}
      </div>}
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 5. RetinaBars — cues: [cohort stats 0..n-1, bar 0..2]

export const retinaBarsSchema = z.object({
  ...base,
  stats: z.array(z.object({ n: z.string(), t: z.string(), tP: z.string().default('') })).default([]),
  chartTitle: z.string().default(''),
  chartTitleP: z.string().default(''),
  bars: z.array(z.object({ label: z.string(), v: z.number(), shown: z.string() })).default([]),
  vmax: z.number().default(25),
});

const BarsInner: React.FC<z.infer<typeof retinaBarsSchema>> = ({ title, titleP, source, sourceP, stats, chartTitle, chartTitleP, bars, vmax, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const ns = stats.length;
  const cIn = reveal(cues[ns]);
  const grow = (i: number) => ramp(cues[ns + i] ?? 0, (cues[ns + i] ?? 0) + 0.9);
  const tone = (i: number) => (i === bars.length - 1 ? CLAUDE.SPARK : CLAUDE.INK_SOFT);
  const fmtv = (b: { v: number; shown: string }, i: number) => (grow(i) >= 1 ? b.shown : `${(b.v * grow(i)).toFixed(1)}%`);
  const chart = (x: number, top: number, w: number, h: number, labS: number, valS: number, gap: number) => {
    const bw = (w - gap * (bars.length - 1)) / bars.length;
    return (
      <div style={{ position: 'absolute', left: x, top, width: w, height: h }}>
        <div style={{ position: 'absolute', left: 0, right: 0, bottom: labS * 1.6, height: 3, background: CLAUDE.INK, opacity: cIn }} />
        {bars.map((b, i) => {
          const bh = (h - labS * 1.6 - valS * 1.4) * (b.v / vmax) * grow(i);
          return (
            <div key={i} style={{ position: 'absolute', left: i * (bw + gap), width: bw, bottom: 0, height: h, opacity: reveal(cues[ns + i]) }}>
              <div style={{ position: 'absolute', left: bw * 0.12, width: bw * 0.76, bottom: labS * 1.6 + 3, height: bh, background: tone(i), borderRadius: '8px 8px 0 0' }} />
              <div style={{ position: 'absolute', left: 0, width: bw, bottom: labS * 1.6 + 3 + bh + 10, textAlign: 'center', fontFamily: SERIF, fontSize: valS, color: CLAUDE.INK, lineHeight: 1 }}>{fmtv(b, i)}</div>
              <div style={{ position: 'absolute', left: 0, width: bw, bottom: 0, textAlign: 'center', fontFamily: SANS, fontSize: labS, color: CLAUDE.INK, lineHeight: 1.2 }}>{b.label}</div>
            </div>
          );
        })}
      </div>
    );
  };
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={reveal(cues[0])}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 410, display: 'flex', flexWrap: 'wrap', gap: '18px 30px', justifyContent: 'center' }}>
          {stats.map((s, i) => (
            <div key={i} style={{ display: 'flex', alignItems: 'baseline', gap: 16, ...rise(reveal(cues[i])) }}>
              <span style={{ fontFamily: SERIF, fontSize: 100, color: CLAUDE.INK, lineHeight: 1 }}>{s.n}</span>
              <span style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT }}>{s.tP || s.t}</span>
            </div>
          ))}
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 800, textAlign: 'center', fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.12, opacity: cIn }}>{chartTitleP || chartTitle}</div>
        {chart(54, 960, 972, 680, 72, 100, 40)}
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={reveal(cues[0])}>
      <div style={{ position: 'absolute', left: 96, top: 210, width: 560, display: 'flex', flexDirection: 'column', gap: 34 }}>
        {stats.map((s, i) => (
          <div key={i} style={rise(reveal(cues[i]))}>
            <div style={{ fontFamily: SERIF, fontSize: 104, color: CLAUDE.INK, lineHeight: 1 }}>{s.n}</div>
            <div style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.INK_SOFT, lineHeight: 1.2, marginTop: 4 }}>{s.t}</div>
          </div>
        ))}
      </div>
      <div style={{ position: 'absolute', left: 740, top: 196, width: 1084, fontFamily: SANS, fontSize: 44, color: CLAUDE.INK, lineHeight: 1.2, opacity: cIn }}>{chartTitle}</div>
      {chart(740, 300, 1084, 660, 50, 80, 70)}
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 6. RetinaLimits — cues: [scale, marker, calibAxis, range 0..1, note]

export const retinaLimitsSchema = z.object({
  ...base,
  cLabel: z.string().default('c-index'),
  cValue: z.number().default(0.695),
  cShown: z.string().default('0.695'),
  cSub: z.string().default(''),
  lo: z.string().default('0.5 = chance'),
  hi: z.string().default('1.0 = perfect'),
  calTitle: z.string().default(''),
  calTitleP: z.string().default(''),
  ranges: z.array(z.object({ label: z.string(), a: z.number(), b: z.number(), shown: z.string(), verdict: z.string() })).default([]),
  exact: z.string().default('1.0 = exact'),
  note: z.string().default(''),
  noteP: z.string().default(''),
});

const LimitsInner: React.FC<z.infer<typeof retinaLimitsSchema>> = ({ title, titleP, source, sourceP, cLabel, cValue, cShown, cSub, lo, hi, calTitle, calTitleP, ranges, exact, note, noteP, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const sIn = reveal(cues[0]);
  const m = ramp(cues[1] ?? 0, (cues[1] ?? 0) + 1.2);
  const calIn = reveal(cues[2]);
  const nIn = reveal(cues[3 + ranges.length]);
  const L = pv ? { x: 90, w: 900, y: 560, lab: 60, val: 120, calY: 1020, rowH: 150, labS: 64 }
               : { x: 160, w: 1600, y: 330, lab: 42, val: 84, calY: 585, rowH: 128, labS: 44 };
  const cx = (v: number) => L.x + L.w * (v - 0.5) / 0.5;
  const AX0 = 0.4, AX1 = 1.4;
  const ax = (v: number) => L.x + L.w * (v - AX0) / (AX1 - AX0);
  const mv = 0.5 + (cValue - 0.5) * m;
  if (pv) {
    const P = { x: 90, w: 900, y: 600 };
    const pcx = (v: number) => P.x + P.w * (v - 0.5) / 0.5;
    const pax = (v: number) => P.x + P.w * (v - AX0) / (AX1 - AX0);
    const pmv = pcx(mv);
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={sIn}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 400, display: 'flex', alignItems: 'baseline', justifyContent: 'center', gap: 30, opacity: sIn }}>
          <span style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK }}>{cLabel}</span>
          <span style={{ fontFamily: SERIF, fontSize: 130, color: CLAUDE.INK, lineHeight: 1, opacity: reveal(cues[1]) }}>{m >= 1 ? cShown : mv.toFixed(3)}</span>
        </div>
        <div style={{ position: 'absolute', left: P.x, top: P.y, width: P.w, height: 18, borderRadius: 9, background: CLAUDE.PILL, opacity: sIn }} />
        <div style={{ position: 'absolute', left: P.x, top: P.y, width: Math.max(0, pmv - P.x), height: 18, borderRadius: 9, background: CLAUDE.INK_SOFT, opacity: sIn }} />
        <div style={{ position: 'absolute', left: pmv - 4, top: P.y - 34, width: 8, height: 86, background: CLAUDE.SPARK, opacity: reveal(cues[1]) }} />
        <div style={{ position: 'absolute', left: P.x, top: P.y + 60, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, opacity: sIn }}>{lo}</div>
        <div style={{ position: 'absolute', right: 1080 - P.x - P.w, top: P.y + 60, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, opacity: sIn }}>{hi}</div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 810, textAlign: 'center', fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, opacity: calIn, lineHeight: 1.1 }}>{calTitleP || calTitle}</div>
        {ranges.map((r, i) => {
          const y = 920 + i * 250;
          const last = i === ranges.length - 1;
          return (
            <div key={i} style={{ opacity: reveal(cues[3 + i]) }}>
              <div style={{ position: 'absolute', left: 54, right: 54, top: y, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, whiteSpace: 'nowrap', lineHeight: 1.1 }}>
                <b style={{ fontWeight: 600 }}>{r.label}</b> {r.shown}</div>
              <div style={{ position: 'absolute', left: P.x, width: P.w, top: y + 113, height: 14, borderRadius: 7, background: CLAUDE.PILL }} />
              <div style={{ position: 'absolute', left: pax(r.a), width: Math.max(24, pax(r.b) - pax(r.a)), top: y + 100, height: 40, borderRadius: 8,
                background: i === 0 ? CLAUDE.SPARK : CLAUDE.INK_SOFT }} />
              <div style={{ position: 'absolute', left: pax(1.0) - 2, top: y + 92, width: 4, height: 56, background: CLAUDE.INK, zIndex: 2 }} />
              <div style={{ position: 'absolute', top: y + 156, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, whiteSpace: 'nowrap', lineHeight: 1.1,
                ...(r.a < 1 ? { left: 54 } : { right: 54 }) }}>{r.verdict}</div>
              {last && <div style={{ position: 'absolute', left: pax(1.0) + 20, top: y + 156, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, whiteSpace: 'nowrap', lineHeight: 1.1, opacity: calIn }}>{exact}</div>}
            </div>
          );
        })}
        {noteP && <div style={{ position: 'absolute', left: 54, right: 54, top: 1450, display: 'flex', alignItems: 'center', gap: 20, justifyContent: 'center',
          fontFamily: SANS, fontSize: 72, color: WARN, lineHeight: 1.1, ...rise(nIn) }}><Ico n="alert-triangle" size={80} color={WARN} sw={2} />{noteP}</div>}
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={sIn}>
      {/* c-index scale */}
      <div style={{ position: 'absolute', left: L.x, top: L.y - (pv ? 140 : 120), fontFamily: SANS, fontSize: L.labS, color: CLAUDE.INK, opacity: sIn }}>{cLabel}</div>
      {cSub && <div style={{ position: 'absolute', right: 1920 - L.x - L.w, top: L.y - 120, fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, opacity: sIn }}>{cSub}</div>}
      <div style={{ position: 'absolute', left: L.x, top: L.y, width: L.w, height: 16, borderRadius: 8, background: CLAUDE.PILL, opacity: sIn }} />
      <div style={{ position: 'absolute', left: L.x, top: L.y, width: Math.max(0, cx(mv) - L.x), height: 16, borderRadius: 8, background: CLAUDE.INK_SOFT, opacity: sIn }} />
      <div style={{ position: 'absolute', left: cx(mv) - 3, top: L.y - 30, width: 6, height: 76, background: CLAUDE.SPARK, opacity: reveal(cues[1]) }} />
      <div style={{ position: 'absolute', left: cx(mv) - 200, width: 400, top: L.y - 30 - L.val * 1.05, textAlign: 'center', fontFamily: SERIF, fontSize: L.val, color: CLAUDE.INK, lineHeight: 1, opacity: reveal(cues[1]) }}>{m >= 1 ? cShown : mv.toFixed(3)}</div>
      <div style={{ position: 'absolute', left: L.x, top: L.y + 40, fontFamily: SANS, fontSize: L.lab, color: CLAUDE.INK_SOFT, opacity: sIn }}>{lo}</div>
      <div style={{ position: 'absolute', right: (pv ? 1080 : 1920) - L.x - L.w, top: L.y + 40, fontFamily: SANS, fontSize: L.lab, color: CLAUDE.INK_SOFT, opacity: sIn }}>{hi}</div>
      {/* calibration */}
      <div style={{ position: 'absolute', left: L.x, right: pv ? 54 : 96, top: L.calY - (pv ? 120 : 92), fontFamily: SANS, fontSize: L.labS, color: CLAUDE.INK, opacity: calIn, lineHeight: 1.1 }}>{pv ? (calTitleP || calTitle) : calTitle}</div>
      {ranges.map((_, i) => <div key={i} style={{ position: 'absolute', left: ax(1.0) - 2, top: L.calY + i * L.rowH + 50, width: 4, height: 58, background: CLAUDE.INK, opacity: calIn, zIndex: 2 }} />)}
      <div style={{ position: 'absolute', left: ax(1.0) - 200, width: 400, top: L.calY + (ranges.length - 1) * L.rowH + 112, textAlign: 'center', fontFamily: SANS, fontSize: L.lab, color: CLAUDE.INK_SOFT, opacity: calIn }}>{exact}</div>
      {ranges.map((r, i) => {
        const o = reveal(cues[3 + i]);
        const y = L.calY + i * L.rowH;
        return (
          <div key={i} style={{ opacity: o }}>
            <div style={{ position: 'absolute', left: L.x, top: y - 4, fontFamily: SANS, fontSize: 44, color: CLAUDE.INK, whiteSpace: 'nowrap' }}>
              <b style={{ fontWeight: 600 }}>{r.label}</b> {r.shown}<span style={{ color: CLAUDE.INK_SOFT, marginLeft: 24 }}>{r.verdict}</span></div>
            <div style={{ position: 'absolute', left: L.x, width: L.w, top: y + 72, height: 14, borderRadius: 7, background: CLAUDE.PILL }} />
            <div style={{ position: 'absolute', left: ax(r.a), width: Math.max(24, ax(r.b) - ax(r.a)), top: y + 62, height: 34, borderRadius: 8,
              background: i === 0 ? CLAUDE.SPARK : CLAUDE.INK_SOFT }} />
          </div>
        );
      })}
      {(pv ? (noteP || note) : note) && <div style={{ position: 'absolute', left: pv ? 54 : 96, right: pv ? 54 : 96, top: pv ? 1440 : 898, display: 'flex', alignItems: 'center', gap: 20,
        justifyContent: pv ? 'center' : 'flex-start', fontFamily: SANS, fontSize: pv ? 72 : 44, color: WARN, lineHeight: 1.1, ...rise(nIn) }}>
        <Ico n="alert-triangle" size={pv ? 80 : 52} color={WARN} sw={2} />{pv ? (noteP || note) : note}</div>}
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 7. RetinaBloom — cues: [quote, retina, spoke 0..n-1, research tag]

export const retinaBloomSchema = z.object({
  ...base,
  quote: z.string().default(''),
  quoteP: z.string().default(''),
  quoteBy: z.string().default(''),
  quoteByP: z.string().default(''),
  logo: z.string().default(''),
  spokes: z.array(z.object({ icon: z.string(), t: z.string(), status: z.enum(['cleared', 'research']) })).default([]),
  clearedLabel: z.string().default('FDA-cleared'),
  researchLabel: z.string().default('research stage'),
  researchSub: z.string().default(''),
  researchSubP: z.string().default(''),
});

const BloomInner: React.FC<z.infer<typeof retinaBloomSchema>> = ({ title, titleP, source, sourceP, quote, quoteP, quoteBy, quoteByP, logo, spokes, clearedLabel, researchLabel, researchSub, researchSubP, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const qIn = reveal(cues[0]);
  const fIn = reveal(cues[1]);
  const draw = ramp(cues[1] ?? 0, (cues[1] ?? 0) + 1.4);
  const rIn = reveal(cues[2 + spokes.length]);
  const status = (s: 'cleared' | 'research', size: number) => s === 'cleared'
    ? <span style={{ fontFamily: SANS, fontSize: size, letterSpacing: 2, textTransform: 'uppercase', color: OK, background: OK_BG, borderRadius: 999, padding: '4px 18px', whiteSpace: 'nowrap' }}>{clearedLabel}</span>
    : <span style={{ fontFamily: SANS, fontSize: size, letterSpacing: 2, textTransform: 'uppercase', color: CLAUDE.INK_SOFT, border: `3px dashed ${CLAUDE.GHOST}`, borderRadius: 999, padding: '2px 16px', whiteSpace: 'nowrap' }}>{researchLabel}</span>;
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={qIn}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 400, display: 'flex', flexDirection: 'column', gap: 44 }}>
          <div style={{ ...cardStyle, borderLeft: `12px solid ${CLAUDE.SPARK}`, padding: '22px 30px', ...rise(qIn) }}>
            <div style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK, lineHeight: 1.04 }}>{quoteP || quote}</div>
            <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 10, marginTop: 16 }}>
              {logo && <Logo n={logo} w={260} h={30} style={{ objectPosition: 'left center' }} />}
              {quoteByP && <Tag text={quoteByP} size={52} />}</div>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 20 }}>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 18, flex: 1 }}>
              {spokes.map((s, i) => (
                <div key={i} style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 6, ...rise(reveal(cues[2 + i])) }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 16, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, whiteSpace: 'nowrap', lineHeight: 1.1 }}><Ico n={s.icon} size={72} sw={2} />{s.t}</div>
                  <div>{status(s.status, 52)}</div>
                </div>
              ))}
            </div>
            <div style={{ position: 'relative', width: 200, height: 200, flexShrink: 0 }}><Fundus id="bloom" left={0} top={0} size={200} draw={draw} o={fIn} /></div>
          </div>
        </div>
        {researchSubP && <div style={{ position: 'absolute', left: 54, right: 54, top: 1540, textAlign: 'center', fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, lineHeight: 1.1, opacity: rIn }}>{researchSubP}</div>}
      </Stage>
    );
  }
  const C = { x: 1010, y: 600, r: 150 };
  const itemY = (i: number) => 290 + i * 150;
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={qIn}>
      <div style={{ position: 'absolute', left: 96, width: 680, top: 200, ...cardStyle, borderLeft: `12px solid ${CLAUDE.SPARK}`, padding: '34px 40px', ...rise(qIn) }}>
        <div style={{ fontFamily: SERIF, fontSize: 54, color: CLAUDE.INK, lineHeight: 1.18 }}>{quote}</div>
        {logo && <Logo n={logo} w={250} h={30} style={{ marginTop: 26, objectPosition: 'left center' }} />}
        <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, marginTop: 12, lineHeight: 1.2 }}>{quoteBy}</div>
      </div>
      {researchSub && <div style={{ position: 'absolute', left: 96, width: 680, top: 826, fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, lineHeight: 1.2, opacity: rIn }}>{researchSub}</div>}
      <Fundus id="bloom" left={C.x - C.r} top={C.y - C.r} size={C.r * 2} draw={draw} o={fIn} />
      {spokes.map((s, i) => {
        const o = reveal(cues[2 + i]);
        const y = itemY(i);
        return (
          <div key={i} style={{ opacity: o }}>
            <svg width="100%" height="100%" style={{ position: 'absolute', inset: 0 }}>
              <line x1={C.x + C.r * 0.92} y1={C.y + (y + 40 - C.y) * 0.35} x2={1225} y2={y + 40} stroke={CLAUDE.INK} strokeWidth={4}
                strokeDasharray={s.status === 'research' ? '12 10' : undefined} />
            </svg>
            <div style={{ position: 'absolute', left: 1240, right: 96, top: y, display: 'flex', flexDirection: 'column', gap: 10 }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 14, fontFamily: SANS, fontSize: 48, color: CLAUDE.INK, whiteSpace: 'nowrap' }}><Ico n={s.icon} size={54} sw={2} />{s.t}</div>
              <div>{status(s.status, 34)}</div>
            </div>
          </div>
        );
      })}
    </Stage>
  );
};

export const RetinaEye = withCtx(EyeInner);
export const RetinaSignals = withCtx(SignalsInner);
export const RetinaPipeline = withCtx(PipelineInner);
export const RetinaRows = withCtx(RowsInner);
export const RetinaBars = withCtx(BarsInner);
export const RetinaLimits = withCtx(LimitsInner);
export const RetinaBloom = withCtx(BloomInner);
