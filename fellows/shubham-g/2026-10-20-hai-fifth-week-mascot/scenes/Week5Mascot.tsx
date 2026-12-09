import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {z} from 'zod';
import {CLAUDE} from '../tokens/claude';
import {ACCENT, Card, INK, SANS, SERIF, SOFT, STAGE, useBeat} from './SocialAiVisibility';
import {LogoBug} from './ContentRepurpose';
import {Check} from './OneIntoTen';
import {SparkLine, ty} from './ContentPerformance';

/**
 * Week5Mascot.tsx — concept illustrations (C3) for the ai-explainer reel
 * "Week 5 Learning: Meet Our Mascot" (@Shubh & @HumanitariansAI).
 *
 * The Humanitarians AI mascot — a baby brown bear in a light blue tie — drawn as a
 * deterministic vector character (`MascotBear`), plus five scenes: logo vs character
 * (why a figure) → the character sheet (what each detail says) → the bear everywhere
 * (events to lyrical literacy videos) → the narrative shift → the character guide.
 *
 * Dual-aspect: every scene reads useVideoConfig() and lays out natively for 1920×1080
 * (SAFE) or 1080×1920 (SAFE916); Root.tsx registers `<Name>` and `<Name>916`. Portrait
 * type clears GATE T's floor (serif ≥ 92, sans ≥ 78) — shorter copy comes through the
 * vertical sheet's props. Checker lessons baked in: accent only on bars / underlines,
 * no number discs, hairline borders.
 *
 * The bear's own brown and light blue are the CHARACTER's colours (the subject of the
 * reel), not a second UI accent; terracotta stays the one accent per beat.
 */

const dur = {durationSeconds: z.number().default(14)};
const clamp01 = (v: number) => Math.min(1, Math.max(0, v));

// ── the character's palette ────────────────────────────────────────────────────
export const BEAR = {
  fur: '#8F5A36',
  furDark: '#7E4826',
  muzzle: '#E3C29E',
  inner: '#D9B48F',
  nose: '#24130A',
  tie: '#9CCDEB',
  tieDark: '#6FB1DC',
  collar: '#FFFFFF',
  cheek: '#F2B8A8',
};

/**
 * MascotBear — the baby brown bear in a light blue tie. viewBox 200×250, drawn to
 * `height` px. `wave` 0..1 raises the right paw (oscillating while > 0); `blink`
 * closes the eyes; `bob` adds a soft breathing scale. Pure function of props.
 */
export const MascotBear: React.FC<{height: number; frame?: number; wave?: number; blink?: boolean; bob?: boolean;
  style?: React.CSSProperties; opacity?: number}> = ({height, frame = 0, wave = 0, blink = false, bob = true, style, opacity = 1}) => {
  const w = height * 0.8;
  const breathe = bob ? 1 + 0.012 * Math.sin(frame / 14) : 1;
  const armLift = wave > 0 ? wave * (-128 + 14 * Math.sin(frame / 4)) : 0;
  const eyeRy = blink ? 1.2 : 8;
  return (
    <svg width={w} height={height} viewBox="0 0 200 250" style={{overflow: 'visible', opacity, ...style}}>
      <g transform={`translate(100 246) scale(1 ${breathe}) translate(-100 -246)`}>
        {/* feet */}
        <ellipse cx={68} cy={232} rx={26} ry={15} fill={BEAR.furDark} />
        <ellipse cx={132} cy={232} rx={26} ry={15} fill={BEAR.furDark} />
        <ellipse cx={68} cy={233} rx={13} ry={8} fill={BEAR.inner} />
        <ellipse cx={132} cy={233} rx={13} ry={8} fill={BEAR.inner} />
        {/* left arm */}
        <g transform="translate(58 156) rotate(22)">
          <ellipse cx={0} cy={26} rx={17} ry={30} fill={BEAR.furDark} />
        </g>
        {/* right arm (waves from the shoulder) */}
        <g transform={`translate(142 156) rotate(${-22 + armLift})`}>
          <ellipse cx={0} cy={26} rx={17} ry={30} fill={BEAR.furDark} />
          <ellipse cx={0} cy={48} rx={9} ry={8} fill={BEAR.inner} />
        </g>
        {/* body + belly */}
        <ellipse cx={100} cy={186} rx={58} ry={54} fill={BEAR.fur} />
        <ellipse cx={100} cy={196} rx={36} ry={34} fill={BEAR.muzzle} opacity={0.75} />
        {/* collar */}
        <path d="M 72 132 L 100 150 L 92 162 Z" fill={BEAR.collar} />
        <path d="M 128 132 L 100 150 L 108 162 Z" fill={BEAR.collar} />
        {/* light blue tie */}
        <path d="M 92 142 L 108 142 L 105 156 L 95 156 Z" fill={BEAR.tieDark} />
        <path d="M 95 156 L 105 156 L 113 200 L 100 214 L 87 200 Z" fill={BEAR.tie} />
        <path d="M 97 168 L 109 180 M 93 184 L 111 198" stroke={BEAR.tieDark} strokeWidth={3} strokeLinecap="round" />
        {/* ears */}
        <circle cx={48} cy={34} r={24} fill={BEAR.fur} />
        <circle cx={152} cy={34} r={24} fill={BEAR.fur} />
        <circle cx={48} cy={34} r={13} fill={BEAR.inner} />
        <circle cx={152} cy={34} r={13} fill={BEAR.inner} />
        {/* head */}
        <circle cx={100} cy={80} r={62} fill={BEAR.fur} />
        <ellipse cx={100} cy={104} rx={30} ry={22} fill={BEAR.muzzle} />
        <circle cx={62} cy={100} r={9} fill={BEAR.cheek} opacity={0.25} />
        <circle cx={138} cy={100} r={9} fill={BEAR.cheek} opacity={0.25} />
        {/* eyes */}
        <ellipse cx={76} cy={76} rx={7} ry={eyeRy} fill={BEAR.nose} />
        <ellipse cx={124} cy={76} rx={7} ry={eyeRy} fill={BEAR.nose} />
        {!blink && <circle cx={78.5} cy={73} r={2.4} fill="#FFFFFF" />}
        {!blink && <circle cx={126.5} cy={73} r={2.4} fill="#FFFFFF" />}
        {/* nose + smile */}
        <ellipse cx={100} cy={94} rx={11} ry={8} fill={BEAR.nose} />
        <path d="M 100 102 L 100 110 M 88 111 Q 100 122 112 111" fill="none" stroke={BEAR.nose} strokeWidth={3.5} strokeLinecap="round" />
      </g>
    </svg>
  );
};

/** blink every ~3.5 s for 4 frames, offset per instance */
const blinking = (frame: number, offset = 0) => (frame + offset) % 105 < 4;

/** A card with an optional accent bar along its top edge (the house-safe accent). */
const BarCard: React.FC<{style: React.CSSProperties; bar?: number; children?: React.ReactNode}> = ({style, bar = 0, children}) => (
  <Card style={{...style, position: 'absolute', boxSizing: 'border-box', overflow: 'hidden'}}>
    {bar > 0 && <div style={{position: 'absolute', left: 0, top: 0, height: 14, width: `${bar * 100}%`, background: ACCENT}} />}
    {children}
  </Card>
);

// ─────────────────────────────────────────────────────────────────────────────
// B02 — why a figure: a logo tells you who made it; a character gives you someone to follow
// ─────────────────────────────────────────────────────────────────────────────
export const logoVsCharacterSchema = z.object({
  ...dur,
  sparkLine: z.string().default('A face, not just a logo.'),
  logoTitle: z.string().default('A LOGO'),
  logoLine: z.string().default('tells you who made it'),
  logoAt: z.number().default(0.12),
  charTitle: z.string().default('A CHARACTER'),
  charLine: z.string().default('gives you someone to follow'),
  charAt: z.number().default(0.29),
  accentAt: z.number().default(0.48),
  line: z.string().default('People connect with a face.'),
  lineAt: z.number().default(0.84),
});
export type LogoVsCharacterProps = z.infer<typeof logoVsCharacterSchema>;

export const LogoVsCharacter: React.FC<LogoVsCharacterProps> = (props) => {
  const {portrait, S, pop, ramp, frame} = useBeat(props.durationSeconds);
  const T = ty(portrait);
  const l = pop(props.logoAt), c = pop(props.charAt), acc = ramp(props.accentAt, 0.08);
  const wave = clamp01(ramp(props.charAt, 0.05)) * (1 - ramp(props.accentAt + 0.15, 0.06));
  const top = portrait ? S.y + 260 : 160;
  const gap = portrait ? 40 : 50;
  const cw = portrait ? S.w : (S.w - gap) / 2;
  const ch = portrait ? 600 : 650;
  const cards = [
    {title: props.logoTitle, line: props.logoLine, t: l, kind: 'logo'},
    {title: props.charTitle, line: props.charLine, t: c, kind: 'bear'},
  ];
  return (
    <AbsoluteFill style={{background: STAGE}}>
      <SparkLine text={props.sparkLine} portrait={portrait} S={S} />
      {cards.map((k, i) => {
        const x = portrait ? S.x : S.x + i * (cw + gap);
        const y = portrait ? top + i * (ch + gap) : top;
        const artH = portrait ? 340 : 380;
        return (
          <BarCard key={i} bar={i === 1 ? acc : 0} style={{left: x, top: y, width: cw, height: ch, padding: portrait ? '40px 44px' : '44px 48px',
            opacity: 0.35 + 0.65 * k.t, transform: `translateY(${(1 - k.t) * 30}px)`, border: `3px solid ${CLAUDE.BORDER}`}}>
            <div style={{fontFamily: SANS, fontSize: T.sans, fontWeight: 700, letterSpacing: '0.08em', color: SOFT, lineHeight: 1}}>{k.title}</div>
            <div style={{height: artH, display: 'flex', alignItems: 'center', justifyContent: 'center', marginTop: 10}}>
              {k.kind === 'logo'
                ? <Img src={staticFile('hai-wordmark-outlined.svg')} style={{width: cw * 0.72, opacity: 0.9}} />
                : <MascotBear height={artH - 20} frame={frame} wave={wave} blink={blinking(frame)} />}
            </div>
            <div style={{fontFamily: SERIF, fontSize: portrait ? T.serif : 60, fontStyle: 'italic', color: INK, lineHeight: 1.05, textAlign: 'center',
              marginTop: portrait ? 0 : 20}}>{k.line}</div>
          </BarCard>
        );
      })}
      <div style={{position: 'absolute', left: S.x, width: S.w, top: portrait ? top + 2 * ch + gap + 50 : 880, textAlign: 'center', fontFamily: SERIF,
        fontSize: portrait ? T.serif : 66, fontWeight: 700, color: INK, lineHeight: 1.05, opacity: pop(props.lineAt)}}>{props.line}</div>
      <LogoBug portrait={portrait} />
    </AbsoluteFill>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// B03 — meet the bear: every detail says something
// ─────────────────────────────────────────────────────────────────────────────
export const bearCharacterSheetSchema = z.object({
  ...dur,
  sparkLine: z.string().default('Every detail says something.'),
  bearAt: z.number().default(0.0),
  traits: z.array(z.object({title: z.string(), why: z.string(), at: z.number()})).default([
    {title: 'Baby', why: 'still learning, like all of us', at: 0.08},
    {title: 'Brown bear', why: 'warm and protective', at: 0.41},
    {title: 'Light blue tie', why: 'calm, trustworthy, ready to work', at: 0.71},
  ]),
  accentIndex: z.number().default(2),
});
export type BearCharacterSheetProps = z.infer<typeof bearCharacterSheetSchema>;

export const BearCharacterSheet: React.FC<BearCharacterSheetProps> = (props) => {
  const {portrait, S, pop, frame} = useBeat(props.durationSeconds);
  const T = ty(portrait);
  const b = pop(props.bearAt);
  const n = props.traits.length;
  if (portrait) {
    const bearH = 470, top = S.y + 250;
    const cTop = top + bearH + 40, cH = 280, gap = 24;
    return (
      <AbsoluteFill style={{background: STAGE}}>
        <SparkLine text={props.sparkLine} portrait S={S} />
        <div style={{position: 'absolute', left: S.x, width: S.w, top, display: 'flex', justifyContent: 'center',
          opacity: b, transform: `scale(${0.9 + 0.1 * b})`}}>
          <MascotBear height={bearH} frame={frame} blink={blinking(frame)} />
        </div>
        {props.traits.map((t, i) => {
          const p = pop(t.at);
          return (
            <BarCard key={i} bar={i === props.accentIndex ? p : 0} style={{left: S.x, top: cTop + i * (cH + gap), width: S.w, height: cH,
              padding: '0 40px', display: 'flex', flexDirection: 'column', justifyContent: 'center', opacity: 0.3 + 0.7 * p, border: `3px solid ${CLAUDE.BORDER}`}}>
              <div style={{fontFamily: SERIF, fontSize: T.serif, fontWeight: 700, color: INK, lineHeight: 1}}>{t.title}</div>
              <div style={{fontFamily: SANS, fontSize: T.sans, fontStyle: 'italic', color: SOFT, lineHeight: 1.05, marginTop: 18, whiteSpace: 'nowrap'}}>{t.why}</div>
            </BarCard>
          );
        })}
        <LogoBug portrait />
      </AbsoluteFill>
    );
  }
  const bearH = 820, bearW = bearH * 0.8;
  const cx = S.x + bearW + 80, cw = S.r - cx, top = 170, gap = 30;
  const ch = (980 - top - gap * (n - 1)) / n;
  return (
    <AbsoluteFill style={{background: STAGE}}>
      <SparkLine text={props.sparkLine} portrait={false} S={S} />
      <div style={{position: 'absolute', left: S.x + 20, top: 170, opacity: b, transform: `scale(${0.9 + 0.1 * b})`, transformOrigin: 'center bottom'}}>
        <MascotBear height={bearH} frame={frame} blink={blinking(frame)} />
      </div>
      {props.traits.map((t, i) => {
        const p = pop(t.at);
        return (
          <BarCard key={i} bar={i === props.accentIndex ? p : 0} style={{left: cx, top: top + i * (ch + gap), width: cw, height: ch, padding: '40px 48px',
            display: 'flex', flexDirection: 'column', justifyContent: 'center', opacity: 0.3 + 0.7 * p, transform: `translateX(${(1 - p) * 30}px)`,
            border: `3px solid ${CLAUDE.BORDER}`}}>
            <div style={{fontFamily: SERIF, fontSize: 72, fontWeight: 700, color: INK, lineHeight: 1}}>{t.title}</div>
            <div style={{fontFamily: SERIF, fontSize: 52, fontStyle: 'italic', color: SOFT, lineHeight: 1.1, marginTop: 20}}>{t.why}</div>
          </BarCard>
        );
      })}
      <LogoBug />
    </AbsoluteFill>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// B05 — one bear, every stage
// ─────────────────────────────────────────────────────────────────────────────
type StageKind = 'event' | 'lyrics' | 'social' | 'slides' | 'sticker' | 'welcome';
export const bearEverywhereSchema = z.object({
  ...dur,
  sparkLine: z.string().default('One bear, every stage.'),
  tiles: z.array(z.object({kind: z.enum(['event', 'lyrics', 'social', 'slides', 'sticker', 'welcome']), label: z.string(), at: z.number()})).default([
    {kind: 'event', label: 'Events', at: 0.13},
    {kind: 'lyrics', label: 'Lyrical literacy', at: 0.25},
    {kind: 'social', label: 'Social posts', at: 0.47},
    {kind: 'slides', label: 'Workshops', at: 0.55},
    {kind: 'sticker', label: 'Stickers', at: 0.63},
    {kind: 'welcome', label: 'Welcome cards', at: 0.69},
  ]),
  lyricAt: z.number().default(0.36),
  line: z.string().default('One character, wherever people meet us.'),
  lineAt: z.number().default(0.85),
});
export type BearEverywhereProps = z.infer<typeof bearEverywhereSchema>;

/** The format frame around the bear — line-drawn in ink, the bear inside. */
const StageArt: React.FC<{kind: StageKind; w: number; h: number; frame: number; lit: number; lyric: number; i: number}> = ({kind, w, h, frame, lit, lyric, i}) => {
  const stroke = INK, sw = Math.max(4, h / 60);
  const bearIn = (bh: number, x: number, y: number, wave = 0) => (
    <div style={{position: 'absolute', left: x - bh * 0.4, top: y}}>
      <MascotBear height={bh} frame={frame + i * 9} wave={wave} blink={blinking(frame, i * 17)} />
    </div>
  );
  const box: React.CSSProperties = {position: 'absolute', boxSizing: 'border-box', border: `${sw}px solid ${stroke}`, borderRadius: 14};
  switch (kind) {
    case 'event': // a banner on two poles
      return (<>
        <div style={{...box, left: w * 0.08, top: h * 0.04, width: w * 0.84, height: h * 0.9, borderRadius: 8, background: CLAUDE.CARD}} />
        <div style={{position: 'absolute', left: w * 0.13, top: h * 0.14, width: w * 0.32, height: sw * 2.2, background: SOFT, borderRadius: sw}} />
        <div style={{position: 'absolute', left: w * 0.13, top: h * 0.26, width: w * 0.24, height: sw * 2.2, background: SOFT, borderRadius: sw, opacity: 0.6}} />
        {bearIn(h * 0.8, w * 0.68, h * 0.1, lit)}
      </>);
    case 'lyrics': // a video frame: bear + lyric lines, one word lighting up
      return (<>
        <div style={{...box, left: w * 0.06, top: h * 0.04, width: w * 0.88, height: h * 0.9, background: CLAUDE.CARD}} />
        {bearIn(h * 0.72, w * 0.27, h * 0.14)}
        {[0, 1, 2].map((k) => (
          <div key={k} style={{position: 'absolute', left: w * 0.52, top: h * (0.16 + k * 0.17), height: sw * 2.6, borderRadius: sw,
            width: w * (k === 1 ? 0.3 : 0.36), background: SOFT, opacity: 0.55}} />
        ))}
        <div style={{position: 'absolute', left: w * 0.52, top: h * 0.33, height: sw * 2.6, borderRadius: sw, width: w * 0.3 * lyric, background: ACCENT}} />
        <svg width={w} height={h} style={{position: 'absolute', left: 0, top: 0}}>
          {[0, 1].map((k) => {
            const nx = w * (0.56 + k * 0.17), ny = h * (0.84 - 0.04 * Math.sin(frame / 8 + k));
            return (<g key={k}><circle cx={nx} cy={ny} r={h * 0.04} fill={INK} />
              <line x1={nx + h * 0.036} y1={ny} x2={nx + h * 0.036} y2={ny - h * 0.15} stroke={INK} strokeWidth={sw} strokeLinecap="round" /></g>);
          })}
        </svg>
      </>);
    case 'social': // a phone with the bear on screen
      return (<>
        <div style={{...box, left: w / 2 - h * 0.3, top: h * 0.02, width: h * 0.6, height: h * 0.94, borderRadius: 26, background: CLAUDE.CARD}} />
        {bearIn(h * 0.6, w / 2, h * 0.16)}
        <div style={{position: 'absolute', left: w / 2 - h * 0.18, top: h * 0.82, width: h * 0.36, height: sw * 2, background: SOFT, borderRadius: sw, opacity: 0.6}} />
      </>);
    case 'slides': // a presentation slide on a screen
      return (<>
        <div style={{...box, left: w * 0.06, top: h * 0.04, width: w * 0.88, height: h * 0.8, borderRadius: 8, background: CLAUDE.CARD}} />
        <div style={{position: 'absolute', left: w * 0.47, top: h * 0.84, width: sw, height: h * 0.12, background: stroke}} />
        <div style={{position: 'absolute', left: w * 0.12, top: h * 0.16, width: w * 0.36, height: sw * 2.4, background: SOFT, borderRadius: sw}} />
        <div style={{position: 'absolute', left: w * 0.12, top: h * 0.3, width: w * 0.28, height: sw * 2, background: SOFT, borderRadius: sw, opacity: 0.6}} />
        <div style={{position: 'absolute', left: w * 0.12, top: h * 0.42, width: w * 0.3, height: sw * 2, background: SOFT, borderRadius: sw, opacity: 0.6}} />
        {bearIn(h * 0.66, w * 0.7, h * 0.1)}
      </>);
    case 'sticker': // a round sticker
      return (<>
        <div style={{position: 'absolute', left: w / 2 - h * 0.46, top: h * 0.02, width: h * 0.92, height: h * 0.92, borderRadius: '50%',
          background: CLAUDE.CARD, border: `${sw}px dashed ${SOFT}`, boxSizing: 'border-box'}} />
        {bearIn(h * 0.7, w / 2, h * 0.12)}
      </>);
    case 'welcome': // a folded card, bear waving
    default:
      return (<>
        <div style={{...box, left: w * 0.16, top: h * 0.04, width: w * 0.68, height: h * 0.9, borderRadius: 8, background: CLAUDE.CARD}} />
        <div style={{position: 'absolute', left: w / 2 - sw / 2, top: h * 0.04, width: sw, height: h * 0.9, background: CLAUDE.BORDER}} />
        {bearIn(h * 0.76, w / 2, h * 0.12, lit)}
      </>);
  }
};

export const BearEverywhere: React.FC<BearEverywhereProps> = (props) => {
  const {portrait, S, pop, ramp, frame} = useBeat(props.durationSeconds);
  const T = ty(portrait);
  const cols = portrait ? 2 : 3;
  const n = props.tiles.length, rows = Math.ceil(n / cols);
  const top = portrait ? S.y + 250 : 150;
  const gap = portrait ? 22 : 28;
  const bottom = portrait ? S.b - 270 : 880;
  const tw = (S.w - gap * (cols - 1)) / cols;
  const th = (bottom - top - gap * (rows - 1)) / rows;
  const labelH = portrait ? 120 : 84;
  const lyric = ramp(props.lyricAt, 0.1);
  return (
    <AbsoluteFill style={{background: STAGE}}>
      <SparkLine text={props.sparkLine} portrait={portrait} S={S} />
      {props.tiles.map((t, i) => {
        const p = pop(t.at);
        const x = S.x + (i % cols) * (tw + gap), y = top + Math.floor(i / cols) * (th + gap);
        const artW = tw - 40, artH = th - labelH - 40;
        const lit = clamp01(ramp(t.at, 0.04)) * (1 - ramp(t.at + 0.12, 0.04));
        return (
          <div key={i} style={{position: 'absolute', left: x, top: y, width: tw, height: th, borderRadius: 18, background: CLAUDE.FOOTER,
            border: `3px solid ${CLAUDE.BORDER}`, boxSizing: 'border-box', overflow: 'hidden', opacity: 0.25 + 0.75 * p,
            transform: `scale(${0.94 + 0.06 * p})`}}>
            <div style={{position: 'absolute', left: 20, top: 20, width: artW, height: artH}}>
              <StageArt kind={t.kind} w={artW} h={artH} frame={frame} lit={lit} lyric={t.kind === 'lyrics' ? lyric : 0} i={i} />
            </div>
            <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: labelH, display: 'flex', alignItems: 'center', justifyContent: 'center',
              fontFamily: portrait ? SANS : SERIF, fontSize: portrait ? T.sans : 52, fontWeight: 700, color: INK, lineHeight: 1, whiteSpace: 'nowrap'}}>{t.label}</div>
          </div>
        );
      })}
      <div style={{position: 'absolute', left: S.x, width: S.w, top: portrait ? bottom + 30 : 920, textAlign: 'center', fontFamily: SERIF,
        fontSize: portrait ? T.serif : 60, fontStyle: 'italic', color: INK, lineHeight: 1.05, opacity: pop(props.lineAt)}}>{props.line}</div>
      <LogoBug portrait={portrait} />
    </AbsoluteFill>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// B06 — the narrative shift: the old story struck through, the new one beside it
// ─────────────────────────────────────────────────────────────────────────────
export const narrativeShiftSchema = z.object({
  ...dur,
  sparkLine: z.string().default('A new story to tell.'),
  oldLabel: z.string().default('THE OLD STORY'),
  newLabel: z.string().default('WITH THE BEAR'),
  rows: z.array(z.object({old: z.string(), next: z.string(), at: z.number(), strikeAt: z.number(), nextAt: z.number()})).default([
    {old: 'An organization\ntalking about AI', next: 'A friend learning\nnext to you', at: 0.16, strikeAt: 0.56, nextAt: 0.62},
    {old: '“Look what AI can do.”', next: '“Come learn with us.”', at: 0.81, strikeAt: 0.88, nextAt: 0.9},
  ]),
  note: z.string().default('can feel cold'),
  noteAt: z.number().default(0.45),
  bearAt: z.number().default(0.58),
});
export type NarrativeShiftProps = z.infer<typeof narrativeShiftSchema>;

export const NarrativeShift: React.FC<NarrativeShiftProps> = (props) => {
  const {portrait, S, pop, ramp, frame, width, height} = useBeat(props.durationSeconds);
  const T = ty(portrait);
  const bear = pop(props.bearAt);
  const walk = ramp(props.bearAt, 0.1);
  const strike = (v: number): React.CSSProperties => ({textDecorationLine: v > 0 ? 'line-through' : 'none', textDecorationThickness: portrait ? 7 : 6,
    textDecorationColor: `rgba(61,57,41,${v})`});
  if (portrait) {
    const top = S.y + 250, oldH = 220, newH = 230, arrowH = 70, rowGap = 40;
    const rowH = oldH + arrowH + newH;
    return (
      <AbsoluteFill style={{background: STAGE}}>
        <SparkLine text={props.sparkLine} portrait S={S} />
        {props.rows.map((r, i) => {
          const y = top + i * (rowH + rowGap);
          const o = pop(r.at), st = ramp(r.strikeAt, 0.05), nx = pop(r.nextAt);
          const cx = S.x + S.w / 2, ay = y + oldH + 10;
          return (
            <React.Fragment key={i}>
              <BarCard style={{left: S.x, top: y, width: S.w, height: oldH, display: 'flex', alignItems: 'center', justifyContent: 'center', padding: '0 40px',
                opacity: o * (1 - 0.35 * st), background: CLAUDE.FOOTER, border: `3px solid ${CLAUDE.BORDER}`}}>
                <span style={{fontFamily: SANS, fontSize: T.sans, fontStyle: 'italic', color: SOFT, lineHeight: 1.05, textAlign: 'center', ...strike(st)}}>{r.old}</span>
              </BarCard>
              <svg width={width} height={height} style={{position: 'absolute', left: 0, top: 0, opacity: nx}}>
                <line x1={cx} y1={ay} x2={cx} y2={ay + arrowH - 34} stroke={INK} strokeWidth={8} strokeLinecap="round" />
                <path d={`M ${cx - 22} ${ay + arrowH - 44} L ${cx} ${ay + arrowH - 22} L ${cx + 22} ${ay + arrowH - 44}`} fill="none" stroke={INK} strokeWidth={8}
                  strokeLinecap="round" strokeLinejoin="round" />
              </svg>
              <BarCard bar={i === 0 ? nx : 0} style={{left: S.x, top: y + oldH + arrowH, width: S.w, height: newH, display: 'flex', alignItems: 'center',
                justifyContent: 'center', padding: '0 40px', opacity: nx, border: `3px solid ${CLAUDE.BORDER}`}}>
                <span style={{fontFamily: SERIF, fontSize: T.serif, fontWeight: 700, color: INK, lineHeight: 1.05, textAlign: 'center'}}>{r.next}</span>
              </BarCard>
            </React.Fragment>
          );
        })}
        <div style={{position: 'absolute', left: S.x + S.w / 2 - 140 + (1 - walk) * 300, top: top + 2 * (rowH + rowGap) - 10, opacity: bear}}>
          <MascotBear height={350} frame={frame} wave={walk} blink={blinking(frame)} />
        </div>
        <LogoBug portrait />
      </AbsoluteFill>
    );
  }
  const top = 250, rowH = 215, rowGap = 40, oldW = 760, newX = S.x + oldW + 170, newW = S.r - newX;
  const bearH = 270;
  return (
    <AbsoluteFill style={{background: STAGE}}>
      <SparkLine text={props.sparkLine} portrait={false} S={S} />
      <div style={{position: 'absolute', left: S.x, top: 165, fontFamily: SANS, fontSize: T.sans, fontWeight: 700, letterSpacing: '0.08em', color: SOFT,
        lineHeight: 1, opacity: pop(props.rows[0]?.at ?? 0.16)}}>{props.oldLabel}</div>
      <div style={{position: 'absolute', left: newX, top: 165, fontFamily: SANS, fontSize: T.sans, fontWeight: 700, letterSpacing: '0.08em', color: INK,
        lineHeight: 1, opacity: pop(props.rows[0]?.nextAt ?? 0.6)}}>{props.newLabel}</div>
      <svg width={width} height={height} style={{position: 'absolute', left: 0, top: 0}}>
        {props.rows.map((r, i) => {
          const y = top + i * (rowH + rowGap) + rowH / 2;
          const a = ramp(r.nextAt - 0.04, 0.04);
          const x0 = S.x + oldW + 30, x1 = newX - 30;
          return (
            <g key={i} opacity={a > 0 ? 1 : 0}>
              <line x1={x0} y1={y} x2={x0 + (x1 - x0 - 10) * a} y2={y} stroke={INK} strokeWidth={8} strokeLinecap="round" />
              <path d={`M ${x1 - 34} ${y - 24} L ${x1 - 8} ${y} L ${x1 - 34} ${y + 24}`} fill="none" stroke={INK} strokeWidth={8}
                strokeLinecap="round" strokeLinejoin="round" opacity={a} />
            </g>
          );
        })}
      </svg>
      {props.rows.map((r, i) => {
        const y = top + i * (rowH + rowGap);
        const o = pop(r.at), st = ramp(r.strikeAt, 0.05), nx = pop(r.nextAt);
        return (
          <React.Fragment key={i}>
            <BarCard style={{left: S.x, top: y, width: oldW, height: rowH, display: 'flex', flexDirection: 'column', justifyContent: 'center',
              padding: '0 44px', opacity: o * (1 - 0.35 * st), background: CLAUDE.FOOTER}}>
              <span style={{fontFamily: SERIF, fontSize: 58, fontStyle: 'italic', color: SOFT, lineHeight: 1.1, whiteSpace: 'pre-line', ...strike(st)}}>{r.old}</span>
              {i === 0 && <span style={{fontFamily: SANS, fontSize: 44, color: SOFT, lineHeight: 1, marginTop: 12, opacity: pop(props.noteAt)}}>{props.note}</span>}
            </BarCard>
            <BarCard bar={i === 0 ? nx : 0} style={{left: newX, top: y, width: newW, height: rowH, display: 'flex', alignItems: 'center', padding: '0 44px',
              opacity: nx, transform: `translateX(${(1 - nx) * 24}px)`}}>
              <span style={{fontFamily: SERIF, fontSize: 62, fontWeight: 700, color: INK, lineHeight: 1.1, whiteSpace: 'pre-line'}}>{r.next}</span>
            </BarCard>
          </React.Fragment>
        );
      })}
      <div style={{position: 'absolute', left: S.x + S.w / 2 - bearH * 0.4 + (1 - walk) * 380, top: 1000 - bearH - 4, opacity: bear}}>
        <MascotBear height={bearH} frame={frame} wave={walk} blink={blinking(frame)} />
      </div>
      <LogoBug />
    </AbsoluteFill>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// B07 — the character guide: the same bear, every time
// ─────────────────────────────────────────────────────────────────────────────
export const bearGuideSchema = z.object({
  ...dur,
  sparkLine: z.string().default('Same bear, every time.'),
  guideTitle: z.string().default('CHARACTER GUIDE'),
  guideAt: z.number().default(0.05),
  swatches: z.array(z.object({label: z.string(), color: z.string()})).default([
    {label: 'Brown', color: BEAR.fur}, {label: 'Light blue', color: BEAR.tie}, {label: 'Muzzle', color: BEAR.muzzle},
  ]),
  rules: z.array(z.object({label: z.string(), at: z.number()})).default([
    {label: 'The same brown', at: 0.3}, {label: 'The same light blue tie', at: 0.39}, {label: 'The same friendly face', at: 0.49},
  ]),
  drawing: z.string().default('Changes every week → just a drawing'),
  drawingAt: z.number().default(0.62),
  someone: z.string().default('Stays the same → someone people know'),
  someoneAt: z.number().default(0.82),
});
export type BearGuideProps = z.infer<typeof bearGuideSchema>;

export const BearGuide: React.FC<BearGuideProps> = (props) => {
  const {portrait, S, pop, ramp, frame} = useBeat(props.durationSeconds);
  const T = ty(portrait);
  const g = pop(props.guideAt);
  const under = ramp(props.someoneAt + 0.06, 0.08);
  if (portrait) {
    const top = S.y + 250, cardH = 760, bearH = 400;
    const swY = top + 110 + bearH + 30;
    const rulesTop = top + cardH + 40;
    return (
      <AbsoluteFill style={{background: STAGE}}>
        <SparkLine text={props.sparkLine} portrait S={S} />
        <BarCard style={{left: S.x, top, width: S.w, height: cardH, padding: '36px 40px', opacity: g, border: `3px solid ${CLAUDE.BORDER}`}}>
          <div style={{fontFamily: SANS, fontSize: T.sans, fontWeight: 700, letterSpacing: '0.06em', color: SOFT, lineHeight: 1}}>{props.guideTitle}</div>
          <div style={{display: 'flex', justifyContent: 'center', marginTop: 30}}>
            <MascotBear height={bearH} frame={frame} blink={blinking(frame)} />
          </div>
        </BarCard>
        <div style={{position: 'absolute', left: S.x + 40, width: S.w - 80, top: swY, display: 'flex', justifyContent: 'space-between', opacity: g}}>
          {props.swatches.map((s, i) => (
            <div key={i} style={{width: 220, height: 150, borderRadius: 18, background: s.color, border: `3px solid ${CLAUDE.BORDER}`, boxSizing: 'border-box'}} />
          ))}
        </div>
        {props.rules.map((r, i) => {
          const t = pop(r.at);
          return (
            <div key={i} style={{position: 'absolute', left: S.x, top: rulesTop + i * 100, display: 'flex', alignItems: 'center', gap: 20, opacity: 0.35 + 0.65 * t}}>
              <span style={{opacity: t}}><Check size={72} /></span>
              <span style={{fontFamily: SANS, fontSize: T.sans, fontWeight: 700, color: INK, lineHeight: 1, whiteSpace: 'nowrap'}}>{r.label}</span>
            </div>
          );
        })}
        <div style={{position: 'absolute', left: S.x, width: S.w, top: rulesTop + 3 * 100 + 30, textAlign: 'center', fontFamily: SERIF, fontSize: T.serif,
          lineHeight: 1.1}}>
          <div style={{opacity: pop(props.drawingAt), color: SOFT, fontStyle: 'italic'}}>{props.drawing}</div>
          <div style={{opacity: pop(props.someoneAt), color: INK, fontWeight: 700, marginTop: 20, display: 'inline-block', position: 'relative'}}>
            {props.someone}
            <span style={{position: 'absolute', left: 0, right: 0, bottom: -16, height: 10, borderRadius: 5, background: ACCENT, transform: `scaleX(${under})`,
              transformOrigin: 'left'}} />
          </div>
        </div>
        <LogoBug portrait />
      </AbsoluteFill>
    );
  }
  const top = 160, cardW = 700, cardH = 600, bearH = 380;
  const rx = S.x + cardW + 70;
  return (
    <AbsoluteFill style={{background: STAGE}}>
      <SparkLine text={props.sparkLine} portrait={false} S={S} />
      <BarCard style={{left: S.x, top, width: cardW, height: cardH, padding: '36px 44px', opacity: g, transform: `translateY(${(1 - g) * 24}px)`}}>
        <div style={{fontFamily: SANS, fontSize: T.sans, fontWeight: 700, letterSpacing: '0.06em', color: SOFT, lineHeight: 1}}>{props.guideTitle}</div>
        <div style={{display: 'flex', justifyContent: 'center', marginTop: 20}}>
          <MascotBear height={bearH} frame={frame} blink={blinking(frame)} />
        </div>
        <div style={{display: 'flex', justifyContent: 'space-between', marginTop: 22, padding: '0 20px'}}>
          {props.swatches.map((s, i) => (
            <div key={i} style={{width: 160, height: 70, borderRadius: 12, background: s.color, border: `3px solid ${CLAUDE.BORDER}`, boxSizing: 'border-box'}} />
          ))}
        </div>
      </BarCard>
      {props.rules.map((r, i) => {
        const t = pop(r.at);
        return (
          <div key={i} style={{position: 'absolute', left: rx, top: top + 40 + i * 180, display: 'flex', alignItems: 'center', gap: 26, opacity: 0.35 + 0.65 * t,
            transform: `translateX(${(1 - t) * 24}px)`}}>
            <span style={{opacity: t}}><Check size={70} /></span>
            <span style={{fontFamily: SERIF, fontSize: 68, fontWeight: 700, color: INK, lineHeight: 1}}>{r.label}</span>
          </div>
        );
      })}
      <div style={{position: 'absolute', left: S.x, width: S.w, top: top + cardH + 50, display: 'flex', flexDirection: 'column', alignItems: 'center',
        fontFamily: SERIF, fontSize: 60, lineHeight: 1.1, gap: 18}}>
        <div style={{opacity: pop(props.drawingAt), color: SOFT, fontStyle: 'italic'}}>{props.drawing}</div>
        <div style={{opacity: pop(props.someoneAt), color: INK, fontWeight: 700, position: 'relative'}}>
          {props.someone}
          <span style={{position: 'absolute', left: 0, right: 0, bottom: -14, height: 9, borderRadius: 5, background: ACCENT, transform: `scaleX(${under})`,
            transformOrigin: 'left'}} />
        </div>
      </div>
      <LogoBug />
    </AbsoluteFill>
  );
};
