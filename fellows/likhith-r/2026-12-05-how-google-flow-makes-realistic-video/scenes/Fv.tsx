/**
 * Fv.tsx — reel-local, DUAL-ASPECT Remotion components for
 * claude-hai-google-flow ("How Google Flow Makes Realistic Video", @HumanitariansAI).
 *
 * Same contract as Cd.tsx (stage helpers from JevExplainer.tsx): each component lays out natively for
 * 16:9 (<Name>) and 9:16 (<Name>916) — never a crop — and every motion is a pure function of progress,
 * conformed via `durationSeconds`. Every number from OUR toy run comes from ./fvData.ts, GENERATED from
 * the reel's evidence/video_toy.json (numpy, seed 2025: 1-D blob clips, 16 frames x 32 px, exact optimal
 * denoiser). Google facts (Flow, Veo, SynthID) are props from the beat sheet, cited in FACTCHECK.md.
 * Everything is drawn natively: no Google demo frames, no people. Logos only from the logo library.
 * GATE T lessons baked in: small text in FILLED chips; accent fills ACC_TEXT (#A44A32), never SPARK;
 * grid cells inset (no touching INK cells); drawn line art in #8A4A2E; 9:16 serif ≥ 88 px.
 *
 *   FvHook    — B02: one typed sentence → a drawn clip with camera move, lighting and sound
 *   FvFlow    — B03: Flow = Veo (video) + Imagen (images) + Gemini (prompts); I/O May 2025; current Veo
 *   FvDiffuse — B04: training adds noise / network predicts it; generation: static → clip (toy steps)
 *   FvLatent  — B05: pixels → encoder (space + time) → small latent → denoise → decoder → pixels
 *   FvToy     — B06: frame-by-frame vs whole-clip denoising, space-time images + jitter (toy run)
 *   FvLearned — B07: learned from captioned video; audio with the picture; Flow's controls
 *   FvLimits  — B08: clip length, physics failures, SynthID
 *   FvSculpt  — B09: static sculpted into a clip (the toy progression, continuous)
 */
import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { z } from 'zod';
import { CLAUDE } from './tokens/claude';
import { SERIF, SANS, MONO, ACC_TEXT, ramp, ease, useStage, durMeta, Bug, Title, Spark, Card } from './JevExplainer';
import { FV } from './fvData';

const LINE = '#8A4A2E'; // drawn line art: > 48 RGB from INK and MUTE (GATE T text mask)
const lerp = (a: number, b: number, p: number) => a + (b - a) * p;
const typed = (s: string, p: number) => s.slice(0, Math.round(s.length * Math.max(0, Math.min(1, p))));
type Grid = number[][];
const CLIP = FV.clip as unknown as Grid;
const FRAME = FV.frame as unknown as Grid;
const PROG = FV.prog as unknown as Grid[];

const hex = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const LO = hex('#F1EFE7'), HI = hex(ACC_TEXT);
const heat = (u: number) => {
  const c = LO.map((l, i) => Math.round(lerp(l, HI[i], Math.max(0, Math.min(1, u)))));
  return `rgb(${c[0]},${c[1]},${c[2]})`;
};
const std = (g: Grid) => {
  const v = g.flat(); const m = v.reduce((a, b) => a + b, 0) / v.length;
  return Math.sqrt(v.reduce((a, b) => a + (b - m) * (b - m), 0) / v.length);
};
const mix = (a: Grid, b: Grid, p: number): Grid => a.map((r, i) => r.map((v, j) => lerp(v, b[i][j], p)));

const Pill: React.FC<{ text: string; size: number; a?: number; accent?: boolean; fill?: string; mono?: boolean; style?: React.CSSProperties }> = ({ text, size, a = 1, accent, fill, mono, style }) => (
  <span style={{
    display: 'inline-block', padding: `${size * 0.16}px ${size * 0.42}px`, borderRadius: size, boxSizing: 'border-box',
    background: fill ?? (accent ? ACC_TEXT : CLAUDE.INK),
    fontFamily: mono ? MONO : SANS, fontSize: size, lineHeight: 1.15, color: CLAUDE.CARD, opacity: a, whiteSpace: 'pre', ...style,
  }}>{text}</span>
);

const Arrow: React.FC<{ size?: number; color?: string; rot?: number }> = ({ size = 1, color, rot = 0 }) => (
  <svg viewBox="0 0 20 16" style={{ width: `${size}em`, height: `${size * 0.8}em`, overflow: 'visible', color: color ?? CLAUDE.INK, transform: rot ? `rotate(${rot}deg)` : undefined, flexShrink: 0 }}>
    <path d="M1 8H18M11 1.5L18 8L11 14.5" fill="none" stroke="currentColor" strokeWidth={2.4} strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

// space-time image: rows = frames (time runs down), columns = pixels. Cells inset so no run of
// touching cells reads as text. `scale` normalises noisy panels so static still looks like static.
const STGrid: React.FC<{ g: Grid; cell: number; a?: number; playhead?: number; style?: React.CSSProperties }> = ({ g, cell, a = 1, playhead, style }) => {
  const s = Math.max(1, 2 * std(g));
  const T = g.length, X = g[0].length, gap = Math.max(1, cell * 0.18);
  const ph = playhead === undefined ? -1 : Math.min(T - 1, Math.floor(playhead * T));
  return (
    <svg width={X * cell + 12} height={T * cell + 12} style={{ opacity: a, display: 'block', overflow: 'visible', ...style }}>
      <rect x={1} y={1} width={X * cell + 10} height={T * cell + 10} rx={8} fill={CLAUDE.CARD} stroke={CLAUDE.BORDER} strokeWidth={2} />
      <g transform="translate(6,6)">
      {g.map((row, i) => row.map((v, j) => (
        <rect key={`${i}-${j}`} x={j * cell + gap / 2} y={i * cell + gap / 2} width={cell - gap} height={cell - gap} rx={cell * 0.12}
          fill={heat(v / s)} />
      )))}
      {ph >= 0 && <rect x={-4} y={ph * cell - 1} width={X * cell + 8} height={cell + 2} rx={4} fill="none" stroke={CLAUDE.INK_SOFT} strokeWidth={3} />}
      </g>
    </svg>
  );
};

// one frame of a toy clip, enlarged: the row a playhead is on
const Strip: React.FC<{ row: number[]; cell: number; a?: number }> = ({ row, cell, a = 1 }) => {
  const gap = Math.max(1, cell * 0.18);
  return (
    <svg width={row.length * cell} height={cell * 1.6} style={{ opacity: a, display: 'block' }}>
      <rect x={0} y={0} width={row.length * cell} height={cell * 1.6} rx={8} fill={CLAUDE.CARD} stroke={CLAUDE.BORDER} strokeWidth={2} />
      {row.map((v, j) => <rect key={j} x={j * cell + gap / 2} y={cell * 0.3} width={cell - gap} height={cell} rx={cell * 0.14} fill={heat(v)} />)}
    </svg>
  );
};

const ToyTag: React.FC<{ P: boolean; a?: number; text?: string }> = ({ P, a = 1, text }) => (
  <Pill text={text ?? 'TOY — not Veo'} size={P ? 36 : 34} fill={CLAUDE.INK_SOFT} a={a} />
);

// ===========================================================================
// FvHook — B02: one sentence → a drawn clip with camera move, lighting, sound
// ===========================================================================
export const fvHookSchema = z.object({
  title: z.string().default('One sentence in. A clip out.'),
  prompt: z.string().default('A paper boat drifts down a rainy street at dusk. Low tracking shot.'),
  chips: z.array(z.string()).default(['camera move', 'lighting', 'sound']),
  sparkLine: z.string().default('Why does it look filmed?'),
  durationSeconds: z.number().optional(),
});
export const fvHookMeta = durMeta(5);
const DuskScene: React.FC<{ w: number; h: number; t: number; lampOn: number }> = ({ w, h, t, lampOn }) => {
  const pan = lerp(0, -w * 0.18, ease(ramp(t, 0.25, 1)));          // camera tracks
  const boatX = lerp(w * 0.18, w * 0.62, ramp(t, 0.2, 1));
  const bob = Math.sin(t * 40) * 4;
  const rain = Array.from({ length: 46 }, (_, i) => ({ x: ((i * 97) % 100) / 100, y: ((i * 53 + t * 900) % 100) / 100 }));
  return (
    <svg width={w} height={h} style={{ display: 'block', borderRadius: 14 }}>
      <defs>
        <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#3F4A63" /><stop offset="0.55" stopColor="#B0643F" /><stop offset="1" stopColor="#E3A877" /></linearGradient>
        <radialGradient id="lamp"><stop offset="0" stopColor="#FFE7B8" stopOpacity={0.95} /><stop offset="1" stopColor="#FFE7B8" stopOpacity={0} /></radialGradient>
        <clipPath id="frameclip"><rect width={w} height={h} rx={14} /></clipPath>
      </defs>
      <g clipPath="url(#frameclip)">
        <rect width={w} height={h} fill="url(#sky)" />
        <g transform={`translate(${pan},0)`}>
          {[0.05, 0.22, 0.4, 0.62, 0.8, 1.0, 1.15].map((x, i) => (
            <rect key={i} x={x * w} y={h * (0.28 + (i % 3) * 0.06)} width={w * 0.14} height={h} fill={i % 2 ? '#7E5A4A' : '#6B4E45'} />
          ))}
          {[0.08, 0.27, 0.45, 0.66, 0.84, 1.03].map((x, i) => (
            <rect key={i} x={x * w + 14} y={h * 0.42} width={w * 0.035} height={h * 0.07} rx={3} fill="#F2C98F" opacity={0.85} />
          ))}
          <rect x={w * 0.52} y={h * 0.22} width={10} height={h * 0.5} fill="#8A4A2E" />
          <circle cx={w * 0.52 + 5} cy={h * 0.22} r={h * 0.28 * lampOn} fill="url(#lamp)" />
          <circle cx={w * 0.52 + 5} cy={h * 0.22} r={12} fill="#FFE7B8" opacity={0.4 + 0.6 * lampOn} />
        </g>
        <rect y={h * 0.72} width={w} height={h * 0.28} fill="#888273" />
        <rect y={h * 0.72} width={w} height={h * 0.28} fill="#E3A877" opacity={0.18 + 0.2 * lampOn} />
        {rain.map((r, i) => <line key={i} x1={r.x * w} y1={r.y * h} x2={r.x * w - 6} y2={r.y * h + 22} stroke="#D9DEE2" strokeWidth={2} opacity={0.7} />)}
        <g transform={`translate(${boatX},${h * 0.78 + bob})`}>
          <path d={`M ${-w * 0.07} 0 L ${w * 0.07} 0 L ${w * 0.045} ${h * 0.06} L ${-w * 0.045} ${h * 0.06} Z`} fill="#FFFFFF" />
          <path d={`M ${-w * 0.035} 0 L 0 ${-h * 0.11} L ${w * 0.035} 0 Z`} fill="#F1EFE7" />
        </g>
      </g>
    </svg>
  );
};
export const FvHook: React.FC<z.infer<typeof fvHookSchema>> = ({ title, prompt, chips, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const pIn = ease(ramp(t, 0.02, 0.08));
  const typeP = ramp(t, 0.05, 0.3);
  const fIn = ease(ramp(t, 0.3, 0.4));
  const cIn = (i: number) => ease(ramp(t, 0.42 + i * 0.1, 0.5 + i * 0.1));
  const fw = P ? S.w : 900, fh = Math.round(fw * 9 / 16);
  const fx = S.x, fy = P ? 560 : 340;
  const promptTop = P ? 290 : 200;
  const sec = (t * (FV.T / 2)).toFixed(1);
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Card style={{ left: S.x, top: promptTop, width: S.w, minHeight: P ? 220 : 120, padding: P ? '24px 30px' : '24px 32px', opacity: pIn, display: 'flex', alignItems: 'center', gap: 22 }}>
        <span style={{ fontFamily: SERIF, fontSize: P ? 64 : 56, color: CLAUDE.SPARK, lineHeight: 1 }}>✻</span>
        <span style={{ fontFamily: SANS, fontSize: P ? 44 : 40, color: CLAUDE.INK, lineHeight: 1.3 }}>{typed(prompt, typeP)}{t < 0.31 ? '▌' : ''}</span>
      </Card>
      <div style={{ position: 'absolute', left: fx, top: fy, opacity: fIn, transform: `scale(${0.96 + 0.04 * fIn})`, transformOrigin: 'top left' }}>
        <DuskScene w={fw} h={fh} t={ramp(t, 0.3, 1)} lampOn={cIn(1)} />
        <div style={{ position: 'absolute', left: 18, top: 16 }}><Pill text={`drawn for this video · 0:0${Math.min(8, Math.floor(Number(sec)))}`} size={P ? 30 : 28} fill="rgba(61,57,41,0.85)" /></div>
      </div>
      {/* sound: a waveform under the frame */}
      <svg width={fw} height={P ? 90 : 70} style={{ position: 'absolute', left: fx, top: fy + fh + 18, opacity: cIn(2) }}>
        {Array.from({ length: 64 }, (_, i) => {
          const hgt = (P ? 80 : 60) * (0.25 + 0.75 * Math.abs(Math.sin(i * 0.7 + t * 30) * Math.cos(i * 0.23)));
          return <rect key={i} x={i * (fw / 64) + 3} y={((P ? 90 : 70) - hgt) / 2} width={fw / 64 - 7} height={hgt} rx={3} fill={i / 64 < ramp(t, 0.6, 1) ? ACC_TEXT : '#C9C4B5'} />;
        })}
      </svg>
      <div style={{ position: 'absolute', left: P ? S.x : fx + fw + 70, top: P ? fy + fh + 140 : fy + 20, width: P ? S.w : S.r - (fx + fw + 70),
        display: 'flex', flexDirection: P ? 'row' : 'column', flexWrap: 'wrap', gap: P ? 20 : 34 }}>
        {chips.map((c, i) => (
          <div key={i} style={{ opacity: cIn(i), transform: `translateY(${(1 - cIn(i)) * 14}px)` }}>
            <Pill text={c} size={P ? 44 : 60} accent={i === 0} />
          </div>
        ))}
      </div>
      <Spark st={st} text={sparkLine} at={0.8} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// FvFlow — B03: what Flow is
// ===========================================================================
export const fvFlowSchema = z.object({
  title: z.string().default("Flow: Google's AI filmmaking tool"),
  flowName: z.string().default('Flow'),
  announced: z.string().default('announced at Google I/O · May 2025'),
  blocks: z.array(z.object({ name: z.string(), role: z.string(), by: z.string(), logo: z.string().optional() })).default([
    { name: 'Veo', role: 'makes the video', by: 'Google DeepMind' },
    { name: 'Imagen', role: 'makes images', by: 'Google DeepMind' },
    { name: 'Gemini', role: 'helps write prompts', by: 'Google', logo: 'logos/gemini/gemini-01.svg' },
  ]),
  now: z.array(z.string()).default(['default now: Gemini Omni 1.2 Flash (Nov 2026)', 'Veo 3.1 Lite still in Flow']),
  sparkLine: z.string().default('Built on Veo.'),
  durationSeconds: z.number().optional(),
});
export const fvFlowMeta = durMeta(5);
export const FvFlow: React.FC<z.infer<typeof fvFlowSchema>> = ({ title, flowName, announced, blocks, now, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const fIn = ease(ramp(t, 0.03, 0.12));
  const bIn = (i: number) => ease(ramp(t, 0.22 + i * 0.12, 0.3 + i * 0.12));
  const vIn = ease(ramp(t, 0.58, 0.66));
  const vIn2 = ease(ramp(t, 0.68, 0.76));
  const fx = S.x, fy = P ? 300 : 210, fw = P ? S.w : 700, fh = P ? 380 : 620;
  const bx = P ? S.x : S.x + 820, bw = P ? S.w : S.r - (S.x + 820);
  const bh = P ? 170 : 178, by0 = P ? 740 : 210;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Card style={{ left: fx, top: fy, width: fw, height: fh, opacity: fIn, transform: `translateY(${(1 - fIn) * 18}px)`,
        padding: P ? '34px 40px' : '48px 48px', display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 30 }}>
          <Img src={staticFile('logos/google/google-01.svg')} style={{ width: P ? 120 : 150, height: P ? 120 : 150 }} />
          <span style={{ fontFamily: SERIF, fontSize: P ? 150 : 190, color: CLAUDE.INK, lineHeight: 1 }}>{flowName}</span>
        </div>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 18, alignItems: 'flex-start' }}>
          <Pill text={announced} size={P ? 40 : 40} />
          {now.map((n, i) => (
            <div key={i} style={{ opacity: i ? vIn2 : vIn, transform: `translateY(${(1 - (i ? vIn2 : vIn)) * 12}px)` }}>
              <Pill text={n} size={P ? 36 : 36} accent={i === 0} fill={i ? CLAUDE.INK_SOFT : undefined} style={{ whiteSpace: 'normal', lineHeight: 1.25, borderRadius: 24 }} />
            </div>
          ))}
        </div>
      </Card>
      {blocks.map((b, i) => (
        <div key={i} style={{ position: 'absolute', left: bx, top: by0 + i * (bh + (P ? 26 : 43)), width: bw, height: bh, opacity: bIn(i),
          transform: `translateY(${(1 - bIn(i)) * 24}px)`, display: 'flex', alignItems: 'center', gap: 26 }}>
          {!P && <Arrow size={1.6} rot={180} color={CLAUDE.INK_SOFT} />}
          <Card style={{ position: 'relative', flex: 1, height: bh, padding: P ? '20px 30px' : '22px 32px', display: 'flex', alignItems: 'center', gap: 26 }}>
            {b.logo ? <Img src={staticFile(b.logo)} style={{ width: P ? 96 : 100, height: P ? 96 : 100 }} />
              : <Img src={staticFile('logos/google/google-01.svg')} style={{ width: P ? 80 : 84, height: P ? 80 : 84 }} />}
            <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
              <span style={{ fontFamily: SERIF, fontSize: P ? 92 : 84, color: CLAUDE.INK, lineHeight: 1 }}>{b.name}</span>
              <div style={{ display: 'flex', gap: 12, flexWrap: 'wrap' }}>
                <Pill text={b.role} size={P ? 34 : 34} accent={i === 0} />
                <Pill text={b.by} size={P ? 34 : 34} fill={CLAUDE.INK_SOFT} />
              </div>
            </div>
          </Card>
        </div>
      ))}
      <Spark st={st} text={sparkLine} at={0.82} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// FvDiffuse — B04: train by adding noise; generate by removing it (toy steps)
// ===========================================================================
export const fvDiffuseSchema = z.object({
  title: z.string().default('Diffusion: learn to remove noise'),
  trainLabel: z.string().default('training'),
  genLabel: z.string().default('generating'),
  noiseLabel: z.string().default('+ noise'),
  netLabel: z.string().default('network predicts the noise'),
  promptLabel: z.string().default('guided by the text prompt'),
  toyLabel: z.string().default('TOY — not Veo · 16 frames × 32 px'),
  sparkLine: z.string().default('Noise out, a little at a time.'),
  durationSeconds: z.number().optional(),
});
export const fvDiffuseMeta = durMeta(6);
export const FvDiffuse: React.FC<z.infer<typeof fvDiffuseSchema>> = ({ title, trainLabel, genLabel, noiseLabel, netLabel, promptLabel, toyLabel, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const tIn = ease(ramp(t, 0.03, 0.12));
  const nIn = ease(ramp(t, 0.12, 0.22));
  const kIn = ease(ramp(t, 0.22, 0.32));
  const gIn = ease(ramp(t, 0.36, 0.44));
  const pIn = (i: number) => ease(ramp(t, 0.42 + i * 0.08, 0.48 + i * 0.08));
  const promptIn = ease(ramp(t, 0.5, 0.58));
  const clean = PROG[PROG.length - 1], noisy = PROG[1];
  const c1 = P ? 7 : 10;  // training row cell
  const c2 = P ? 7 : 10;  // generation cell
  const sig = FV.progSigma as unknown as number[];
  const stepsArr = FV.progSteps as unknown as number[];
  const trainTop = P ? 300 : 200;
  const genTop = P ? 590 : 560;
  const lab = (s: string, accent?: boolean) => <Pill text={s} size={P ? 34 : 34} accent={accent} fill={accent ? undefined : CLAUDE.INK_SOFT} />;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      {/* training row */}
      <div style={{ position: 'absolute', left: S.x, top: trainTop, width: S.w, opacity: tIn }}>
        <div style={{ marginBottom: 18 }}><Pill text={trainLabel} size={P ? 40 : 40} /></div>
        <div style={{ display: 'flex', alignItems: 'center', gap: P ? 18 : 30 }}>
          <STGrid g={clean} cell={c1} />
          <div style={{ opacity: nIn, display: 'flex', alignItems: 'center', gap: P ? 12 : 24 }}>
            <span style={{ fontSize: P ? 40 : 46 }}><Arrow color={CLAUDE.INK_SOFT} /></span>
            {lab(noiseLabel)}
            <span style={{ fontSize: P ? 40 : 46 }}><Arrow color={CLAUDE.INK_SOFT} /></span>
            <STGrid g={noisy} cell={c1} />
          </div>
          {!P && <div style={{ opacity: kIn, display: 'flex', alignItems: 'center', gap: 24 }}>
            <span style={{ fontSize: 46 }}><Arrow color={CLAUDE.INK_SOFT} /></span>
            <Pill text={netLabel} size={40} accent />
          </div>}
        </div>
        {P && <div style={{ opacity: kIn, marginTop: 20, display: 'flex', alignItems: 'center', gap: 18 }}>
          <span style={{ fontSize: 40 }}><Arrow color={CLAUDE.INK_SOFT} rot={90} /></span>
          <Pill text={netLabel} size={40} accent />
        </div>}
      </div>
      {/* generation row */}
      <div style={{ position: 'absolute', left: S.x, top: genTop, width: S.w, opacity: gIn }}>
        <div style={{ marginBottom: 18, display: 'flex', alignItems: 'center', gap: 18, flexWrap: 'wrap' }}>
          <Pill text={genLabel} size={P ? 40 : 40} />
          <div style={{ opacity: promptIn }}><Pill text={promptLabel} size={P ? 36 : 36} accent /></div>
        </div>
        <div style={{ display: 'flex', flexDirection: P ? 'column' : 'row', flexWrap: 'nowrap', gap: P ? 18 : 12, alignItems: P ? 'flex-start' : 'flex-start' }}>
          {PROG.map((g, i) => (
            <div key={i} style={{ opacity: pIn(i), display: 'flex', flexDirection: P ? 'row' : 'column', alignItems: P ? 'center' : 'flex-start', gap: P ? 22 : 12 }}>
              <STGrid g={g} cell={c2} />
              <Pill text={i === PROG.length - 1 ? 'clip' : `step ${stepsArr[i]} · σ ${sig[i] >= 10 ? sig[i].toFixed(0) : sig[i].toFixed(1)}`} size={P ? 32 : 28} mono fill={i === PROG.length - 1 ? ACC_TEXT : CLAUDE.INK} />
            </div>
          ))}
        </div>
      </div>
      <div style={{ position: 'absolute', ...(P ? { left: S.x + 600, top: genTop + 90 + 2 * 130 } : { right: 1920 - S.r, top: genTop - 4 }), opacity: gIn }}>
        <ToyTag P={P} text={P ? 'TOY — not Veo' : toyLabel} />
      </div>
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// FvLatent — B05: compress in space and time, denoise there, decode
// ===========================================================================
export const fvLatentSchema = z.object({
  title: z.string().default('Work small: the latent space'),
  rawLabel: z.string().default('8 s of 1080p'),
  rawSize: z.string().default('1.19 GB raw'),
  encLabel: z.string().default('encoder'),
  latLabel: z.string().default('latent'),
  latSub: z.string().default('squeezed in space + time'),
  loopLabel: z.string().default('diffusion runs here'),
  decLabel: z.string().default('decoder'),
  outLabel: z.string().default('pixels'),
  stated: z.string().default('Veo report: latent diffusion, compressed video + audio'),
  unpublished: z.string().default('Not published by Google: how small the latent is'),
  sparkLine: z.string().default('Denoise small, decode big.'),
  durationSeconds: z.number().optional(),
});
export const fvLatentMeta = durMeta(6);
const FrameStack: React.FC<{ n: number; w: number; h: number; dx: number; dy: number; fill: string; a?: number }> = ({ n, w, h, dx, dy, fill, a = 1 }) => (
  <svg width={w + dx * (n - 1) + 4} height={h + dy * (n - 1) + 4} style={{ display: 'block', opacity: a, overflow: 'visible' }}>
    {Array.from({ length: n }, (_, k) => n - 1 - k).map((k) => (
      <rect key={k} x={2 + dx * k} y={2 + dy * (n - 1 - k)} width={w} height={h} rx={8} fill={fill} stroke={CLAUDE.CARD} strokeWidth={3} />
    ))}
  </svg>
);
const Funnel: React.FC<{ w: number; h: number; narrowRight: boolean; label: string; size: number; a?: number }> = ({ w, h, narrowRight, label, size, a = 1 }) => (
  <div style={{ position: 'relative', width: w, height: h, opacity: a }}>
    <svg width={w} height={h} style={{ position: 'absolute', left: 0, top: 0 }}>
      <path d={narrowRight ? `M0 0 L${w} ${h * 0.3} L${w} ${h * 0.7} L0 ${h} Z` : `M0 ${h * 0.3} L${w} 0 L${w} ${h} L0 ${h * 0.7} Z`} fill={CLAUDE.INK} />
    </svg>
    <div style={{ position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontSize: size, color: CLAUDE.CARD }}>{label}</div>
  </div>
);
export const FvLatent: React.FC<z.infer<typeof fvLatentSchema>> = ({ title, rawLabel, rawSize, encLabel, latLabel, latSub, loopLabel, decLabel, outLabel, stated, unpublished, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const rIn = ease(ramp(t, 0.03, 0.12));
  const eIn = ease(ramp(t, 0.14, 0.22));
  const lIn = ease(ramp(t, 0.22, 0.3));
  const loopIn = ease(ramp(t, 0.32, 0.4));
  const dIn = ease(ramp(t, 0.44, 0.52));
  const oIn = ease(ramp(t, 0.5, 0.58));
  const sIn = ease(ramp(t, 0.6, 0.68));
  const uIn = ease(ramp(t, 0.68, 0.76));
  const spin = t * 720;
  const fsz = P ? 34 : 34;
  const raw = <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 14, opacity: rIn }}>
    <FrameStack n={6} w={P ? 300 : 300} h={P ? 170 : 170} dx={P ? 18 : 20} dy={P ? 14 : 16} fill={LINE} />
    <Pill text={rawLabel} size={fsz} />
    <Pill text={rawSize} size={fsz + 6} accent />
  </div>;
  const latent = <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14, opacity: lIn }}>
    <div style={{ position: 'relative', width: P ? 220 : 220, height: P ? 170 : 170, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
      <svg width={220} height={170} style={{ position: 'absolute', opacity: loopIn, overflow: 'visible' }}>
        <circle cx={110} cy={85} r={80} fill="none" stroke={CLAUDE.INK_SOFT} strokeWidth={4} strokeDasharray="14 12" transform={`rotate(${spin} 110 85)`} />
      </svg>
      <FrameStack n={3} w={90} h={64} dx={12} dy={10} fill={ACC_TEXT} />
    </div>
    <Pill text={latLabel} size={fsz + 4} accent />
    <Pill text={latSub} size={fsz - 4} fill={CLAUDE.INK_SOFT} />
  </div>;
  const out = <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 14, opacity: oIn }}>
    <FrameStack n={6} w={P ? 250 : 260} h={P ? 140 : 150} dx={P ? 16 : 18} dy={P ? 12 : 14} fill={LINE} />
    <Pill text={outLabel} size={fsz} />
  </div>;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      {!P ? (
        <div style={{ position: 'absolute', left: S.x, top: 220, width: S.w, display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
          {raw}
          <Funnel w={180} h={220} narrowRight label={encLabel} size={30} a={eIn} />
          <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10 }}>
            {latent}
            <div style={{ opacity: loopIn }}><Pill text={loopLabel} size={32} /></div>
          </div>
          <Funnel w={180} h={220} narrowRight={false} label={decLabel} size={30} a={dIn} />
          {out}
        </div>
      ) : (
        <div style={{ position: 'absolute', left: S.x, top: 290, width: S.w }}>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
            {raw}
            <Funnel w={130} h={190} narrowRight label="" size={28} a={eIn} />
            {latent}
          </div>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginTop: 34 }}>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 12, opacity: eIn }}>
              <Pill text={`1 · ${encLabel}`} size={32} />
              <div style={{ opacity: loopIn }}><Pill text={`2 · ${loopLabel}`} size={32} /></div>
              <div style={{ opacity: dIn }}><Pill text={`3 · ${decLabel}`} size={32} /></div>
            </div>
            <Funnel w={130} h={170} narrowRight={false} label="" size={28} a={dIn} />
            {out}
          </div>
        </div>
      )}
      <div style={{ position: 'absolute', left: S.x, top: P ? 1080 : 700, width: P ? S.w : S.w - 260, display: 'flex', flexDirection: 'column', gap: P ? 18 : 20, alignItems: 'flex-start' }}>
        <div style={{ opacity: sIn }}><Pill text={stated} size={P ? 32 : 36} style={{ whiteSpace: 'normal', lineHeight: 1.3, borderRadius: 24 }} /></div>
        <div style={{ opacity: uIn }}><Pill text={unpublished} size={P ? 32 : 36} accent style={{ whiteSpace: 'normal', lineHeight: 1.3, borderRadius: 24 }} /></div>
      </div>
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// FvToy — B06: frame-by-frame vs whole-clip denoising (our toy run)
// ===========================================================================
export const fvToySchema = z.object({
  title: z.string().default('Denoise the whole clip together'),
  frameLabel: z.string().default('frame by frame'),
  clipLabel: z.string().default('whole clip at once'),
  jumpWord: z.string().default('jump'),
  unit: z.string().default('px / frame'),
  axisLabel: z.string().default('time ↓ · space →'),
  toyLabel: z.string().default('TOY — not Veo'),
  sparkLine: z.string().default('Together, it holds steady.'),
  durationSeconds: z.number().optional(),
});
export const fvToyMeta = durMeta(6);
export const FvToy: React.FC<z.infer<typeof fvToySchema>> = ({ title, frameLabel, clipLabel, jumpWord, unit, toyLabel, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const aIn = ease(ramp(t, 0.03, 0.12));
  const bIn = ease(ramp(t, 0.2, 0.3));
  const mIn = ease(ramp(t, 0.5, 0.6));
  const nIn = ease(ramp(t, 0.66, 0.74));
  const play = (t * 2.2) % 1;                       // playback loops ~2x across the beat
  const fi = Math.min(FV.T - 1, Math.floor(play * FV.T));
  const cell = P ? 18 : 22, scell = P ? 26 : 22;
  const cols = [
    { label: frameLabel, g: FRAME, jump: FV.frameJump, a: aIn, best: false },
    { label: clipLabel, g: CLIP, jump: FV.clipJump, a: bIn, best: true },
  ];
  const colW = P ? S.w : 820;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      {cols.map((c, i) => (
        <div key={i} style={{ position: 'absolute', left: P ? S.x : S.x + i * (colW + 88), top: P ? 270 + i * 440 : 200, width: colW, opacity: c.a,
          display: 'flex', flexDirection: P ? 'row' : 'column', gap: P ? 30 : 20, alignItems: 'flex-start' }}>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
            <Pill text={c.label} size={P ? 40 : 42} accent={c.best} />
            <STGrid g={c.g} cell={cell} playhead={play} />
            {!P && <Strip row={c.g[fi]} cell={scell} />}
          </div>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 14, opacity: mIn, marginTop: P ? 70 : 0 }}>
            {P && <Strip row={c.g[fi]} cell={11} />}
            <div style={{ display: 'flex', flexDirection: P ? 'column' : 'row', alignItems: P ? 'flex-start' : 'baseline', gap: 16 }}>
              <Pill text={jumpWord} size={P ? 34 : 36} fill={CLAUDE.INK_SOFT} />
              <span style={{ fontFamily: SERIF, fontSize: P ? 110 : 110, lineHeight: 1, color: c.best ? ACC_TEXT : CLAUDE.INK }}>{c.jump.toFixed(2)}</span>
              <Pill text={unit} size={P ? 30 : 32} fill={CLAUDE.INK_SOFT} />
            </div>
          </div>
        </div>
      ))}
      <div style={{ position: 'absolute', left: S.x, top: P ? 1150 : 860, width: P ? S.w : S.w - 320, display: 'flex', gap: P ? 12 : 16, flexWrap: 'wrap', opacity: nIn }}>
        <Pill text={`${FV.nSamples} samples each`} size={P ? 30 : 32} />
        <Pill text={`${Math.round(FV.frameOverMax * 100)}% of frame-by-frame jumps beat any real speed`} size={P ? 30 : 32} style={{ whiteSpace: P ? 'normal' : 'pre', lineHeight: 1.25, borderRadius: 24 }} />
        <ToyTag P={P} text={toyLabel} />
      </div>
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// FvLearned — B07: learned from captioned video; audio with the picture; Flow's controls
// ===========================================================================
export const fvLearnedSchema = z.object({
  title: z.string().default('Learned from video, with sound'),
  dataLabel: z.string().default('captioned videos'),
  learned: z.array(z.string()).default(['light', 'motion', 'materials', 'cameras']),
  audioLabel: z.string().default('Veo 3: sound made with the picture'),
  audioKinds: z.array(z.string()).default(['dialogue', 'effects', 'ambience']),
  flowLabel: z.string().default('Flow adds'),
  controls: z.array(z.string()).default(['camera moves', 'reuse characters + scenes', 'extend a clip']),
  sparkLine: z.string().default('Learned, then directed.'),
  durationSeconds: z.number().optional(),
});
export const fvLearnedMeta = durMeta(6);
export const FvLearned: React.FC<z.infer<typeof fvLearnedSchema>> = ({ title, dataLabel, learned, audioLabel, audioKinds, flowLabel, controls, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const dIn = ease(ramp(t, 0.03, 0.12));
  const lIn = (i: number) => ease(ramp(t, 0.1 + i * 0.05, 0.16 + i * 0.05));
  const aIn = ease(ramp(t, 0.36, 0.44));
  const kIn = (i: number) => ease(ramp(t, 0.44 + i * 0.04, 0.5 + i * 0.04));
  const fIn = ease(ramp(t, 0.6, 0.68));
  const cIn = (i: number) => ease(ramp(t, 0.66 + i * 0.05, 0.72 + i * 0.05));
  const colW = P ? S.w : 540, gap = 54;
  const col = (i: number): React.CSSProperties => P
    ? { left: S.x, top: [270, 615, 960][i], width: S.w, height: [325, 325, 330][i] }
    : { left: S.x + i * (colW + gap), top: 200, width: colW, height: 680 };
  const thumbs = Array.from({ length: 6 }, (_, i) => i);
  const play = ramp(t, 0.36, 1);
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Card style={{ ...col(0), opacity: dIn, padding: P ? '24px 28px' : '30px 32px', display: 'flex', flexDirection: P ? 'row' : 'column', gap: 22 }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 16, flexShrink: 0 }}>
          <Pill text={dataLabel} size={P ? 36 : 38} />
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, auto)', gap: 12 }}>
            {thumbs.map((i) => (
              <svg key={i} width={P ? 120 : 150} height={P ? 72 : 96} style={{ borderRadius: 8 }}>
                <rect width="100%" height="100%" fill={['#3F4A63', '#888273', '#5E6B57', '#6B4E45', '#7E5A4A', '#3F4A63'][i]} />
                <circle cx={(P ? 120 : 150) * (0.3 + 0.08 * i)} cy={(P ? 72 : 96) * 0.45} r={P ? 12 : 16} fill="#F2C98F" />
                <rect y={(P ? 72 : 96) * 0.72} width="100%" height="28%" fill="#C9C4B5" opacity={0.6} />
              </svg>
            ))}
          </div>
        </div>
        <div style={{ display: 'flex', flexDirection: P ? 'column' : 'row', flexWrap: 'wrap', gap: 14 }}>
          {learned.map((l, i) => <div key={i} style={{ opacity: lIn(i) }}><Pill text={l} size={P ? 38 : 48} accent={i === 0} /></div>)}
        </div>
      </Card>
      <Card style={{ ...col(1), opacity: aIn, padding: P ? '24px 28px' : '30px 32px', display: 'flex', flexDirection: 'column', gap: 18 }}>
        <Pill text={audioLabel} size={P ? 34 : 40} style={{ whiteSpace: 'normal', lineHeight: 1.25, borderRadius: 24, alignSelf: 'flex-start' }} />
        <svg width={P ? S.w - 56 : colW - 64} height={P ? 70 : 130}>
          {Array.from({ length: 12 }, (_, i) => (
            <rect key={i} x={i * ((P ? S.w - 56 : colW - 64) / 12) + 3} y={4} width={(P ? S.w - 56 : colW - 64) / 12 - 6} height={P ? 62 : 122} rx={6}
              fill={i / 12 < play ? LINE : '#C9C4B5'} />
          ))}
        </svg>
        <svg width={P ? S.w - 56 : colW - 64} height={P ? 56 : 130}>
          {Array.from({ length: 48 }, (_, i) => {
            const W = P ? S.w - 56 : colW - 64, H = P ? 56 : 130;
            const hh = H * (0.2 + 0.8 * Math.abs(Math.sin(i * 0.9) * Math.cos(i * 0.31 + 1)));
            return <rect key={i} x={i * (W / 48) + 2} y={(H - hh) / 2} width={W / 48 - 5} height={hh} rx={3} fill={i / 48 < play ? ACC_TEXT : '#C9C4B5'} />;
          })}
        </svg>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 12 }}>
          {audioKinds.map((k, i) => <div key={i} style={{ opacity: kIn(i) }}><Pill text={k} size={P ? 34 : 44} /></div>)}
        </div>
      </Card>
      <Card style={{ ...col(2), opacity: fIn, padding: P ? '24px 28px' : '30px 32px', display: 'flex', flexDirection: P ? 'row' : 'column', flexWrap: 'wrap', alignContent: 'flex-start', gap: P ? 16 : 34 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
          <Img src={staticFile('logos/google/google-01.svg')} style={{ width: P ? 64 : 72, height: P ? 64 : 72 }} />
          <span style={{ fontFamily: SERIF, fontSize: P ? 88 : 80, color: CLAUDE.INK, lineHeight: 1 }}>{flowLabel}</span>
        </div>{P && <div style={{ flexBasis: '100%', height: 0 }} />}
        {controls.map((c, i) => <div key={i} style={{ opacity: cIn(i) }}><Pill text={c} size={P ? 38 : 46} accent={i === 1} style={{ whiteSpace: 'normal', lineHeight: 1.25, borderRadius: 30 }} /></div>)}
      </Card>
      <Spark st={st} text={sparkLine} at={0.88} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// FvLimits — B08: short clips, broken physics, SynthID
// ===========================================================================
export const fvLimitsSchema = z.object({
  title: z.string().default('The limits'),
  clipLen: z.number().default(8),
  clipLabel: z.string().default('8 s per clip'),
  fails: z.array(z.string()).default(['hands', 'liquids', 'objects passing through', 'text']),
  synthTitle: z.string().default('SynthID'),
  synthLines: z.array(z.string()).default(['invisible watermark in every Veo video', 'visible mark: see FACTCHECK']),
  sparkLine: z.string().default('Real-looking is not real.'),
  durationSeconds: z.number().optional(),
});
export const fvLimitsMeta = durMeta(6);
const FailGlyph: React.FC<{ k: number; s: number }> = ({ k, s }) => (
  <svg width={s} height={s} viewBox="0 0 100 100" style={{ flexShrink: 0 }}>
    <rect x={2} y={2} width={96} height={96} rx={18} fill="#F1EFE7" />
    {k === 0 && <g fill="none" stroke={LINE} strokeWidth={7} strokeLinecap="round">
      {[22, 36, 50, 64, 78].map((x, i) => <line key={i} x1={x} y1={64} x2={x + (i - 2) * 3} y2={i === 5 ? 30 : 22 + Math.abs(i - 2) * 6} />)}
      <path d="M18 64 Q50 92 82 64" /></g>}
    {k === 1 && <path d="M50 14 C30 44 24 56 24 66 A26 26 0 0 0 76 66 C76 56 70 44 50 14 Z" fill="none" stroke={LINE} strokeWidth={7} />}
    {k === 2 && <g><rect x={16} y={30} width={44} height={44} rx={6} fill="none" stroke={LINE} strokeWidth={7} /><rect x={42} y={24} width={42} height={42} rx={6} fill="none" stroke={ACC_TEXT} strokeWidth={7} /></g>}
    {k === 3 && <g fill="none" stroke={LINE} strokeWidth={7} strokeLinecap="round"><path d="M18 30 L34 30 M26 30 L26 72" /><path d="M44 72 L56 30 L68 72 M49 56 L63 56" /><path d="M76 30 L84 72" /></g>}
  </svg>
);
export const FvLimits: React.FC<z.infer<typeof fvLimitsSchema>> = ({ title, clipLen, clipLabel, fails, synthTitle, synthLines, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const lIn = ease(ramp(t, 0.03, 0.12));
  const grow = ease(ramp(t, 0.06, 0.22));
  const fIn = (i: number) => ease(ramp(t, 0.24 + i * 0.07, 0.3 + i * 0.07));
  const sIn = ease(ramp(t, 0.56, 0.64));
  const reveal = ease(ramp(t, 0.66, 0.76));
  const sl = (i: number) => ease(ramp(t, 0.64 + i * 0.08, 0.7 + i * 0.08));
  const barW = P ? S.w : 760;
  const g = P ? 96 : 110;
  const failTop = P ? 480 : 410;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 290 : 200, width: barW, opacity: lIn }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 18, marginBottom: 14 }}>
          <Pill text={clipLabel} size={P ? 44 : 44} accent />
        </div>
        <svg width={barW} height={70}>
          <rect x={0} y={14} width={barW} height={44} rx={10} fill="#F1EFE7" />
          <rect x={0} y={14} width={barW * grow} height={44} rx={10} fill={LINE} />
          {Array.from({ length: clipLen + 1 }, (_, i) => <rect key={i} x={Math.min(barW - 4, (barW * i) / clipLen)} y={62} width={4} height={8} fill={CLAUDE.INK_SOFT} />)}
        </svg>
      </div>
      <div style={{ position: 'absolute', left: S.x, top: failTop, width: P ? S.w : 760, display: 'flex', flexDirection: 'column', gap: P ? 16 : 18 }}>
        {fails.map((f, i) => (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 24, opacity: fIn(i), transform: `translateY(${(1 - fIn(i)) * 18}px)` }}>
            <FailGlyph k={i} s={P ? g : 100} />
            <Pill text={f} size={P ? 42 : 42} />
          </div>
        ))}
      </div>
      <Card style={{ left: P ? S.x : S.x + 880, top: P ? 990 : 200, width: P ? S.w : S.r - (S.x + 880), height: P ? 315 : 700, opacity: sIn,
        padding: P ? '24px 28px' : '34px 36px', display: 'flex', flexDirection: P ? 'row' : 'column', gap: P ? 26 : 26 }}>
        <svg width={P ? 300 : 776} height={P ? 200 : 330} style={{ borderRadius: 12, flexShrink: 0 }}>
          <rect width="100%" height="100%" fill="#3F4A63" />
          <rect y="65%" width="100%" height="35%" fill="#888273" />
          <circle cx="70%" cy="32%" r={P ? 30 : 48} fill="#F2C98F" />
          {Array.from({ length: 120 }, (_, i) => (
            <circle key={i} cx={`${((i * 37) % 100) + 0.5}%`} cy={`${((i * 61) % 100) + 0.5}%`} r={P ? 4 : 6} fill="#F1EFE7" opacity={0.85 * reveal} />
          ))}
        </svg>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 16, alignItems: 'flex-start' }}>
          <span style={{ fontFamily: SERIF, fontSize: P ? 88 : 80, color: CLAUDE.INK, lineHeight: 1 }}>{synthTitle}</span>
          {synthLines.map((s, i) => (
            <div key={i} style={{ opacity: sl(i) }}><Pill text={s} size={P ? 30 : 34} accent={i === 0} style={{ whiteSpace: 'normal', lineHeight: 1.25, borderRadius: 22 }} /></div>
          ))}
        </div>
      </Card>
      <Spark st={st} text={sparkLine} at={0.88} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// FvSculpt — B09: static, sculpted into what a camera would most likely have seen
// ===========================================================================
export const fvSculptSchema = z.object({
  title: z.string().default('It never films anything'),
  startLabel: z.string().default('static'),
  endLabel: z.string().default('what a camera would most likely see'),
  toyLabel: z.string().default('TOY — not Veo'),
  sparkLine: z.string().default('Static, sculpted.'),
  durationSeconds: z.number().optional(),
});
export const fvSculptMeta = durMeta(5);
export const FvSculpt: React.FC<z.infer<typeof fvSculptSchema>> = ({ title, startLabel, endLabel, toyLabel, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const gIn = ease(ramp(t, 0.02, 0.1));
  const p = ramp(t, 0.1, 0.75) * (PROG.length - 1);
  const k = Math.min(PROG.length - 2, Math.floor(p));
  const g = mix(PROG[k], PROG[k + 1], ease(p - k));
  const eIn = ease(ramp(t, 0.7, 0.78));
  const cell = P ? 29 : 26;
  const gw = FV.X * cell;
  const sig = FV.progSigma as unknown as number[];
  const sNow = lerp(sig[k], sig[k + 1], ease(p - k));
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: P ? S.x + (S.w - gw) / 2 : S.x, top: P ? 330 : 210, opacity: gIn }}>
        <STGrid g={g} cell={cell} />
      </div>
      <div style={{ position: 'absolute', ...(P ? { left: S.x, top: 330 + 16 * cell + 40, width: S.w } : { left: S.x + gw + 60, top: 230, width: S.r - (S.x + gw + 60) }),
        display: 'flex', flexDirection: 'column', gap: P ? 20 : 30, alignItems: 'flex-start', opacity: gIn }}>
        <Pill text={startLabel} size={P ? 44 : 44} fill={CLAUDE.INK_SOFT} a={1 - 0.5 * eIn} />
        <div style={{ display: 'flex', alignItems: 'baseline', gap: 16 }}>
          <Pill text="noise σ" size={P ? 34 : 34} mono />
          <span style={{ fontFamily: SERIF, fontSize: P ? 110 : 120, lineHeight: 1, color: CLAUDE.INK }}>{sNow >= 10 ? sNow.toFixed(0) : sNow.toFixed(2)}</span>
        </div>
        <div style={{ opacity: eIn, transform: `translateY(${(1 - eIn) * 14}px)` }}>
          <Pill text={endLabel} size={P ? 40 : 42} accent style={{ whiteSpace: 'normal', lineHeight: 1.25, borderRadius: 26 }} />
        </div>
        <ToyTag P={P} text={toyLabel} />
      </div>
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};
