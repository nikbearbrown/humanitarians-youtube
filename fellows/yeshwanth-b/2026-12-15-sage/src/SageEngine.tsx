import React from 'react';
import { AbsoluteFill, Img, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';

/**
 * SageEngine — concept beats for "SAGE: The AI Compliance Assistant That Shows Its Evidence" (ai-explainer,
 * claude-hai). SAGE is Yeshwanth Balaji's project (Secure AI Governance Engine). Every component lays itself out for
 * 16:9 (1920x1080) or 9:16 (1080x1920) from useVideoConfig, so one component backs the landscape id and its *916 id.
 *
 *   SageProblem    a policy question; two poor options (ask legal: slow; a generic chatbot: can invent policy) and
 *                  SAGE in between (grounded, automated, auditable)
 *   SageWhyNow     three evidence cards (a funding round, a regulator's notice, a trust survey) and one conclusion
 *   SageAnswer     a real stored answer: the question, the verdict and risk chips, citations whose quotes verify
 *   SagePipeline   five stages (guard, retrieve, reason, verify, record), each with the tools behind it
 *   SageStack      six tiles: a current AI trend, what SAGE uses for it, and the tools' logos
 *   SageBench      a benchmark: before/after bars for two retrieval metrics, the fusion line of code, a trade-off
 *   SageVerify     the quote check's own outcome codes, one verified and four that fail, then the measured result
 *   SageGuards     the guard layers, then bars: attacks caught by patterns alone vs all layers, and normal
 *                  questions blocked
 *   SageTerminal   a terminal window replaying real commands and their real output
 *   SageLimits     a headline accuracy and its spread across question types, plus two failure notes
 *   SageNext       what is being built now, then the v2 design: artifact + rule pack, findings, adapters
 *
 * Reveals are driven by `cues` (seconds from the beat start), placed on the spoken phrases by make_sheet.py.
 * Palette: the Claude fidelity palette. Terracotta is the one accent and never colours text or a horizontal bar
 * (GATE T reads both as accent text); it marks borders, vertical bars and markers. Brand: the channel handle as ink
 * serif TEXT. Icons come from icons/svg (inner markup in `icons`), company marks from icons/logos (`logos`).
 *
 * Type floor (GATE T, 1.9% of frame height): landscape sans/mono >= 40, serif >= 50, caps labels >= 30;
 * portrait sans/mono 72, serif 92, caps labels 52. Portrait content stays inside y 400-1670.
 */

const SERIF = CLAUDE_FONT.serif;
const SANS = CLAUDE_FONT.ui;
const MONO = CLAUDE_FONT.mono;
const OK = '#3F7D4E';
const OK_BG = '#E4EFE3';
const WARN = '#A44A32';
const BAR_BEFORE = '#C9C4B3';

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
  const reveal = (at: number | undefined) =>
    at === undefined ? 1 : Math.min(1, spring({ frame: frame - Math.round(at * fps), fps,
      config: { damping: 22, stiffness: 140, mass: 0.7 } }));
  const ramp = (a: number, b: number) => interpolate(t, [a, b], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return { frame, fps, width, height, portrait, t, reveal, ramp };
}

const Ico: React.FC<{ n: string; size: number; color?: string; sw?: number; style?: React.CSSProperties }> = ({ n, size, color = CLAUDE.INK, sw = 2, style }) => {
  const { icons } = React.useContext(Ctx);
  return <svg viewBox="0 0 24 24" width={size} height={size} fill="none" stroke={color} strokeWidth={sw} strokeLinecap="round"
    strokeLinejoin="round" style={{ flexShrink: 0, ...style }} dangerouslySetInnerHTML={{ __html: icons[n] ?? '' }} />;
};

const Logo: React.FC<{ n: string; h: number; w?: number; style?: React.CSSProperties }> = ({ n, h, w, style }) => {
  const { logos } = React.useContext(Ctx);
  return logos[n] ? <Img src={logos[n]} style={{ height: h, width: w ?? h, objectFit: 'contain', flexShrink: 0, ...style }} /> : null;
};

const cardStyle: React.CSSProperties = { background: CLAUDE.CARD, border: `2px solid ${CLAUDE.BORDER}`, borderRadius: 22,
  boxShadow: '0 8px 24px rgba(61,57,41,0.08)', boxSizing: 'border-box' };

const Handle: React.FC = () => {
  const { handle } = React.useContext(Ctx);
  const { portrait } = useClock();
  return <div style={{ position: 'absolute', fontFamily: SERIF, color: CLAUDE.INK, lineHeight: 1, whiteSpace: 'nowrap',
    ...(portrait ? { left: 54, top: 100, fontSize: 86 } : { right: 96, bottom: 62, fontSize: 36 }) }}>{handle}</div>;
};

const Source: React.FC<{ text: string; textP?: string; o?: number }> = ({ text, textP, o = 1 }) => {
  const { portrait } = useClock();
  const s = portrait ? (textP || '') : text;
  if (!s) return null;
  return <div style={{ position: 'absolute', opacity: o, fontFamily: SANS, color: CLAUDE.INK_SOFT, lineHeight: 1.15,
    ...(portrait ? { left: 54, right: 54, top: 1700, fontSize: 52, letterSpacing: 2, textAlign: 'center' } : { left: 96, right: 520, bottom: 60, fontSize: 40 }) }}>{s}</div>;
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

const Tag: React.FC<{ text: string; size: number; style?: React.CSSProperties }> = ({ text, size, style }) => (
  <div style={{ fontFamily: SANS, fontSize: size, color: CLAUDE.INK_SOFT, letterSpacing: 2, textTransform: 'uppercase', ...style }}>{text}</div>
);

const Chip: React.FC<{ text: string; size: number; tone?: 'ok' | 'warn' | 'ink'; style?: React.CSSProperties }> = ({ text, size, tone = 'ink', style }) => {
  const c = tone === 'ok' ? { color: OK, background: OK_BG } : tone === 'warn' ? { color: WARN, background: '#F6E5DE' } : { color: CLAUDE.INK, background: CLAUDE.PILL };
  return <span style={{ fontFamily: SANS, fontSize: size, letterSpacing: 2, textTransform: 'uppercase', borderRadius: 999,
    padding: `${size * 0.12}px ${size * 0.5}px`, whiteSpace: 'nowrap', display: 'inline-block', ...c, ...style }}>{text}</span>;
};

// A right-pointing chevron drawn as a stroke (never a text glyph).
const Chevron: React.FC<{ size: number; o?: number; down?: boolean }> = ({ size, o = 1, down }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" style={{ opacity: o, flexShrink: 0, transform: down ? 'rotate(90deg)' : undefined }}>
    <path d="M4 12 H18 M13 6 L19 12 L13 18" fill="none" stroke={CLAUDE.INK_SOFT} strokeWidth={2} strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

// ─────────────────────────────────────────────────────────────────────────────
// 1. SageProblem — cues: [question, option 0, option 1, option 2]

export const sageProblemSchema = z.object({
  ...base,
  question: z.string().default(''),
  questionP: z.string().default(''),
  options: z.array(z.object({ icon: z.string(), title: z.string(), sub: z.string(), subP: z.string().default(''), good: z.boolean().default(false) })).default([]),
});

const ProblemInner: React.FC<z.infer<typeof sageProblemSchema>> = ({ title, titleP, source, sourceP, question, questionP, options, cues }) => {
  const { portrait: pv, reveal } = useClock();
  const qIn = reveal(cues[0]);
  const Mark: React.FC<{ good: boolean; size: number }> = ({ good, size }) =>
    <Ico n={good ? 'circle-check' : 'circle-x'} size={size} color={good ? OK : WARN} sw={2} />;
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={qIn}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 410, display: 'flex', alignItems: 'center', gap: 24, ...rise(qIn) }}>
          <Ico n="message-2" size={92} />
          <div style={{ ...cardStyle, padding: '20px 30px', fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK, lineHeight: 1.05 }}>{questionP || question}</div>
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 760, display: 'flex', flexDirection: 'column', gap: 34 }}>
          {options.map((o, i) => (
            <div key={i} style={{ ...cardStyle, padding: '22px 30px', display: 'flex', alignItems: 'center', gap: 26,
              border: o.good ? `5px solid ${CLAUDE.SPARK}` : cardStyle.border, ...rise(reveal(cues[1 + i])) }}>
              <Ico n={o.icon} size={92} />
              <div style={{ flex: 1 }}>
                <div style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK, lineHeight: 1.05 }}>{o.title}</div>
                <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.1 }}>{o.subP || o.sub}</div>
              </div>
              <Mark good={o.good} size={92} />
            </div>
          ))}
        </div>
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={qIn}>
      <div style={{ position: 'absolute', left: 96, right: 96, top: 190, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 28, ...rise(qIn) }}>
        <Ico n="message-2" size={72} />
        <div style={{ ...cardStyle, padding: '20px 40px', fontFamily: SERIF, fontSize: 64, color: CLAUDE.INK }}>{question}</div>
      </div>
      <div style={{ position: 'absolute', left: 96, right: 96, top: 420, display: 'flex', gap: 40, alignItems: 'stretch' }}>
        {options.map((o, i) => (
          <div key={i} style={{ flex: 1, ...cardStyle, padding: '36px 36px', display: 'flex', flexDirection: 'column', gap: 22,
            border: o.good ? `5px solid ${CLAUDE.SPARK}` : cardStyle.border, ...rise(reveal(cues[1 + i])) }}>
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
              <Ico n={o.icon} size={84} />
              <Mark good={o.good} size={72} />
            </div>
            <div style={{ fontFamily: SERIF, fontSize: 64, color: CLAUDE.INK, lineHeight: 1.05 }}>{o.title}</div>
            <div style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.INK_SOFT, lineHeight: 1.2 }}>{o.sub}</div>
          </div>
        ))}
      </div>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 2. SageWhyNow — cues: [card 0..n-1, conclusion]

export const sageWhyNowSchema = z.object({
  ...base,
  cards: z.array(z.object({ logo: z.string().default(''), icon: z.string().default(''), big: z.string(), sub: z.string(), subP: z.string().default('') })).default([]),
  conclusion: z.string().default(''),
});

const WhyNowInner: React.FC<z.infer<typeof sageWhyNowSchema>> = ({ title, titleP, source, sourceP, cards, conclusion, cues }) => {
  const { portrait: pv, reveal } = useClock();
  const cIn = reveal(cues[cards.length]);
  const Mark: React.FC<{ c: { logo: string; icon: string }; h: number; w: number }> = ({ c, h, w }) =>
    c.logo ? <Logo n={c.logo} h={h} w={w} style={{ objectPosition: 'left center' }} /> : <Ico n={c.icon} size={h} />;
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={reveal(cues[0])}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 400, display: 'flex', flexDirection: 'column', gap: 30 }}>
          {cards.map((c, i) => (
            <div key={i} style={{ ...cardStyle, padding: '22px 30px', ...rise(reveal(cues[i])) }}>
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 20 }}>
                <div style={{ fontFamily: SERIF, fontSize: 110, color: CLAUDE.INK, lineHeight: 1 }}>{c.big}</div>
                <Mark c={c} h={c.logo ? 70 : 92} w={c.logo ? 250 : 92} />
              </div>
              <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, lineHeight: 1.1, marginTop: 10 }}>{c.subP || c.sub}</div>
            </div>
          ))}
          {conclusion && <div style={{ fontFamily: SERIF, fontSize: 110, color: CLAUDE.INK, textAlign: 'center', lineHeight: 1.05, marginTop: 10, ...rise(cIn) }}>{conclusion}</div>}
        </div>
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={reveal(cues[0])}>
      <div style={{ position: 'absolute', left: 96, right: 96, top: 200, display: 'flex', gap: 40 }}>
        {cards.map((c, i) => (
          <div key={i} style={{ flex: 1, ...cardStyle, padding: '34px 36px', height: 520, display: 'flex', flexDirection: 'column', gap: 24, ...rise(reveal(cues[i])) }}>
            <div style={{ height: 80, display: 'flex', alignItems: 'center' }}><Mark c={c} h={c.logo ? 64 : 80} w={c.logo ? 260 : 80} /></div>
            <div style={{ fontFamily: SERIF, fontSize: 84, color: CLAUDE.INK, lineHeight: 1 }}>{c.big}</div>
            <div style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.INK_SOFT, lineHeight: 1.22 }}>{c.sub}</div>
          </div>
        ))}
      </div>
      {conclusion && <div style={{ position: 'absolute', left: 96, right: 96, top: 790, textAlign: 'center', fontFamily: SERIF, fontSize: 88, color: CLAUDE.INK, ...rise(cIn) }}>
        {conclusion}
        <div style={{ width: 220, height: 8, borderRadius: 4, background: CLAUDE.SPARK, margin: '18px auto 0', opacity: cIn }} />
      </div>}
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 3. SageAnswer — cues: [question, verdict, citation 0..n-1]

export const sageAnswerSchema = z.object({
  ...base,
  label: z.string().default(''),
  labelP: z.string().default(''),
  question: z.string().default(''),
  questionP: z.string().default(''),
  verdict: z.string().default(''),
  risk: z.string().default(''),
  meta: z.string().default(''),
  cites: z.array(z.object({ ref: z.string(), quote: z.string(), quoteP: z.string().default('') })).default([]),
  verifiedLabel: z.string().default('verified'),
});

const AnswerInner: React.FC<z.infer<typeof sageAnswerSchema>> = ({ title, titleP, source, sourceP, label, labelP, question, questionP, verdict, risk, meta, cites, verifiedLabel, cues }) => {
  const { portrait: pv, reveal } = useClock();
  const qIn = reveal(cues[0]);
  const vIn = reveal(cues[1]);
  const cIn = (i: number) => reveal(cues[2 + i]);
  const vOk = (i: number) => reveal((cues[2 + i] ?? 0) + 0.8);
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={qIn}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 395, display: 'flex', flexDirection: 'column', gap: 22 }}>
          <Tag text={labelP || label} size={52} style={{ opacity: qIn }} />
          <div style={{ ...cardStyle, padding: '18px 28px', fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.1, ...rise(qIn) }}>{questionP || question}</div>
          <div style={{ display: 'flex', gap: 20, flexWrap: 'wrap', ...rise(vIn) }}>
            <Chip text={verdict} size={56} tone="ok" /><Chip text={risk} size={56} />
          </div>
          {cites.map((c, i) => (
            <div key={i} style={{ ...cardStyle, borderLeft: `12px solid ${CLAUDE.SPARK}`, padding: '14px 26px', ...rise(cIn(i)) }}>
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                <div style={{ fontFamily: SANS, fontSize: 72, fontWeight: 600, color: CLAUDE.INK }}>{c.ref}</div>
                <div style={{ opacity: vOk(i) }}><Ico n="circle-check" size={80} color={OK} /></div>
              </div>
              <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.06 }}>{c.quoteP || c.quote}</div>
            </div>
          ))}
        </div>
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={qIn}>
      <div style={{ position: 'absolute', left: 96, top: 190, width: 640, display: 'flex', flexDirection: 'column', gap: 30 }}>
        <Tag text={label} size={32} style={{ opacity: qIn }} />
        <div style={{ ...cardStyle, padding: '28px 32px', display: 'flex', gap: 22, alignItems: 'flex-start', ...rise(qIn) }}>
          <Ico n="message-2" size={60} />
          <div style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.INK, lineHeight: 1.25 }}>{question}</div>
        </div>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 18, ...rise(vIn) }}>
          <div style={{ display: 'flex', gap: 18 }}><Chip text={verdict} size={40} tone="ok" /><Chip text={risk} size={40} /></div>
          {meta && <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT }}>{meta}</div>}
        </div>
      </div>
      <div style={{ position: 'absolute', left: 800, right: 96, top: 190, display: 'flex', flexDirection: 'column', gap: 26 }}>
        {cites.map((c, i) => (
          <div key={i} style={{ ...cardStyle, borderLeft: `12px solid ${CLAUDE.SPARK}`, padding: '20px 30px', ...rise(cIn(i)) }}>
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 20 }}>
              <div style={{ fontFamily: SANS, fontSize: 40, fontWeight: 600, color: CLAUDE.INK }}>{c.ref}</div>
              <div style={{ display: 'flex', alignItems: 'center', gap: 10, opacity: vOk(i) }}>
                <Ico n="circle-check" size={48} color={OK} /><Chip text={verifiedLabel} size={30} tone="ok" />
              </div>
            </div>
            <div style={{ fontFamily: SERIF, fontSize: 50, color: CLAUDE.INK, lineHeight: 1.12, marginTop: 8 }}>{c.quote}</div>
          </div>
        ))}
      </div>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 4. SagePipeline — cues: [stage 0..n-1]

export const sagePipelineSchema = z.object({
  ...base,
  stages: z.array(z.object({ icon: z.string(), title: z.string(), sub: z.string(), subP: z.string().default(''), logos: z.array(z.string()).default([]) })).default([]),
});

const PipelineInner: React.FC<z.infer<typeof sagePipelineSchema>> = ({ title, titleP, source, sourceP, stages, cues }) => {
  const { portrait: pv, reveal } = useClock();
  const sIn = (i: number) => reveal(cues[i]);
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={sIn(0)}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 400, display: 'flex', flexDirection: 'column', gap: 22 }}>
          {stages.map((s, i) => (
            <React.Fragment key={i}>
              <div style={{ ...cardStyle, padding: '14px 26px', display: 'flex', alignItems: 'center', gap: 24, ...rise(sIn(i)) }}>
                <div style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.GHOST, width: 56, lineHeight: 1 }}>{i + 1}</div>
                <Ico n={s.icon} size={88} />
                <div style={{ flex: 1 }}>
                  <div style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK, lineHeight: 1 }}>{s.title}</div>
                  <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, lineHeight: 1.05 }}>{s.subP || s.sub}</div>
                </div>
                <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>{s.logos.slice(0, 2).map((l) => <Logo key={l} n={l} h={64} />)}</div>
              </div>
            </React.Fragment>
          ))}
        </div>
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={sIn(0)}>
      <div style={{ position: 'absolute', left: 96, right: 96, top: 230, display: 'flex', alignItems: 'stretch', gap: 6 }}>
        {stages.map((s, i) => (
          <React.Fragment key={i}>
            {i > 0 && <div style={{ display: 'flex', alignItems: 'center', opacity: sIn(i) }}><Chevron size={40} /></div>}
            <div style={{ flex: 1, ...cardStyle, padding: '30px 24px', minHeight: 600, display: 'flex', flexDirection: 'column', alignItems: 'center',
              textAlign: 'center', gap: 20, ...rise(sIn(i)) }}>
              <Ico n={s.icon} size={92} />
              <div style={{ fontFamily: SERIF, fontSize: 58, color: CLAUDE.INK, lineHeight: 1 }}>{s.title}</div>
              <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, lineHeight: 1.2, flex: 1 }}>{s.sub}</div>
              <div style={{ display: 'flex', gap: 14, justifyContent: 'center', minHeight: 72 }}>{s.logos.map((l) => <Logo key={l} n={l} h={72} />)}</div>
            </div>
          </React.Fragment>
        ))}
      </div>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 5. SageStack — cues: [tile 0..n-1]

export const sageStackSchema = z.object({
  ...base,
  tiles: z.array(z.object({ trend: z.string(), line: z.string(), lineP: z.string().default(''), logos: z.array(z.string()).default([]) })).default([]),
});

const StackInner: React.FC<z.infer<typeof sageStackSchema>> = ({ title, titleP, source, sourceP, tiles, cues }) => {
  const { portrait: pv, reveal } = useClock();
  const tIn = (i: number) => reveal(cues[i]);
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={tIn(0)}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 395, display: 'flex', flexDirection: 'column', gap: 20 }}>
          {tiles.map((t, i) => (
            <div key={i} style={{ ...cardStyle, padding: '12px 26px', display: 'flex', alignItems: 'center', gap: 20, ...rise(tIn(i)) }}>
              <div style={{ flex: 1 }}>
                <div style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK, lineHeight: 1 }}>{t.trend}</div>
                <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, lineHeight: 1.05 }}>{t.lineP || t.line}</div>
              </div>
              <div style={{ display: 'flex', gap: 12 }}>{t.logos.slice(0, 2).map((l) => <Logo key={l} n={l} h={76} />)}</div>
            </div>
          ))}
        </div>
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={tIn(0)}>
      <div style={{ position: 'absolute', left: 96, right: 96, top: 190, display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: 34 }}>
        {tiles.map((t, i) => (
          <div key={i} style={{ ...cardStyle, padding: '26px 30px', height: 340, display: 'flex', flexDirection: 'column', gap: 14, ...rise(tIn(i)) }}>
            <div style={{ display: 'flex', gap: 16, height: 80, alignItems: 'center' }}>{t.logos.map((l) => <Logo key={l} n={l} h={76} />)}</div>
            <div style={{ fontFamily: SERIF, fontSize: 58, color: CLAUDE.INK, lineHeight: 1 }}>{t.trend}</div>
            <div style={{ fontFamily: SANS, fontSize: 42, color: CLAUDE.INK_SOFT, lineHeight: 1.2 }}>{t.line}</div>
          </div>
        ))}
      </div>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 6. SageBench — cues: [corpus, metric 0, metric 1, code, note]

export const sageBenchSchema = z.object({
  ...base,
  corpus: z.string().default(''),
  corpusLines: z.array(z.string()).default([]),
  corpusLinesP: z.array(z.string()).default([]),
  beforeLabel: z.string().default('before'),
  afterLabel: z.string().default('after'),
  metrics: z.array(z.object({ label: z.string(), before: z.number(), after: z.number() })).default([]),
  code: z.array(z.string()).default([]),
  codeP: z.array(z.string()).default([]),
  codeCaption: z.string().default(''),
  note: z.string().default(''),
  noteP: z.string().default(''),
});

const BenchInner: React.FC<z.infer<typeof sageBenchSchema>> = ({ title, titleP, source, sourceP, corpus, corpusLines, corpusLinesP, beforeLabel, afterLabel, metrics, code, codeP, codeCaption, note, noteP, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const cIn = reveal(cues[0]);
  const grow = (i: number) => ramp(cues[1 + i] ?? 0, (cues[1 + i] ?? 0) + 1.1);
  const codeIn = reveal(cues[1 + metrics.length]);
  const nIn = reveal(cues[2 + metrics.length]);
  const Bars: React.FC<{ H: number; W: number; val: number; lab: number }> = ({ H, W, val, lab }) => (
    <div style={{ display: 'flex', gap: pv ? 60 : 70, alignItems: 'flex-end' }}>
      {metrics.map((m, i) => (
        <div key={i} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 12, opacity: Math.min(1, grow(i) * 3) }}>
          <div style={{ display: 'flex', gap: 18, alignItems: 'flex-end', height: H + val * 1.3 }}>
            {[m.before, m.after].map((v, j) => (
              <div key={j} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 8 }}>
                <div style={{ fontFamily: SERIF, fontSize: val, color: CLAUDE.INK, lineHeight: 1 }}>{(v * grow(i)).toFixed(3)}</div>
                <div style={{ width: W, height: H * v * grow(i), background: j === 0 ? BAR_BEFORE : CLAUDE.SPARK, borderRadius: '8px 8px 0 0' }} />
              </div>
            ))}
          </div>
          <div style={{ fontFamily: SANS, fontSize: lab, color: CLAUDE.INK, whiteSpace: 'nowrap' }}>{m.label}</div>
        </div>
      ))}
    </div>
  );
  const Legend: React.FC<{ s: number }> = ({ s }) => (
    <div style={{ display: 'flex', flexWrap: 'wrap', columnGap: 30, rowGap: 10, alignItems: 'center', fontFamily: SANS, fontSize: s, color: CLAUDE.INK_SOFT, whiteSpace: 'nowrap' }}>
      <span style={{ display: 'flex', alignItems: 'center', gap: 12 }}><span style={{ width: s * 0.7, height: s * 0.7, background: BAR_BEFORE, borderRadius: 6 }} />{beforeLabel}</span>
      <span style={{ display: 'flex', alignItems: 'center', gap: 12 }}><span style={{ width: s * 0.7, height: s * 0.7, background: CLAUDE.SPARK, borderRadius: 6 }} />{afterLabel}</span>
    </div>
  );
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={cIn}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 395, textAlign: 'center', ...rise(cIn) }}>
          <div style={{ fontFamily: SERIF, fontSize: 110, color: CLAUDE.INK, lineHeight: 1 }}>{corpus}</div>
          {(corpusLinesP.length ? corpusLinesP : corpusLines).map((l, i) => <div key={i} style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, lineHeight: 1.1 }}>{l}</div>)}
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 660, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 20 }}>
          <Bars H={380} W={150} val={72} lab={72} />
          <Legend s={56} />
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 1395, ...cardStyle, padding: '16px 28px', ...rise(codeIn) }}>
          {(codeP.length ? codeP : code).map((l, i) => <div key={i} style={{ fontFamily: MONO, fontSize: 72, color: CLAUDE.INK, whiteSpace: 'pre', lineHeight: 1.15 }}>{l}</div>)}
        </div>
        {noteP && <div style={{ position: 'absolute', left: 54, right: 54, top: 1600, textAlign: 'center', fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, lineHeight: 1.1, opacity: nIn }}>{noteP}</div>}
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={cIn}>
      <div style={{ position: 'absolute', left: 96, top: 200, width: 520, ...rise(cIn) }}>
        <div style={{ fontFamily: SERIF, fontSize: 96, color: CLAUDE.INK, lineHeight: 1 }}>{corpus}</div>
        {corpusLines.map((l, i) => <div key={i} style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.INK_SOFT, lineHeight: 1.25, marginTop: i ? 0 : 16 }}>{l}</div>)}
        <div style={{ marginTop: 40 }}><Legend s={40} /></div>
      </div>
      <div style={{ position: 'absolute', left: 660, top: 180 }}>
        <Bars H={480} W={110} val={50} lab={44} />
      </div>
      <div style={{ position: 'absolute', left: 96, right: 96, top: 790, ...cardStyle, padding: '22px 34px', display: 'flex', alignItems: 'center', gap: 40, ...rise(codeIn) }}>
        <div>{code.map((l, i) => <div key={i} style={{ fontFamily: MONO, fontSize: 40, color: CLAUDE.INK, whiteSpace: 'pre', lineHeight: 1.25 }}>{l}</div>)}</div>
        {codeCaption && <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, lineHeight: 1.2, flex: 1 }}>{codeCaption}</div>}
      </div>
      {note && <div style={{ position: 'absolute', left: 1320, right: 96, top: 230, fontFamily: SANS, fontSize: 42, color: CLAUDE.INK, lineHeight: 1.25, display: 'flex', gap: 16, ...rise(nIn) }}>
        <Ico n="clock" size={56} />{note}</div>}
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 7. SageVerify — cues: [codes, outcome 0..n-1, result]

export const sageVerifySchema = z.object({
  ...base,
  codeTitle: z.string().default(''),
  outcomes: z.array(z.object({ code: z.string(), meaning: z.string(), meaningP: z.string().default(''), ok: z.boolean().default(false) })).default([]),
  stat: z.string().default(''),
  statSub: z.string().default(''),
  statSubP: z.string().default(''),
  flow: z.array(z.string()).default([]),
});

const VerifyInner: React.FC<z.infer<typeof sageVerifySchema>> = ({ title, titleP, source, sourceP, codeTitle, outcomes, stat, statSub, statSubP, flow, cues }) => {
  const { portrait: pv, reveal } = useClock();
  const hIn = reveal(cues[0]);
  const oIn = (i: number) => reveal(cues[1 + i]);
  const sIn = reveal(cues[1 + outcomes.length]);
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={hIn}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 395, display: 'flex', flexDirection: 'column', gap: 16 }}>
          <Tag text={codeTitle} size={52} style={{ opacity: hIn }} />
          {outcomes.map((o, i) => (
            <div key={i} style={{ display: 'flex', alignItems: 'flex-start', gap: 18, ...rise(oIn(i)) }}>
              <Ico n={o.ok ? 'circle-check' : 'circle-x'} size={76} color={o.ok ? OK : WARN} />
              <div>
                <div style={{ fontFamily: MONO, fontSize: 64, color: CLAUDE.INK, lineHeight: 1.1 }}>{o.code}</div>
                <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, lineHeight: 1.05 }}>{o.meaningP || o.meaning}</div>
              </div>
            </div>
          ))}
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 1420, ...cardStyle, borderLeft: `12px solid ${CLAUDE.SPARK}`, padding: '16px 28px', display: 'flex', alignItems: 'center', gap: 26, ...rise(sIn) }}>
          <div style={{ fontFamily: SERIF, fontSize: 130, color: CLAUDE.INK, lineHeight: 1 }}>{stat}</div>
          <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, lineHeight: 1.05 }}>{statSubP || statSub}</div>
        </div>
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={hIn}>
      <div style={{ position: 'absolute', left: 96, top: 180, width: 1080, ...cardStyle, padding: '28px 36px', ...rise(hIn) }}>
        <Tag text={codeTitle} size={32} style={{ marginBottom: 14 }} />
        <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
          {outcomes.map((o, i) => (
            <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 22, ...rise(oIn(i)) }}>
              <Ico n={o.ok ? 'circle-check' : 'circle-x'} size={56} color={o.ok ? OK : WARN} />
              <div style={{ fontFamily: MONO, fontSize: 40, color: CLAUDE.INK, width: 560, whiteSpace: 'nowrap' }}>{o.code}</div>
              <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, lineHeight: 1.15, flex: 1 }}>{o.meaning}</div>
            </div>
          ))}
        </div>
      </div>
      <div style={{ position: 'absolute', left: 1240, right: 96, top: 180, display: 'flex', flexDirection: 'column', gap: 22, ...rise(sIn) }}>
        <div style={{ ...cardStyle, borderLeft: `12px solid ${CLAUDE.SPARK}`, padding: '26px 30px' }}>
          <div style={{ fontFamily: SERIF, fontSize: 120, color: CLAUDE.INK, lineHeight: 1 }}>{stat}</div>
          <div style={{ fontFamily: SANS, fontSize: 42, color: CLAUDE.INK_SOFT, lineHeight: 1.2, marginTop: 10 }}>{statSub}</div>
        </div>
        {flow.map((f, i) => (
          <div key={i} style={{ display: 'flex', alignItems: 'flex-start', gap: 14, fontFamily: SANS, fontSize: 40, color: CLAUDE.INK, lineHeight: 1.2 }}>
            <Ico n={i === flow.length - 1 ? 'ban' : 'refresh'} size={52} />{f}</div>
        ))}
      </div>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 8. SageGuards — cues: [layers, bar 0..n-1]

export const sageGuardsSchema = z.object({
  ...base,
  layers: z.array(z.object({ icon: z.string(), label: z.string(), labelP: z.string().default(''), logo: z.string().default('') })).default([]),
  bars: z.array(z.object({ label: z.string(), labelP: z.string().default(''), value: z.number(), shown: z.string(), n: z.string(), accent: z.boolean().default(false) })).default([]),
});

const GuardsInner: React.FC<z.infer<typeof sageGuardsSchema>> = ({ title, titleP, source, sourceP, layers, bars, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const lIn = reveal(cues[0]);
  const grow = (i: number) => ramp(cues[1 + i] ?? 0, (cues[1 + i] ?? 0) + 1.0);
  const BarSet: React.FC<{ H: number; W: number; gap: number; val: number; lab: number; sub: number; labW: number }> = ({ H, W, gap, val, lab, sub, labW }) => (
    <div style={{ display: 'flex', gap, alignItems: 'flex-end' }}>
      {bars.map((b, i) => (
        <div key={i} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10, width: labW, opacity: Math.min(1, grow(i) * 3) }}>
          <div style={{ fontFamily: SERIF, fontSize: val, color: CLAUDE.INK, lineHeight: 1 }}>{grow(i) >= 1 ? b.shown : `${(b.value * grow(i)).toFixed(1)}%`}</div>
          <div style={{ width: W, height: Math.max(6, H * b.value / 100 * grow(i)), background: b.accent ? CLAUDE.SPARK : (i === 0 ? BAR_BEFORE : CLAUDE.INK_SOFT), borderRadius: '8px 8px 0 0' }} />
          <div style={{ fontFamily: SANS, fontSize: lab, color: CLAUDE.INK, textAlign: 'center', lineHeight: 1.1 }}>{pv ? (b.labelP || b.label) : b.label}</div>
          <div style={{ fontFamily: SANS, fontSize: sub, color: CLAUDE.INK_SOFT, textAlign: 'center' }}>{b.n}</div>
        </div>
      ))}
    </div>
  );
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={lIn}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 390, display: 'flex', flexDirection: 'column', gap: 10, ...rise(lIn) }}>
          {layers.map((l, i) => (
            <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 20, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.05 }}>
              <Ico n={l.icon} size={76} />{l.labelP || l.label}{l.logo && <Logo n={l.logo} h={64} />}
            </div>
          ))}
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 880, display: 'flex', justifyContent: 'center' }}>
          <BarSet H={380} W={150} gap={30} val={92} lab={72} sub={56} labW={310} />
        </div>
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={lIn}>
      <div style={{ position: 'absolute', left: 96, top: 190, width: 760, ...cardStyle, padding: '28px 34px', display: 'flex', flexDirection: 'column', gap: 20, ...rise(lIn) }}>
        {layers.map((l, i) => (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 20, fontFamily: SANS, fontSize: 42, color: CLAUDE.INK, lineHeight: 1.15 }}>
            <Ico n={l.icon} size={60} /><span style={{ flex: 1 }}>{l.label}</span>{l.logo && <Logo n={l.logo} h={56} />}
          </div>
        ))}
      </div>
      <div style={{ position: 'absolute', left: 940, right: 96, top: 170, display: 'flex', justifyContent: 'center' }}>
        <BarSet H={560} W={150} gap={40} val={60} lab={40} sub={34} labW={250} />
      </div>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 9. SageTerminal — cues: [line 0..n-1]; each line is a command or its output, typed / printed on its cue

export const sageTerminalSchema = z.object({
  ...base,
  windowTitle: z.string().default(''),
  lines: z.array(z.object({ text: z.string(), textP: z.array(z.string()).default([]), kind: z.enum(['cmd', 'out', 'ok']).default('out'), portrait: z.boolean().default(true) })).default([]),
  caption: z.string().default(''),
  captionP: z.string().default(''),
});

const TerminalInner: React.FC<z.infer<typeof sageTerminalSchema>> = ({ title, titleP, source, sourceP, windowTitle, lines, caption, captionP, cues }) => {
  const { portrait: pv, t, reveal } = useClock();
  const fs = pv ? 70 : 44;
  const typed = (s: string, at: number) => s.slice(0, Math.max(0, Math.floor((t - at) * 28)));
  const Body = () => (
    <div style={{ padding: pv ? '24px 28px' : '30px 40px', display: 'flex', flexDirection: 'column', gap: pv ? 0 : 14 }}>
      {lines.map((l, i) => {
        const at = cues[i] ?? 0;
        if (t < at || (pv && l.portrait === false)) return null;
        const parts = pv && l.textP.length ? l.textP : [l.text];
        const color = l.kind === 'ok' ? OK : l.kind === 'cmd' ? CLAUDE.INK : CLAUDE.INK_SOFT;
        return parts.map((p, j) => (
          <div key={`${i}-${j}`} style={{ fontFamily: MONO, fontSize: fs, color, whiteSpace: 'pre', lineHeight: pv ? 1.12 : 1.2, fontWeight: l.kind === 'ok' ? 600 : 400 }}>
            {l.kind === 'cmd' ? typed(p, at + j * (parts[0].length / 28)) : p}
          </div>
        ));
      })}
    </div>
  );
  const Window: React.FC<{ style: React.CSSProperties }> = ({ style }) => (
    <div style={{ position: 'absolute', ...cardStyle, overflow: 'hidden', ...style }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 14, padding: pv ? '18px 26px' : '16px 24px', background: CLAUDE.FOOTER, borderBottom: `2px solid ${CLAUDE.BORDER}` }}>
        {[0, 1, 2].map((k) => <span key={k} style={{ width: pv ? 26 : 20, height: pv ? 26 : 20, borderRadius: 99, background: CLAUDE.GHOST }} />)}
        <span style={{ fontFamily: SANS, fontSize: pv ? 52 : 36, color: CLAUDE.INK_SOFT, marginLeft: 14 }}>{windowTitle}</span>
      </div>
      <Body />
    </div>
  );
  const capIn = reveal(cues[0]);
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={capIn}>
        <Window style={{ left: 54, right: 54, top: 395, height: 1170 }} />
        <div style={{ position: 'absolute', left: 54, right: 54, top: 1590, textAlign: 'center', fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, lineHeight: 1.1, opacity: capIn }}>{captionP || caption}</div>
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={capIn}>
      <Window style={{ left: 96, right: 96, top: 175, height: 620 }} />
      <div style={{ position: 'absolute', left: 96, right: 96, top: 830, fontFamily: SANS, fontSize: 42, color: CLAUDE.INK_SOFT, lineHeight: 1.2, opacity: capIn }}>{caption}</div>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 10. SageLimits — cues: [headline, bars, note 0..n-1]

export const sageLimitsSchema = z.object({
  ...base,
  headline: z.string().default(''),
  headlineSub: z.string().default(''),
  headlineSubP: z.string().default(''),
  cats: z.array(z.object({ label: z.string(), v: z.number(), weak: z.boolean().default(false) })).default([]),
  notes: z.array(z.object({ icon: z.string(), text: z.string(), textP: z.string().default('') })).default([]),
});

const LimitsInner: React.FC<z.infer<typeof sageLimitsSchema>> = ({ title, titleP, source, sourceP, headline, headlineSub, headlineSubP, cats, notes, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const hIn = reveal(cues[0]);
  const g = ramp(cues[1] ?? 0, (cues[1] ?? 0) + 1.4);
  const nIn = (i: number) => reveal(cues[2 + i]);
  const Rows: React.FC<{ lab: number; labW: number; barW: number; barH: number; val: number; gap: number }> = ({ lab, labW, barW, barH, val, gap }) => (
    <div style={{ display: 'flex', flexDirection: 'column', gap, opacity: Math.min(1, g * 3) }}>
      {cats.map((c, i) => (
        <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 20 }}>
          <div style={{ width: labW, fontFamily: SANS, fontSize: lab, color: CLAUDE.INK, whiteSpace: 'nowrap' }}>{c.label}</div>
          <div style={{ width: barW, height: barH, background: CLAUDE.PILL, borderRadius: 8, position: 'relative' }}>
            <div style={{ position: 'absolute', left: 0, top: 0, bottom: 0, width: barW * c.v / 100 * g, background: c.weak ? CLAUDE.INK : CLAUDE.INK_SOFT, borderRadius: 8 }} />
          </div>
          <div style={{ fontFamily: SERIF, fontSize: val, color: CLAUDE.INK, width: val * 2.6, textAlign: 'right' }}>{`${(c.v * g).toFixed(1)}%`}</div>
        </div>
      ))}
    </div>
  );
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={hIn}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 390, display: 'flex', alignItems: 'center', gap: 24, ...rise(hIn) }}>
          <div style={{ fontFamily: SERIF, fontSize: 150, color: CLAUDE.INK, lineHeight: 1 }}>{headline}</div>
          <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, lineHeight: 1.05 }}>{headlineSubP || headlineSub}</div>
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 580 }}>
          <Rows lab={72} labW={380} barW={330} barH={44} val={72} gap={0} />
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 1340, display: 'flex', flexDirection: 'column', gap: 20 }}>
          {notes.map((n, i) => (
            <div key={i} style={{ display: 'flex', alignItems: 'flex-start', gap: 18, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.05, ...rise(nIn(i)) }}>
              <Ico n={n.icon} size={76} color={WARN} />{n.textP || n.text}</div>
          ))}
        </div>
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={hIn}>
      <div style={{ position: 'absolute', left: 96, top: 190, width: 560, ...rise(hIn) }}>
        <div style={{ fontFamily: SERIF, fontSize: 170, color: CLAUDE.INK, lineHeight: 1 }}>{headline}</div>
        <div style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.INK_SOFT, lineHeight: 1.25, marginTop: 14 }}>{headlineSub}</div>
      </div>
      <div style={{ position: 'absolute', left: 760, right: 96, top: 190 }}>
        <Rows lab={42} labW={260} barW={560} barH={32} val={44} gap={8} />
      </div>
      <div style={{ position: 'absolute', left: 96, right: 96, top: 740, display: 'flex', flexDirection: 'column', gap: 16 }}>
        {notes.map((n, i) => (
          <div key={i} style={{ display: 'flex', alignItems: 'flex-start', gap: 16, fontFamily: SANS, fontSize: 42, color: CLAUDE.INK, lineHeight: 1.2, ...rise(nIn(i)) }}>
            <Ico n={n.icon} size={52} color={WARN} />{n.text}</div>
        ))}
      </div>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 11. SageNext — cues: [now, artifact, rule pack, findings, adapters]

export const sageNextSchema = z.object({
  ...base,
  nowTag: z.string().default(''),
  nowTagP: z.string().default(''),
  draftTagP: z.string().default(''),
  now: z.string().default(''),
  nowP: z.string().default(''),
  draftTag: z.string().default(''),
  boxes: z.array(z.object({ icon: z.string(), title: z.string(), items: z.array(z.string()), itemsP: z.array(z.string()).default([]) })).default([]),
  adapters: z.array(z.object({ logos: z.array(z.string()), label: z.string(), labelP: z.string().default('') })).default([]),
});

const NextInner: React.FC<z.infer<typeof sageNextSchema>> = ({ title, titleP, source, sourceP, nowTag, nowTagP, draftTagP, now, nowP, draftTag, boxes, adapters, cues }) => {
  const { portrait: pv, reveal } = useClock();
  const nIn = reveal(cues[0]);
  const bIn = (i: number) => reveal(cues[1 + i]);
  const aIn = reveal(cues[1 + boxes.length]);
  if (pv) {
    return (
      <Stage title={titleP || title} source={source} sourceP={sourceP} srcO={nIn}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 390, ...cardStyle, borderLeft: `12px solid ${CLAUDE.SPARK}`, padding: '14px 26px', ...rise(nIn) }}>
          <Tag text={nowTagP || nowTag} size={52} />
          <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.05 }}>{nowP || now}</div>
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 660, display: 'flex', flexDirection: 'column', gap: 10 }}>
          <Tag text={draftTagP || draftTag} size={52} style={{ opacity: bIn(0) }} />
          {boxes.map((b, i) => (
            <div key={i} style={{ display: 'flex', alignItems: 'flex-start', gap: 18, ...rise(bIn(i)) }}>
              <Ico n={b.icon} size={84} />
              <div>
                <div style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK, lineHeight: 1 }}>{b.title}</div>
                <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, lineHeight: 1.05 }}>{(b.itemsP.length ? b.itemsP : b.items).join(', ')}</div>
              </div>
            </div>
          ))}
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 1430, display: 'flex', flexDirection: 'column', gap: 14, ...rise(aIn) }}>
          {adapters.slice(0, 1).map((a, i) => (
            <React.Fragment key={i}>
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 34 }}>{a.logos.map((l) => <Logo key={l} n={l} h={100} />)}</div>
              <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.05, textAlign: 'center' }}>{a.labelP || a.label}</div>
            </React.Fragment>
          ))}
        </div>
      </Stage>
    );
  }
  return (
    <Stage title={title} source={source} sourceP={sourceP} srcO={nIn}>
      <div style={{ position: 'absolute', left: 96, right: 96, top: 170, ...cardStyle, borderLeft: `12px solid ${CLAUDE.SPARK}`, padding: '18px 30px', display: 'flex', alignItems: 'center', gap: 22, ...rise(nIn) }}>
        <Ico n="user-check" size={64} />
        <div>
          <Tag text={nowTag} size={30} />
          <div style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.INK, lineHeight: 1.15 }}>{now}</div>
        </div>
      </div>
      <Tag text={draftTag} size={32} style={{ position: 'absolute', left: 96, top: 378, opacity: bIn(0) }} />
      <div style={{ position: 'absolute', left: 96, right: 96, top: 426, display: 'flex', alignItems: 'stretch', gap: 8 }}>
        {boxes.map((b, i) => (
          <React.Fragment key={i}>
            {i > 0 && <div style={{ display: 'flex', alignItems: 'center', opacity: bIn(i) }}><Chevron size={44} /></div>}
            <div style={{ flex: 1, ...cardStyle, padding: '24px 28px', display: 'flex', flexDirection: 'column', gap: 10, ...rise(bIn(i)) }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}><Ico n={b.icon} size={60} />
                <div style={{ fontFamily: SERIF, fontSize: 56, color: CLAUDE.INK, lineHeight: 1 }}>{b.title}</div></div>
              {b.items.map((it, j) => <div key={j} style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, lineHeight: 1.2 }}>{it}</div>)}
            </div>
          </React.Fragment>
        ))}
      </div>
      <div style={{ position: 'absolute', left: 96, right: 96, top: 812, display: 'flex', gap: 60, ...rise(aIn) }}>
        {adapters.map((a, i) => (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
            {a.logos.map((l) => <Logo key={l} n={l} h={64} />)}
            <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK, lineHeight: 1.2, maxWidth: 520 }}>{a.label}</div>
          </div>
        ))}
      </div>
    </Stage>
  );
};

export const SageProblem = withCtx(ProblemInner);
export const SageWhyNow = withCtx(WhyNowInner);
export const SageAnswer = withCtx(AnswerInner);
export const SagePipeline = withCtx(PipelineInner);
export const SageStack = withCtx(StackInner);
export const SageBench = withCtx(BenchInner);
export const SageVerify = withCtx(VerifyInner);
export const SageGuards = withCtx(GuardsInner);
export const SageTerminal = withCtx(TerminalInner);
export const SageLimits = withCtx(LimitsInner);
export const SageNext = withCtx(NextInner);
