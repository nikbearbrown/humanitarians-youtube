/**
 * AcScenes.tsx — Remotion components for "How Autocorrect Guesses Your Word"
 * (Humanitarians AI fellow explainer, Tanishaa). Registered in Root.tsx under the folder
 * "HowAutocorrectWorks". Result rows reuse ShzRows (ShzScenes.tsx).
 *
 * Same look as ShzScenes / CmpScenes. 1920x1080 and native 1080x1920 <Name>916.
 * Every on-screen phrase is Bella's own words, on its measured word; frames show faintly
 * from the first word; no self-running text. Words, counts and frequencies are real output
 * of youtube/how-autocorrect-works/demo/autocorrect_demo.py.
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
const TINT = '#F6E3DA';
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
const Foot: React.FC<{ text: string; o: number; portrait: boolean }> = ({ text, o, portrait }) =>
  text ? (
    <div style={{ position: 'absolute', left: portrait ? PX : SX, right: portrait ? PX : SX + 220, bottom: portrait ? PY + 200 : 62,
      fontFamily: SANS, fontSize: portrait ? PSANS : 44, lineHeight: 1.2, color: SOFT, opacity: o }}>{text}</div>
  ) : null;
const pointsSchema = z.array(z.object({ text: z.string(), at: z.number(), accent: z.boolean().default(false) }));

// ===========================================================================
// AcHook — a phone text field: "teh" (wavy underline) becomes "the" on its word.
// ===========================================================================
export const acHookSchema = z.object({ typed: z.string(), fixed: z.string(), typeAt: z.number(), fixAt: z.number(), points: pointsSchema, ...dur });
const HookScene: React.FC<{ p: z.infer<typeof acHookSchema>; portrait: boolean }> = ({ p, portrait }) => {
  const t = useT();
  const to = rise(t, p.typeAt), fo = rise(t, p.fixAt);
  const w = portrait ? 520 : 470;
  const word = fo > 0.5 ? p.fixed : p.typed;
  return (
    <AbsoluteFill style={{ background: BG }}>
      <div style={{ position: 'absolute', left: portrait ? (PW - w) / 2 : SX + 120, top: portrait ? 150 : 120, width: w, height: w * 1.65, borderRadius: w * 0.12,
        border: `8px solid ${INK}`, background: CARD, boxSizing: 'border-box', padding: w * 0.08 }}>
        <div style={{ marginTop: w * 0.12, border: `3px solid ${BORDER}`, borderRadius: 18, padding: '22px 26px', fontFamily: MONO,
          fontSize: portrait ? 104 : 96, color: fo > 0.5 ? OK : INK, opacity: ghost(to) }}>
          <span style={{ textDecoration: fo > 0.5 ? 'none' : `underline wavy ${ACC_TEXT}`, textDecorationThickness: 4 }}>{word}</span>
        </div>
        <div style={{ position: 'absolute', left: w * 0.08, right: w * 0.08, bottom: w * 0.1, display: 'grid', gridTemplateColumns: 'repeat(10, 1fr)', gap: 8 }}>
          {Array.from({ length: 30 }).map((_, i) => (
            <div key={i} style={{ height: w * 0.11, borderRadius: 8, background: BORDER, gridColumn: i >= 20 && i < 22 ? undefined : undefined }} />
          ))}
        </div>
      </div>
      <div style={{ position: 'absolute', left: portrait ? PX : SX + 760, right: portrait ? PX : SX, top: portrait ? 1100 : 340 }}>
        {p.points.map((pt, i) => (
          <Line key={i} text={pt.text} o={rise(t, pt.at)} size={S(portrait, 84, PSERIF + 12)} color={pt.accent ? ACC_TEXT : INK} style={{ marginBottom: portrait ? 56 : 50 }} />
        ))}
      </div>
      <Bug portrait={portrait} />
    </AbsoluteFill>
  );
};
export const AcHook: React.FC<z.infer<typeof acHookSchema>> = (p) => <HookScene p={acHookSchema.parse(p)} portrait={false} />;
export const AcHook916: React.FC<z.infer<typeof acHookSchema>> = (p) => <HookScene p={acHookSchema.parse(p)} portrait />;

// ===========================================================================
// AcCheck — "a list of real words" card; the typed word beside it; "not on the list".
// ===========================================================================
export const acCheckSchema = z.object({
  listAt: z.number(), words: z.array(z.string()), typed: z.string(), typedAt: z.number(),
  verdict: z.string(), verdictAt: z.number(), rule: z.string(), ruleAt: z.number(), ...dur,
});
const CheckScene: React.FC<{ p: z.infer<typeof acCheckSchema>; portrait: boolean }> = ({ p, portrait }) => {
  const t = useT();
  const lo = rise(t, p.listAt), yo = rise(t, p.typedAt), vo = rise(t, p.verdictAt), ro = rise(t, p.ruleAt);
  const list = (
    <div style={{ background: CARD, border: `3px solid ${BORDER}`, borderRadius: 22, padding: portrait ? '26px 36px' : '28px 40px', opacity: ghost(lo) }}>
      <Line text="a list of real words" o={1} size={S(portrait, 54, PSERIF + 4)} style={{ marginBottom: 20, color: SOFT }} />
      <div style={{ display: 'grid', gridTemplateColumns: portrait ? 'repeat(4, 1fr)' : 'repeat(2, 1fr)', columnGap: 40, rowGap: portrait ? 10 : 6 }}>
        {p.words.map((w, i) => <div key={i} style={{ fontFamily: MONO, fontSize: portrait ? PSANS + 10 : 56, color: INK }}>{w}</div>)}
      </div>
    </div>
  );
  const typed = (
    <div>
      <div style={{ fontFamily: MONO, fontSize: portrait ? 150 : 150, color: INK, opacity: ghost(yo) }}>{p.typed}</div>
      <Line text={p.verdict} o={vo} size={S(portrait, 80, PSERIF + 10)} color={ACC_TEXT} style={{ marginTop: 20 }} />
    </div>
  );
  return (
    <AbsoluteFill style={{ background: BG }}>
      {portrait ? (
        <>
          <div style={{ position: 'absolute', left: PX, right: PX, top: PY + 30 }}>{list}</div>
          <div style={{ position: 'absolute', left: PX, right: PX, top: 760 }}>{typed}</div>
          <div style={{ position: 'absolute', left: PX, right: PX, top: 1240 }}>
            <Line text={p.rule} o={ro} size={PSERIF - 6} color={OK} />
          </div>
        </>
      ) : (
        <>
          <div style={{ position: 'absolute', left: SX, width: 700, top: 110 }}>{list}</div>
          <div style={{ position: 'absolute', left: SX + 900, right: SX, top: 200 }}>{typed}</div>
          <div style={{ position: 'absolute', left: SX, right: SX, top: 840 }}>
            <Line text={p.rule} o={ro} size={64} color={OK} />
          </div>
        </>
      )}
      <Bug portrait={portrait} />
    </AbsoluteFill>
  );
};
export const AcCheck: React.FC<z.infer<typeof acCheckSchema>> = (p) => <CheckScene p={acCheckSchema.parse(p)} portrait={false} />;
export const AcCheck916: React.FC<z.infer<typeof acCheckSchema>> = (p) => <CheckScene p={acCheckSchema.parse(p)} portrait />;

// ===========================================================================
// AcEdits — the typed word; four kinds of edit, each with a real example; the count.
// ===========================================================================
export const acEditsSchema = z.object({
  typed: z.string(), headAt: z.number(),
  edits: z.array(z.object({ name: z.string(), example: z.string(), at: z.number() })),
  count: z.string(), countLabel: z.string(), countAt: z.number(), ...dur,
});
const EditsScene: React.FC<{ p: z.infer<typeof acEditsSchema>; portrait: boolean }> = ({ p, portrait }) => {
  const t = useT();
  const ho = rise(t, p.headAt), co = rise(t, p.countAt);
  return (
    <AbsoluteFill style={{ background: BG }}>
      <div style={{ position: 'absolute', left: portrait ? PX : SX, right: portrait ? PX : SX, top: portrait ? PY + 20 : 80 }}>
        <Line text="every small change" o={ghost(ho)} size={S(portrait, 80, PSERIF + 10)} style={{ marginBottom: portrait ? 50 : 50 }} />
        <div style={{ display: 'grid', gridTemplateColumns: portrait ? 'repeat(2, minmax(0, 1fr))' : 'repeat(4, minmax(0, 1fr))', gap: portrait ? 24 : 30 }}>
          {p.edits.map((e, i) => {
            const o = rise(t, e.at);
            const hit = e.example === 'the';
            return (
              <div key={i} style={{ background: CARD, border: `4px solid ${o > 0.5 && hit ? ACC_TEXT : BORDER}`, borderRadius: 20, padding: portrait ? '24px 18px' : '28px 28px',
                opacity: ghost(o), height: portrait ? 400 : 330, boxSizing: 'border-box' }}>
                <Line text={e.name} o={o} size={S(portrait, 50, PSERIF)} style={{ minHeight: portrait ? 200 : 130 }} />
                <div style={{ fontFamily: MONO, fontSize: portrait ? 70 : 52, color: hit ? ACC_TEXT : INK, opacity: o, marginTop: 16, whiteSpace: 'nowrap' }}>
                  <span style={{ color: SOFT }}>{p.typed} {portrait ? (
                    <svg width={56} height={44} style={{ verticalAlign: 'middle', margin: '0 4px' }}><path d="M4 22 H44 M30 6 L48 22 L30 38" stroke={SOFT} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
                  ) : '→'} </span>{e.example}
                </div>
              </div>
            );
          })}
        </div>
      </div>
      <div style={{ position: 'absolute', left: portrait ? PX : SX, right: portrait ? PX : SX, top: portrait ? 1270 : 720, display: 'flex', alignItems: 'baseline', gap: 30,
        flexWrap: 'wrap', opacity: co }}>
        <span style={{ fontFamily: SERIF, fontSize: portrait ? 220 : 180, color: ACC_TEXT }}>{p.count}</span>
        <span style={{ fontFamily: SERIF, fontSize: S(portrait, 72, PSERIF + 6), color: INK }}>{p.countLabel}</span>
      </div>
      <Bug portrait={portrait} />
    </AbsoluteFill>
  );
};
export const AcEdits: React.FC<z.infer<typeof acEditsSchema>> = (p) => <EditsScene p={acEditsSchema.parse(p)} portrait={false} />;
export const AcEdits916: React.FC<z.infer<typeof acEditsSchema>> = (p) => <EditsScene p={acEditsSchema.parse(p)} portrait />;

// ===========================================================================
// AcCloud — a grid of the one-edit strings (a sample, real); on "nonsense" the non-words are
// struck through; the real words get a box, and the named ones turn terracotta on their word.
// ===========================================================================
export const acCloudSchema = z.object({
  strings: z.array(z.string()), real: z.array(z.string()), fadeAt: z.number(), countText: z.string(), countAt: z.number(),
  named: z.array(z.object({ w: z.string(), at: z.number() })), ...dur,
});
const CloudScene: React.FC<{ p: z.infer<typeof acCloudSchema>; portrait: boolean }> = ({ p, portrait }) => {
  const t = useT();
  const fo = rise(t, p.fadeAt), co = rise(t, p.countAt);
  const cols = portrait ? 4 : 8, rows = portrait ? 10 : 6;
  const n = cols * rows;
  const real = p.real.filter((w) => p.strings.includes(w));
  const fake = p.strings.filter((w) => !p.real.includes(w));
  // deterministic sample: all real words + evenly spaced non-words, shuffled by a fixed rule
  const step = fake.length / (n - real.length);
  const pick = [...real, ...Array.from({ length: n - real.length }, (_, i) => fake[Math.floor(i * step)])];
  const order = pick.map((w, i) => ({ w, k: (i * 37 + 11) % pick.length })).sort((a, b) => a.k - b.k).map((x) => x.w);
  return (
    <AbsoluteFill style={{ background: BG }}>
      <div style={{ position: 'absolute', left: portrait ? PX : SX, right: portrait ? PX : SX, top: portrait ? PY + 20 : 70 }}>
        <Line text={p.countText} o={ghost(co)} size={S(portrait, 72, PSERIF + 6)} color={co > 0.5 ? ACC_TEXT : INK} style={{ marginBottom: portrait ? 40 : 40 }} />
        <div style={{ display: 'grid', gridTemplateColumns: `repeat(${cols}, 1fr)`, rowGap: portrait ? 18 : 16, columnGap: 16 }}>
          {order.map((w, i) => {
            const isReal = p.real.includes(w);
            const nm = p.named.find((x) => x.w === w);
            const no = nm ? rise(t, nm.at) : 0;
            return (
              <div key={i} style={{ fontFamily: MONO, fontSize: portrait ? PSANS + 4 : 56, textAlign: 'center', padding: '6px 0', borderRadius: 12,
                color: no > 0.5 ? ACC_TEXT : INK, background: isReal && co > 0.5 ? (no > 0.5 ? TINT : CARD) : 'transparent',
                border: `3px solid ${isReal && co > 0.5 ? (no > 0.5 ? ACC_TEXT : INK) : 'transparent'}`,
                textDecoration: !isReal && fo > 0.5 ? `line-through ${SOFT}` : 'none', textDecorationThickness: 4 }}>{w}</div>
            );
          })}
        </div>
      </div>
      <Foot text={`${n} of the ${p.strings.length} strings shown`} o={ghost(fo)} portrait={portrait} />
      <Bug portrait={portrait} />
    </AbsoluteFill>
  );
};
export const AcCloud: React.FC<z.infer<typeof acCloudSchema>> = (p) => <CloudScene p={acCloudSchema.parse(p)} portrait={false} />;
export const AcCloud916: React.FC<z.infer<typeof acCloudSchema>> = (p) => <CloudScene p={acCloudSchema.parse(p)} portrait />;

// ===========================================================================
// AcBars — how often each candidate appears per million words (real), linear bars.
// ===========================================================================
export const acBarsSchema = z.object({
  head: z.string(), headAt: z.number(),
  bars: z.array(z.object({ word: z.string(), value: z.number(), label: z.string(), at: z.number() })),
  unit: z.string(), unitAt: z.number(), winnerAt: z.number(), ...dur,
});
const BarsScene: React.FC<{ p: z.infer<typeof acBarsSchema>; portrait: boolean }> = ({ p, portrait }) => {
  const t = useT();
  const ho = rise(t, p.headAt), uo = rise(t, p.unitAt), wo = rise(t, p.winnerAt);
  const max = Math.max(...p.bars.map((b) => b.value));
  const W = portrait ? 972 : 1300;
  return (
    <AbsoluteFill style={{ background: BG }}>
      <div style={{ position: 'absolute', left: portrait ? PX : SX, right: portrait ? PX : SX, top: portrait ? PY + 30 : 80 }}>
        <Line text={p.head} o={ghost(ho)} size={S(portrait, 80, PSERIF + 10)} style={{ marginBottom: 20 }} />
        <Line text={p.unit} o={ghost(uo)} size={S(portrait, 54, PSANS)} font={SANS} color={SOFT} style={{ marginBottom: portrait ? 70 : 60 }} />
        {p.bars.map((b, i) => {
          const o = rise(t, b.at, FADE * 2);
          const win = i === 0 && wo > 0.5;
          return (
            <div key={i} style={{ display: 'flex', flexDirection: portrait ? 'column' : 'row', alignItems: portrait ? 'flex-start' : 'center', gap: portrait ? 14 : 30,
              marginBottom: portrait ? 50 : 44 }}>
              <div style={{ width: portrait ? undefined : 150, fontFamily: MONO, fontSize: portrait ? 88 : 72, color: win ? ACC_TEXT : INK, opacity: ghost(o) }}>{b.word}</div>
              <div style={{ display: 'flex', flexDirection: portrait ? 'column' : 'row', alignItems: portrait ? 'flex-start' : 'center', gap: portrait ? 10 : 24 }}>
                <div style={{ width: Math.max(10, (b.value / max) * (portrait ? W - 20 : W - 380)) * o, height: portrait ? 70 : 76, borderRadius: 12,
                  background: win ? ACC : INK }} />
                <span style={{ fontFamily: SERIF, fontSize: S(portrait, 64, PSERIF - 6), color: INK, opacity: o, whiteSpace: 'nowrap' }}>{b.label}</span>
              </div>
            </div>
          );
        })}
        <Line text={`so ${p.bars[0].word} wins`} o={wo} size={S(portrait, 80, PSERIF + 10)} color={ACC_TEXT} style={{ marginTop: portrait ? 30 : 10 }} />
      </div>
      <Bug portrait={portrait} />
    </AbsoluteFill>
  );
};
export const AcBars: React.FC<z.infer<typeof acBarsSchema>> = (p) => <BarsScene p={acBarsSchema.parse(p)} portrait={false} />;
export const AcBars916: React.FC<z.infer<typeof acBarsSchema>> = (p) => <BarsScene p={acBarsSchema.parse(p)} portrait />;

// ===========================================================================
// AcWebList — the web word list, ranked; real typos found inside it (with their rank) light
// up on their words; then "checked it against a dictionary" and the typos are struck out.
// ===========================================================================
export const acWebListSchema = z.object({
  head: z.string(), headAt: z.number(), items: z.array(z.object({ w: z.string(), rank: z.number() })), itemAt: z.array(z.number()),
  fill: z.array(z.string()), check: z.string(), checkAt: z.number(), footnote: z.string().default(''), ...dur,
});
const WebListScene: React.FC<{ p: z.infer<typeof acWebListSchema>; portrait: boolean }> = ({ p, portrait }) => {
  const t = useT();
  const ho = rise(t, p.headAt), co = rise(t, p.checkAt);
  const top = p.fill.slice(0, portrait ? 4 : 5);
  const fs = portrait ? PSANS + 6 : 52;
  const row = (rank: string, w: string, key: string, style: React.CSSProperties = {}) => (
    <div key={key} style={{ display: 'flex', gap: 30, fontFamily: MONO, fontSize: fs, lineHeight: 1.35, ...style }}>
      <span style={{ width: portrait ? 380 : 260, flex: 'none', textAlign: 'right', color: SOFT }}>{rank}</span><span>{w}</span>
    </div>
  );
  const list = (
    <div style={{ background: CARD, border: `3px solid ${BORDER}`, borderRadius: 22, padding: portrait ? '24px 30px' : '26px 34px', opacity: ghost(ho) }}>
      {top.map((w, i) => row(`#${i + 1}`, w, `f${i}`, { color: INK }))}
      {row('⋮', '', 'dots', { color: SOFT })}
      {p.items.map((it, i) => {
        const o = rise(t, p.itemAt[i] ?? 0.5);
        return (
          <React.Fragment key={i}>
            {row(`#${it.rank.toLocaleString('en-US')}`, it.w, `i${i}`, {
              color: o > 0.5 ? ACC_TEXT : INK, borderLeft: `8px solid ${o > 0.5 ? ACC_TEXT : 'transparent'}`,
              textDecoration: co > 0.5 ? `underline wavy ${ACC_TEXT}` : 'none', textDecorationThickness: 4, textUnderlineOffset: 12,
            })}
            {i < p.items.length - 1 ? row('⋮', '', `d${i}`, { color: SOFT }) : null}
          </React.Fragment>
        );
      })}
    </div>
  );
  return (
    <AbsoluteFill style={{ background: BG }}>
      <div style={{ position: 'absolute', left: portrait ? PX : SX, right: portrait ? PX : SX, top: portrait ? PY + 20 : 70 }}>
        <Line text={p.head} o={ghost(ho)} size={S(portrait, 80, PSERIF + 10)} style={{ marginBottom: portrait ? 40 : 34 }} />
        <div style={{ width: portrait ? undefined : 900 }}>{list}</div>
      </div>
      <div style={{ position: 'absolute', left: portrait ? PX : SX + 1000, right: portrait ? PX : SX, top: portrait ? 1200 : 380 }}>
        <Line text={p.check} o={co} size={S(portrait, 72, PSERIF + 6)} color={OK} />
      </div>
      <Foot text={p.footnote} o={ghost(ho)} portrait={portrait} />
      <Bug portrait={portrait} />
    </AbsoluteFill>
  );
};
export const AcWebList: React.FC<z.infer<typeof acWebListSchema>> = (p) => <WebListScene p={acWebListSchema.parse(p)} portrait={false} />;
export const AcWebList916: React.FC<z.infer<typeof acWebListSchema>> = (p) => <WebListScene p={acWebListSchema.parse(p)} portrait />;

// ===========================================================================
// AcSentence — "I want to by a book." The typo is a real word, so it gets a check, not a fix.
// ===========================================================================
export const acSentenceSchema = z.object({
  words: z.array(z.string()), flag: z.number(), sentenceAt: z.number(), checkAt: z.number(),
  point: z.string(), pointAt: z.number(), pointFirst: z.boolean().default(true), ...dur,
});
const SentenceScene: React.FC<{ p: z.infer<typeof acSentenceSchema>; portrait: boolean }> = ({ p, portrait }) => {
  const t = useT();
  const so = rise(t, p.sentenceAt), ko = rise(t, p.checkAt), po = rise(t, p.pointAt);
  return (
    <AbsoluteFill style={{ background: BG }}>
      <div style={{ position: 'absolute', left: portrait ? PX : SX, right: portrait ? PX : SX, top: portrait ? PY + 60 : 120 }}>
        <Line text={p.point} o={ghost(po)} size={S(portrait, 84, PSERIF + 14)} color={INK} />
      </div>
      <div style={{ position: 'absolute', left: portrait ? PX : SX, right: portrait ? PX : SX, top: portrait ? 620 : 420, display: 'flex', flexWrap: 'wrap',
        columnGap: portrait ? 34 : 40, rowGap: portrait ? 90 : 40, opacity: ghost(so) }}>
        {p.words.map((w, i) => (
          <div key={i} style={{ position: 'relative', fontFamily: SERIF, fontSize: portrait ? 150 : 140, color: INK }}>
            <span style={{ borderBottom: i === p.flag ? `8px solid ${ko > 0.5 ? OK : BORDER}` : 'none' }}>{w}</span>
            {i === p.flag ? (
              <div style={{ position: 'absolute', left: '50%', top: portrait ? -70 : -64, transform: 'translateX(-50%)', width: 64, height: 64, borderRadius: 32,
                background: OK, opacity: ko }}>
                <svg width={64} height={64}><path d="M17 33 L28 44 L48 21" stroke={CARD} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" /></svg>
              </div>
            ) : null}
          </div>
        ))}
      </div>
      <div style={{ position: 'absolute', left: portrait ? PX : SX, right: portrait ? PX : SX, top: portrait ? 1260 : 760 }}>
        <Line text={`${p.words[p.flag]} is a word`} o={ko} size={S(portrait, 72, PSERIF + 6)} color={OK} />
      </div>
      <Bug portrait={portrait} />
    </AbsoluteFill>
  );
};
export const AcSentence: React.FC<z.infer<typeof acSentenceSchema>> = (p) => <SentenceScene p={acSentenceSchema.parse(p)} portrait={false} />;
export const AcSentence916: React.FC<z.infer<typeof acSentenceSchema>> = (p) => <SentenceScene p={acSentenceSchema.parse(p)} portrait />;

// ===========================================================================
// AcKeys — a QWERTY keyboard: the typed key and its neighbours light up ("which keys sit next
// to each other"); then the words around the typo light up ("the words around it").
// ===========================================================================
export const acKeysSchema = z.object({
  typedKey: z.string(), keysAt: z.number(), keysLabel: z.string(), contextAt: z.number(), contextLabel: z.string(),
  sentence: z.array(z.string()), focus: z.number(), source: z.string().default(''), ...dur,
});
const ROWS = ['qwertyuiop', 'asdfghjkl', 'zxcvbnm'];
const NEAR: Record<string, string> = { e: 'wrsd', b: 'vghn', r: 'etdf' };
const KeysScene: React.FC<{ p: z.infer<typeof acKeysSchema>; portrait: boolean }> = ({ p, portrait }) => {
  const t = useT();
  const ko = rise(t, p.keysAt), co = rise(t, p.contextAt);
  const kw = portrait ? 86 : 118, gap = portrait ? 6 : 12;
  const near = NEAR[p.typedKey] ?? '';
  const keyboard = (
    <div style={{ background: '#EFECE4', borderRadius: 24, padding: portrait ? 14 : 22, display: 'inline-block' }}>
      {ROWS.map((r, ri) => (
        <div key={ri} style={{ display: 'flex', gap, marginBottom: ri < 2 ? gap : 0, marginLeft: ri * kw * 0.5 }}>
          {r.split('').map((c) => {
            const isKey = c === p.typedKey, isNear = near.includes(c);
            return (
              <div key={c} style={{ width: kw, height: kw * 1.05, borderRadius: 12, display: 'flex', alignItems: 'center', justifyContent: 'center',
                fontFamily: SANS, fontSize: portrait ? PSANS : 56, background: isKey && ko > 0.5 ? ACC_TEXT : CARD,
                color: isKey && ko > 0.5 ? CARD : INK, border: `${isNear && ko > 0.5 ? 5 : 3}px solid ${isNear && ko > 0.5 ? ACC_TEXT : BORDER}` }}>{c}</div>
            );
          })}
        </div>
      ))}
    </div>
  );
  const sentence = (
    <div style={{ display: 'flex', flexWrap: 'wrap', gap: portrait ? 26 : 30, fontFamily: SERIF, fontSize: portrait ? 110 : 96 }}>
      {p.sentence.map((w, i) => {
        const ctx = i !== p.focus && Math.abs(i - p.focus) <= 2;
        return (
          <span key={i} style={{ color: i === p.focus ? ACC_TEXT : INK, borderRadius: 12, padding: '0 10px',
            border: `3px solid ${ctx && co > 0.5 ? ACC_TEXT : 'transparent'}` }}>{w}</span>
        );
      })}
    </div>
  );
  return (
    <AbsoluteFill style={{ background: BG }}>
      {portrait ? (
        <>
          <div style={{ position: 'absolute', left: PX, right: PX, top: PY + 10 }}><Line text={p.keysLabel} o={ghost(ko)} size={PSERIF} /></div>
          <div style={{ position: 'absolute', left: PX + 6, top: 360 }}>{keyboard}</div>
          <div style={{ position: 'absolute', left: PX, right: PX, top: 790 }}><Line text={p.contextLabel} o={ghost(co)} size={PSERIF} /></div>
          <div style={{ position: 'absolute', left: PX, right: PX, top: 940, opacity: ghost(co) }}>{sentence}</div>
        </>
      ) : (
        <>
          <div style={{ position: 'absolute', left: SX, right: SX, top: 70, display: 'flex', alignItems: 'center', gap: 60 }}>
            <div style={{ opacity: ghost(co) }}>{sentence}</div>
          </div>
          <div style={{ position: 'absolute', left: SX, top: 260 }}><Line text={p.contextLabel} o={ghost(co)} size={60} color={co > 0.5 ? ACC_TEXT : INK} /></div>
          <div style={{ position: 'absolute', left: SX, top: 380 }}>{keyboard}</div>
          <div style={{ position: 'absolute', left: SX + 1460, right: SX, top: 440 }}><Line text={p.keysLabel} o={ghost(ko)} size={60} color={ko > 0.5 ? ACC_TEXT : INK} /></div>
        </>
      )}
      <Foot text={portrait ? 'Source: Google’s Gboard paper (2017)' : p.source} o={ghost(ko)} portrait={portrait} />
      <Bug portrait={portrait} />
    </AbsoluteFill>
  );
};
export const AcKeys: React.FC<z.infer<typeof acKeysSchema>> = (p) => <KeysScene p={acKeysSchema.parse(p)} portrait={false} />;
export const AcKeys916: React.FC<z.infer<typeof acKeysSchema>> = (p) => <KeysScene p={acKeysSchema.parse(p)} portrait />;
