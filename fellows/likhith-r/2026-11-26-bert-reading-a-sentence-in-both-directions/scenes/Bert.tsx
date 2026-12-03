/**
 * Bert.tsx — reel-local, DUAL-ASPECT Remotion components for
 * claude-hai-bert ("BERT: Reading a Sentence in Both Directions", @HumanitariansAI).
 *
 * Same contract as Gans.tsx (stage helpers from JevExplainer.tsx): each component lays out natively
 * for 16:9 (<Name>) and 9:16 (<Name>916) — never a crop — and every motion is a pure function of
 * progress, conformed via `durationSeconds`. Our-run numbers come ONLY from ./bertData.ts, which is
 * GENERATED from the reel's evidence/mlm_toy.json (seeded numpy masked-word guesser). Every other
 * number is a citation (FACTCHECK.md).
 *
 *   BtSearch   — the visa query; Google skips "to"; the wrong-direction result
 *   BtOneWay   — a left-to-right reader: at "to", only the words before it are seen
 *   BtBoth     — Devlin et al. 2018; the acronym; arrows from both sides into "to"
 *   BtMask     — hide 15 %, guess from both sides; next-sentence task; RoBERTa (2019) dropped it
 *   BtToy      — our run: left only vs both sides on held-out blanks
 *   BtScale    — 3.3 B words, 340 M parameters, one small layer → records on 11 tasks
 *   BtFixed    — Oct 2019: 1 in 10 U.S. English searches; the visa query fixed
 *   BtBranches — the two branches: BERT reads (search, classification) · GPT writes (chatbots)
 */
import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { z } from 'zod';
import { CLAUDE } from './tokens/claude';
import { SERIF, SANS, MONO, ACC_TEXT, ramp, ease, useStage, durMeta, Bug, Title, Spark, Card } from './JevExplainer';
import { BT } from './bertData';

const W = (P: boolean) => (P ? 1080 : 1920);
const H = (P: boolean) => (P ? 1920 : 1080);
const pct = (v: number, dp = 0) => `${(v * 100).toFixed(dp)}%`;
const QUERY = ['2019', 'brazil', 'traveler', 'to', 'usa', 'need', 'a', 'visa'];
const TO = 3;

const Pill: React.FC<{ text: string; size: number; a?: number; accent?: boolean; fill?: string; style?: React.CSSProperties }> = ({ text, size, a = 1, accent, fill, style }) => (
  <span style={{
    display: 'inline-block', padding: `${size * 0.16}px ${size * 0.42}px`, borderRadius: size, boxSizing: 'border-box',
    background: fill ?? (accent ? ACC_TEXT : CLAUDE.INK),
    fontFamily: SANS, fontSize: size, lineHeight: 1.1, color: CLAUDE.CARD, opacity: a, whiteSpace: 'nowrap', ...style,
  }}>{text}</span>
);

const Label: React.FC<{ text: string; size: number; style?: React.CSSProperties; color?: string; serif?: boolean }> = ({ text, size, style, color, serif }) => (
  <div style={{ position: 'absolute', fontFamily: serif ? SERIF : SANS, fontSize: size, lineHeight: 1.15, color: color ?? CLAUDE.INK, ...style }}>{text}</div>
);

// word tile: 'plain' (ink on card), 'seen' (filled ink), 'hidden' (not yet read), 'focus' (accent), 'mask', 'skip' (ignored)
type TileState = 'plain' | 'seen' | 'hidden' | 'focus' | 'mask' | 'skip';
const Tile: React.FC<{ w: string; s: TileState; size: number; a?: number }> = ({ w, s, size, a = 1 }) => {
  const bg = { plain: CLAUDE.CARD, seen: CLAUDE.INK, hidden: CLAUDE.FOOTER, focus: ACC_TEXT, mask: CLAUDE.INK_SOFT, skip: CLAUDE.CARD }[s];
  const fg = { plain: CLAUDE.INK, seen: CLAUDE.CARD, hidden: CLAUDE.INK_SOFT, focus: CLAUDE.CARD, mask: CLAUDE.CARD, skip: CLAUDE.GHOST }[s];
  const txt = s === 'hidden' ? '?' : s === 'mask' ? '[MASK]' : w;
  return (
    <span style={{
      display: 'inline-flex', alignItems: 'center', justifyContent: 'center', minWidth: size * 1.6, boxSizing: 'border-box',
      padding: `${size * 0.2}px ${size * 0.4}px`, borderRadius: size * 0.28, background: bg,
      border: `3px solid ${s === 'plain' || s === 'skip' || s === 'hidden' ? CLAUDE.BORDER : bg}`,
      fontFamily: s === 'mask' ? MONO : SANS, fontSize: s === 'mask' ? size * 0.8 : size, lineHeight: 1.1, color: fg, opacity: a, whiteSpace: 'nowrap',
    }}>{txt}</span>
  );
};
const Row: React.FC<{ children: React.ReactNode; left: number; top: number; width: number; gap: number; center?: boolean; a?: number }> = ({ children, left, top, width, gap, center, a = 1 }) => (
  <div style={{ position: 'absolute', left, top, width, display: 'flex', flexWrap: 'wrap', gap, rowGap: gap * 1.2, justifyContent: center ? 'center' : 'flex-start', alignItems: 'center', opacity: a }}>{children}</div>
);

const Arrow: React.FC<{ size?: number; color?: string; flip?: boolean }> = ({ size = 1, color, flip }) => (
  <svg viewBox="0 0 20 16" style={{ width: `${size}em`, height: `${size * 0.8}em`, verticalAlign: '-0.05em', overflow: 'visible', color: color ?? CLAUDE.INK, transform: flip ? 'scaleX(-1)' : undefined }}>
    <path d="M1 8H18M11 1.5L18 8L11 14.5" fill="none" stroke="currentColor" strokeWidth={2} strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

const Check: React.FC<{ ok: boolean; size: number }> = ({ ok, size }) => (
  <svg viewBox="0 0 20 20" width={size} height={size} style={{ flex: 'none' }}>
    <circle cx={10} cy={10} r={10} fill={ok ? CLAUDE.INK : ACC_TEXT} />
    {ok
      ? <path d="M5.5 10.5L8.6 13.4L14.5 7" fill="none" stroke={CLAUDE.CARD} strokeWidth={2.2} strokeLinecap="round" strokeLinejoin="round" />
      : <path d="M6.5 6.5L13.5 13.5M13.5 6.5L6.5 13.5" fill="none" stroke={CLAUDE.CARD} strokeWidth={2.2} strokeLinecap="round" />}
  </svg>
);

// search bar with typed query (tiles optional)
const SearchBar: React.FC<{ x: number; y: number; w: number; P: boolean; typed: number; toState: TileState; a: number }> = ({ x, y, w, P, typed, toState, a }) => {
  const fs = P ? 46 : 52;
  const n = Math.floor(typed * QUERY.length + 0.0001);
  return (
    <Card style={{ left: x, top: y, width: w, opacity: a, padding: P ? '26px 30px' : '26px 40px', display: 'flex', alignItems: 'center', gap: 26 }}>
      <svg viewBox="0 0 24 24" width={fs} height={fs} style={{ flex: 'none' }}>
        <circle cx={10} cy={10} r={7} fill="none" stroke={CLAUDE.INK} strokeWidth={2.6} />
        <path d="M15.5 15.5L21 21" stroke={CLAUDE.INK} strokeWidth={2.6} strokeLinecap="round" />
      </svg>
      <div style={{ display: 'flex', flexWrap: 'wrap', gap: 14, rowGap: 14 }}>
        {QUERY.slice(0, Math.max(0, n)).map((q, i) => <Tile key={i} w={q} s={i === TO ? toState : 'plain'} size={fs} />)}
      </div>
    </Card>
  );
};

// ===========================================================================
// BtSearch — B02 hook
// ===========================================================================
export const btSearchSchema = z.object({
  title: z.string().default('One small word'),
  ignored: z.string().default('"to" was ignored'),
  resultHead: z.string().default('Results for U.S. citizens'),
  resultBody: z.string().default('traveling to Brazil'),
  wrong: z.string().default('wrong direction'),
  source: z.string().default("Google's example, Search blog, Oct 2019"),
  sparkLine: z.string().default('One small word.'),
  durationSeconds: z.number().optional(),
});
export const btSearchMeta = durMeta(4.95);
export const BtSearch: React.FC<z.infer<typeof btSearchSchema>> = ({ title, ignored, resultHead, resultBody, wrong, source, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const bar = ease(ramp(t, 0.02, 0.08));
  const typed = ramp(t, 0.04, 0.26);
  const hl = ramp(t, 0.28, 0.33), skip = ramp(t, 0.4, 0.44);
  const toState: TileState = skip > 0.5 ? 'skip' : hl > 0.5 ? 'focus' : 'plain';
  const igIn = ease(ramp(t, 0.4, 0.46));
  const rIn = ease(ramp(t, 0.5, 0.58));
  const xIn = ease(ramp(t, 0.6, 0.66));
  const by = P ? 330 : 230;
  const ry = P ? 760 : 520;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Img src={staticFile('logos/google/google-01.svg')} style={{ position: 'absolute', right: W(P) - S.r, top: S.y + (P ? 60 : 30), height: P ? 90 : 84, opacity: bar }} />
      <SearchBar x={S.x} y={by} w={S.w} P={P} typed={typed} toState={toState} a={bar} />
      <div style={{ position: 'absolute', left: S.x, top: P ? by + 290 : by + 170, width: S.w, textAlign: P ? 'center' : 'left', opacity: igIn }}>
        <Pill text={ignored} size={P ? 46 : 46} accent />
      </div>
      <Card style={{ left: S.x, top: ry, width: P ? S.w : 1400, opacity: rIn, padding: P ? '40px 40px' : '40px 50px', display: 'flex', alignItems: 'center', gap: 40 }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 10, flex: 1 }}>
          <span style={{ fontFamily: SERIF, fontSize: P ? 64 : 76, lineHeight: 1.05, color: CLAUDE.INK }}>{resultHead}</span>
          <span style={{ fontFamily: SERIF, fontSize: P ? 64 : 76, lineHeight: 1.05, color: CLAUDE.INK }}>{resultBody}</span>
        </div>
        <div style={{ opacity: xIn, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14 }}>
          <Check ok={false} size={P ? 110 : 120} />
          <Pill text={wrong} size={P ? 34 : 36} accent />
        </div>
      </Card>
      <Label text={source} size={P ? 34 : 32} color={CLAUDE.INK_SOFT} style={{ left: S.x, top: P ? ry + 400 : ry + 320, width: S.w, textAlign: P ? 'center' : 'left', opacity: rIn }} />
      <Spark st={st} text={sparkLine} at={0.8} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// BtOneWay — B03: a left-to-right reader at the word "to"
// ===========================================================================
export const btOneWaySchema = z.object({
  title: z.string().default('Reading left to right'),
  seen: z.string().default('already read'),
  unseen: z.string().default('not read yet'),
  note: z.string().default('at "to", it knows only the words before'),
  sparkLine: z.string().default('Half the sentence.'),
  durationSeconds: z.number().optional(),
});
export const btOneWayMeta = durMeta(3.66);
export const BtOneWay: React.FC<z.infer<typeof btOneWaySchema>> = ({ title, seen, unseen, note, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const rowIn = ease(ramp(t, 0.02, 0.1));
  const cur = Math.min(TO, Math.floor(ramp(t, 0.08, 0.42) * (TO + 1)));
  const lab = ease(ramp(t, 0.45, 0.55));
  const fs = P ? 58 : 66;
  const ry = P ? 420 : 380;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: ry - (P ? 110 : 110), width: S.w, opacity: rowIn, fontSize: P ? 90 : 96, color: ACC_TEXT, textAlign: P ? 'center' : 'left' }}>
        <span style={{ fontFamily: SANS, fontSize: P ? 44 : 44, color: CLAUDE.INK_SOFT, marginRight: 20, verticalAlign: 'middle' }}>reading</span><Arrow size={1.1} color={ACC_TEXT} />
      </div>
      <Row left={S.x} top={ry} width={S.w} gap={P ? 16 : 20} center={P} a={rowIn}>
        {QUERY.map((q, i) => <Tile key={i} w={q} s={i < cur ? 'seen' : i === cur ? 'focus' : 'hidden'} size={fs} />)}
      </Row>
      <div style={{ position: 'absolute', left: S.x, top: P ? ry + 380 : ry + 220, width: S.w, display: 'flex', gap: P ? 30 : 50, opacity: lab, justifyContent: P ? 'center' : 'flex-start', alignItems: 'center', flexWrap: 'wrap' }}>
        <Pill text={`■ ${seen}`} size={P ? 44 : 46} />
        <Pill text={`? ${unseen}`} size={P ? 44 : 46} fill={CLAUDE.INK_SOFT} />
      </div>
      <Label text={note} size={P ? 96 : 84} serif style={{ left: S.x, top: P ? ry + 520 : ry + 370, width: S.w, textAlign: P ? 'center' : 'left', opacity: lab }} />
      <Spark st={st} text={sparkLine} at={0.75} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// BtBoth — B04: the paper, the acronym, both sides at once
// ===========================================================================
export const btBothSchema = z.object({
  title: z.string().default('BERT, 2018'),
  paper: z.string().default('BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding'),
  authors: z.string().default('Devlin, Chang, Lee, Toutanova'),
  org: z.string().default('Google AI Language · 2018'),
  acro: z.array(z.tuple([z.string(), z.string()])).default([['B', 'idirectional'], ['E', 'ncoder'], ['R', 'epresentations from'], ['T', 'ransformers']]),
  sparkLine: z.string().default('Both sides at once.'),
  durationSeconds: z.number().optional(),
});
export const btBothMeta = durMeta(5.16);
export const BtBoth: React.FC<z.infer<typeof btBothSchema>> = ({ title, paper, authors, org, acro, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const pIn = ease(ramp(t, 0.03, 0.12));
  const aIn = (i: number) => ease(ramp(t, 0.4 + i * 0.05, 0.46 + i * 0.05));
  const rIn = ease(ramp(t, 0.66, 0.74));
  const fs = P ? 50 : 50;
  const pw = P ? S.w : 760, ph = P ? 320 : 470;
  const py = P ? 270 : 200;
  const ax = P ? S.x : S.x + pw + 70, ay = P ? py + ph + 40 : py;
  const ty = P ? ay + 390 : py + ph + 70;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: py, width: pw, height: ph, borderRadius: 14, background: CLAUDE.INK, opacity: pIn, boxSizing: 'border-box',
        padding: P ? '34px 40px' : '44px 46px', display: 'flex', flexDirection: 'column', justifyContent: 'space-between', transform: `translateY(${(1 - pIn) * 20}px)` }}>
        <div style={{ fontFamily: SERIF, fontSize: P ? 50 : 52, lineHeight: 1.12, color: CLAUDE.CARD }}>{paper}</div>
        <div>
          <div style={{ fontFamily: SANS, fontSize: P ? 38 : 38, color: CLAUDE.CARD }}>{authors}</div>
          <div style={{ fontFamily: SANS, fontSize: P ? 38 : 38, color: CLAUDE.CARD, marginTop: 6 }}>{org}</div>
        </div>
      </div>
      <Img src={staticFile('logos/google/google-01.svg')} style={{ position: 'absolute', right: W(P) - S.r, top: S.y + (P ? 60 : 30), height: P ? 84 : 76, opacity: pIn }} />
      <div style={{ position: 'absolute', left: ax, top: ay, display: 'flex', flexDirection: 'column', gap: P ? 6 : 10 }}>
        {acro.map(([L, rest], i) => (
          <div key={L} style={{ opacity: aIn(i), fontFamily: SERIF, fontSize: P ? 84 : 92, lineHeight: 1.05, color: CLAUDE.INK, whiteSpace: 'nowrap' }}>
            <span style={{ color: ACC_TEXT }}>{L}</span>{rest}
          </div>
        ))}
      </div>
      <div style={{ position: 'absolute', left: S.x, top: ty, width: S.w, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: P ? 10 : 18, opacity: rIn, flexWrap: P ? 'wrap' : 'nowrap', rowGap: 24 }}>
        {QUERY.map((q, i) => (
          <React.Fragment key={i}>
            {i === TO && <span style={{ fontSize: fs * 1.2 }}><Arrow color={ACC_TEXT} /></span>}
            <Tile w={q} s={i === TO ? 'focus' : 'seen'} size={fs} />
            {i === TO && <span style={{ fontSize: fs * 1.2 }}><Arrow color={ACC_TEXT} flip /></span>}
          </React.Fragment>
        ))}
      </div>
      <Spark st={st} text={sparkLine} at={0.82} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// BtMask — B05: masked words + next-sentence task + RoBERTa
// ===========================================================================
const MASK_SENT = ['the', 'traveler', 'from', 'brazil', 'needs', 'a', 'visa', 'to', 'enter', 'the', 'usa'];
const MASKED = [3, 7];   // 2 of 11 words ≈ 15–20 % (the paper masks 15 % of tokens)
export const btMaskSchema = z.object({
  title: z.string().default('Fill in the blank'),
  rate: z.string().default('hide 15% of the words'),
  guess: z.string().default('guess each from both sides'),
  nspA: z.string().default('Sentence A'),
  nspB: z.string().default('Sentence B'),
  nspQ: z.string().default('Does B really follow A?'),
  roberta: z.string().default('RoBERTa (2019): this second task wasn’t needed'),
  sparkLine: z.string().default('Fill in the blank.'),
  durationSeconds: z.number().optional(),
});
export const btMaskMeta = durMeta(6.41);
export const BtMask: React.FC<z.infer<typeof btMaskSchema>> = ({ title, rate, guess, nspA, nspB, nspQ, roberta, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const sIn = ease(ramp(t, 0.02, 0.08));
  const mk = ramp(t, 0.08, 0.14) > 0.5;
  const filled = ramp(t, 0.34, 0.4) > 0.5;
  const gIn = ease(ramp(t, 0.22, 0.3));
  const nIn = ease(ramp(t, 0.5, 0.58));
  const rbIn = ease(ramp(t, 0.76, 0.82));
  const fs = P ? 50 : 44;
  const sy = P ? 300 : 210;
  const ny = P ? 820 : 520;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Row left={S.x} top={sy} width={S.w} gap={P ? 14 : 16} center={P} a={sIn}>
        {MASK_SENT.map((w, i) => {
          const m = MASKED.includes(i);
          return <Tile key={i} w={w} s={m ? (filled ? 'focus' : mk ? 'mask' : 'plain') : 'plain'} size={fs} />;
        })}
      </Row>
      <div style={{ position: 'absolute', left: S.x, top: P ? sy + 290 : sy + 150, width: S.w, display: 'flex', gap: 24, flexWrap: 'wrap', justifyContent: P ? 'center' : 'flex-start', alignItems: 'center' }}>
        <Pill text={rate} size={P ? 42 : 44} a={sIn} />
        <span style={{ opacity: gIn, display: 'inline-flex', alignItems: 'center', gap: 14, fontSize: P ? 54 : 56 }}>
          <Arrow color={ACC_TEXT} /><Pill text={guess} size={P ? 42 : 44} accent /><Arrow color={ACC_TEXT} flip />
        </span>
      </div>
      <Card style={{ left: S.x, top: ny, width: P ? S.w : S.w, opacity: nIn, padding: P ? '34px 36px' : '34px 44px', display: 'flex', flexDirection: P ? 'column' : 'row', alignItems: P ? 'flex-start' : 'center', gap: P ? 22 : 30 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 20, fontSize: 52 }}>
          <Pill text={nspA} size={P ? 42 : 44} /><Arrow /><Pill text={nspB} size={P ? 42 : 44} />
        </div>
        <span style={{ fontFamily: SERIF, fontSize: P ? 60 : 62, color: CLAUDE.INK, lineHeight: 1.1, whiteSpace: P ? undefined : 'nowrap' }}>{nspQ}</span>
      </Card>
      <div style={{ position: 'absolute', left: S.x, top: P ? ny + 330 : ny + 190, width: S.w, textAlign: P ? 'center' : 'left', opacity: rbIn }}>
        <Pill text={roberta} size={P ? 36 : 42} accent />
      </div>
      <Spark st={st} text={sparkLine} at={0.88} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// BtToy — B06: our numpy run, left only vs both sides
// ===========================================================================
export const btToySchema = z.object({
  title: z.string().default('Our numpy toy'),
  leftName: z.string().default('left only'),
  bothName: z.string().default('both sides'),
  sparkLine: z.string().default('Both sides help.'),
  durationSeconds: z.number().optional(),
});
export const btToyMeta = durMeta(4.82);
export const BtToy: React.FC<z.infer<typeof btToySchema>> = ({ title, leftName, bothName, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const ex = BT.example;
  const eIn = ease(ramp(t, 0.02, 0.08));
  const gIn = ease(ramp(t, 0.1, 0.18));
  const bIn = ease(ramp(t, 0.24, 0.3));
  const gBoth = ease(ramp(t, 0.3, 0.5)), gLeft = ease(ramp(t, 0.55, 0.75));
  const nIn = ease(ramp(t, 0.6, 0.7));
  const fs = P ? 46 : 46;
  const ey = P ? 280 : 200;
  const by = P ? 820 : 560;
  const barMaxW = P ? S.w - 250 : 1100;
  const labW = P ? 0 : 300;
  const bar = (name: string, v: number, g: number, acc: boolean, y: number) => (
    <div style={{ position: 'absolute', left: S.x, top: y, width: S.w, opacity: bIn }}>
      <div style={{ fontFamily: SANS, fontSize: P ? 42 : 44, color: acc ? ACC_TEXT : CLAUDE.INK, marginBottom: 8, ...(P ? {} : { position: 'absolute', left: 0, top: 18, width: labW }) }}>{name}</div>
      <div style={{ display: 'flex', alignItems: 'center', gap: 24, marginLeft: labW }}>
        <div style={{ height: P ? 84 : 90, width: barMaxW * v * g, background: acc ? ACC_TEXT : CLAUDE.INK, borderRadius: 10 }} />
        <span style={{ fontFamily: SERIF, fontSize: P ? 88 : 96, lineHeight: 1, color: acc ? ACC_TEXT : CLAUDE.INK, opacity: g }}>{pct(v * Math.min(1, g / 0.999), 1)}</span>
      </div>
    </div>
  );
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Row left={S.x} top={ey} width={S.w} gap={P ? 12 : 16} center={P} a={eIn}>
        {ex.words.map((w, i) => <Tile key={i} w={w} s={i === ex.blank ? 'mask' : 'plain'} size={fs} />)}
      </Row>
      <div style={{ position: 'absolute', left: S.x, top: P ? ey + 250 : ey + 120, width: S.w, display: 'flex', flexDirection: P ? 'column' : 'row', gap: P ? 18 : 60, opacity: gIn, alignItems: P ? 'center' : 'center' }}>
        {[[leftName, ex.left], [bothName, ex.both]].map(([n, g]) => (
          <div key={n} style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
            <span style={{ fontFamily: SANS, fontSize: P ? 42 : 44, color: CLAUDE.INK }}>{n} guesses</span>
            <Tile w={g} s={g === ex.answer ? 'seen' : 'focus'} size={fs} />
            <Check ok={g === ex.answer} size={P ? 56 : 60} />
          </div>
        ))}
      </div>
      {bar(bothName, BT.accBoth as number, gBoth, true, by - (P ? 0 : 0))}
      {bar(leftName, BT.accLeft as number, gLeft, false, by + (P ? 190 : 140))}
      <Label text={`share of ${BT.nMasked} held-out blanks guessed right · same model, same training, 4 context words each`} size={P ? 32 : 32} color={CLAUDE.INK_SOFT}
        style={{ left: S.x, top: P ? by + 400 : by + 290, width: S.w, textAlign: P ? 'center' : 'left', opacity: nIn }} />
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// BtScale — B07: what it read, how big, what it did
// ===========================================================================
export const btScaleSchema = z.object({
  title: z.string().default('What it read'),
  words: z.string().default('3.3 billion words'),
  wordsParts: z.array(z.tuple([z.string(), z.number()])).default([['English Wikipedia · 2.5 B', 2.5], ['books · 0.8 B', 0.8]]),
  params: z.string().default('340 million parameters'),
  paramsNote: z.string().default('BERT-Large · Base: 110 million'),
  fine: z.string().default('one pretrained model + a small extra layer'),
  tasks: z.string().default('records on 11 tasks'),
  taskNames: z.array(z.string()).default(['GLUE ×8', 'SQuAD 1.1', 'SQuAD 2.0', 'SWAG']),
  qa: z.string().default('incl. question answering'),
  sparkLine: z.string().default('One model, many tasks.'),
  durationSeconds: z.number().optional(),
});
export const btScaleMeta = durMeta(6.7);
export const BtScale: React.FC<z.infer<typeof btScaleSchema>> = ({ title, words, wordsParts, params, paramsNote, fine, tasks, taskNames, qa, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const wIn = ease(ramp(t, 0.03, 0.12)), wBar = ease(ramp(t, 0.06, 0.28));
  const pIn = ease(ramp(t, 0.32, 0.4));
  const fIn = ease(ramp(t, 0.55, 0.62));
  const lit = Math.floor(ramp(t, 0.62, 0.8) * 11 + 0.001);
  const colW = P ? S.w : (S.w - 80) / 2;
  const total = wordsParts.reduce((s, p) => s + p[1], 0);
  const y1 = P ? 280 : 200;
  const y2 = P ? 640 : 200;
  const x2 = P ? S.x : S.x + colW + 80;
  const y3 = P ? 880 : 640;
  const sq = P ? 62 : 64;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: y1, width: colW, opacity: wIn }}>
        <div style={{ fontFamily: SERIF, fontSize: P ? 100 : 96, lineHeight: 1.05, color: CLAUDE.INK }}>{words}</div>
        <div style={{ display: 'flex', marginTop: 18, height: P ? 56 : 60, width: colW, gap: 8 }}>
          {wordsParts.map(([n, v], i) => <div key={n} style={{ width: `${(v / total) * 100 * wBar}%`, background: i ? ACC_TEXT : CLAUDE.INK, borderRadius: 8 }} />)}
        </div>
        <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: 12, fontFamily: SANS, fontSize: P ? 34 : 34, color: CLAUDE.INK, opacity: wBar }}>
          {wordsParts.map(([n], i) => <span key={n} style={{ color: i ? ACC_TEXT : CLAUDE.INK }}>{n}</span>)}
        </div>
      </div>
      <div style={{ position: 'absolute', left: x2, top: y2, width: colW, opacity: pIn }}>
        <div style={{ fontFamily: SERIF, fontSize: P ? 84 : 96, lineHeight: 1.05, color: CLAUDE.INK }}>{params}</div>
        <div style={{ marginTop: 18 }}><Pill text={paramsNote} size={P ? 36 : 38} /></div>
      </div>
      <Card style={{ left: S.x, top: y3, width: S.w, opacity: fIn, padding: P ? '30px 34px' : '30px 44px', display: 'flex', flexDirection: P ? 'column' : 'row', gap: P ? 20 : 40, alignItems: P ? 'flex-start' : 'center' }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 8, flex: 'none', width: P ? undefined : 640 }}>
          <span style={{ fontFamily: SANS, fontSize: P ? 38 : 38, color: CLAUDE.INK }}>{fine}</span>
          <span style={{ fontFamily: SERIF, fontSize: P ? 70 : 72, lineHeight: 1.05, color: ACC_TEXT }}>{tasks}</span>
        </div>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
          <div style={{ display: 'flex', gap: 10 }}>
            {Array.from({ length: 11 }, (_, i) => (
              <div key={i} style={{ width: sq, height: sq, borderRadius: 10, background: i < lit ? (i >= 8 && i <= 9 ? ACC_TEXT : CLAUDE.INK) : CLAUDE.FOOTER, border: `3px solid ${i < lit ? 'transparent' : CLAUDE.BORDER}`, boxSizing: 'border-box' }} />
            ))}
          </div>
          <div style={{ display: 'flex', gap: 14, flexWrap: 'wrap', opacity: lit >= 11 ? 1 : 0.0 + lit / 11 }}>
            {taskNames.map((n) => <Pill key={n} text={n} size={P ? 30 : 30} fill={CLAUDE.INK_SOFT} />)}
            <Pill text={qa} size={P ? 30 : 30} accent />
          </div>
        </div>
      </Card>
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// BtFixed — B08: 1 in 10 searches; the visa query fixed
// ===========================================================================
export const btFixedSchema = z.object({
  title: z.string().default('October 2019'),
  share: z.string().default('1 in 10'),
  shareNote: z.string().default('U.S. English searches helped by BERT'),
  understood: z.string().default('"to" understood'),
  resultHead: z.string().default('U.S. visa information'),
  resultBody: z.string().default('for travelers from Brazil'),
  source: z.string().default('Google Search blog, 25 Oct 2019'),
  sparkLine: z.string().default('The word mattered.'),
  durationSeconds: z.number().optional(),
});
export const btFixedMeta = durMeta(6.2);
export const BtFixed: React.FC<z.infer<typeof btFixedSchema>> = ({ title, share, shareNote, understood, resultHead, resultBody, source, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const gIn = (i: number) => ease(ramp(t, 0.03 + i * 0.025, 0.07 + i * 0.025));
  const one = ease(ramp(t, 0.4, 0.48));
  const qIn = ease(ramp(t, 0.6, 0.66));
  const uIn = ease(ramp(t, 0.66, 0.7));
  const rIn = ease(ramp(t, 0.72, 0.78));
  const ic = P ? 78 : 80;
  const gy = P ? 270 : 200;
  const qy = P ? 620 : 430;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Img src={staticFile('logos/google/google-01.svg')} style={{ position: 'absolute', right: W(P) - S.r, top: S.y + (P ? 60 : 30), height: P ? 84 : 76, opacity: gIn(0) }} />
      <div style={{ position: 'absolute', left: S.x, top: gy, width: S.w, display: 'flex', alignItems: 'center', gap: P ? 30 : 50, flexDirection: P ? 'column' : 'row' }}>
        <div style={{ display: 'flex', gap: P ? 12 : 14 }}>
          {Array.from({ length: 10 }, (_, i) => (
            <svg key={i} viewBox="0 0 24 24" width={ic} height={ic} style={{ opacity: gIn(i) }}>
              <rect x={0} y={0} width={24} height={24} rx={5} fill={i === 0 && one > 0.5 ? CLAUDE.SPARK : CLAUDE.INK} />
              <circle cx={10.5} cy={10.5} r={5} fill="none" stroke={CLAUDE.CARD} strokeWidth={2.2} />
              <path d="M14.3 14.3L18.5 18.5" stroke={CLAUDE.CARD} strokeWidth={2.2} strokeLinecap="round" />
            </svg>
          ))}
        </div>
        <div style={{ opacity: one, textAlign: P ? 'center' : 'left' }}>
          <div style={{ fontFamily: SERIF, fontSize: P ? 110 : 110, lineHeight: 1, color: ACC_TEXT }}>{share}</div>
          <div style={{ fontFamily: SANS, fontSize: P ? 38 : 38, color: CLAUDE.INK }}>{shareNote}</div>
        </div>
      </div>
      <SearchBar x={S.x} y={qy} w={S.w} P={P} typed={qIn > 0.5 ? 1 : 0} toState={uIn > 0.5 ? 'focus' : 'plain'} a={qIn} />
      <div style={{ position: 'absolute', left: S.x, top: P ? qy + 235 : qy + 140, width: S.w, textAlign: P ? 'center' : 'left', opacity: uIn }}>
        <Pill text={understood} size={P ? 42 : 40} accent />
      </div>
      <Card style={{ left: S.x, top: P ? qy + 330 : qy + 230, width: P ? S.w : 1100, opacity: rIn, padding: P ? '34px 40px' : '30px 46px', display: 'flex', alignItems: 'center', gap: 40 }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 6, flex: 1 }}>
          <span style={{ fontFamily: SERIF, fontSize: P ? 66 : 66, lineHeight: 1.05, color: CLAUDE.INK }}>{resultHead}</span>
          <span style={{ fontFamily: SERIF, fontSize: P ? 66 : 66, lineHeight: 1.05, color: CLAUDE.INK }}>{resultBody}</span>
        </div>
        <Check ok size={P ? 100 : 110} />
      </Card>
      <Label text={source} size={P ? 32 : 30} color={CLAUDE.INK_SOFT} style={{ left: S.x, top: P ? qy + 600 : qy + 440, width: P ? S.w : 1100, textAlign: P ? 'center' : 'right', opacity: rIn }} />
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// BtBranches — B09: one trunk, two branches
// ===========================================================================
export const btBranchesSchema = z.object({
  title: z.string().default('Two branches'),
  trunk: z.string().default('Transformer'),
  bert: z.object({ name: z.string(), reads: z.string(), does: z.string(), uses: z.string() }).default({ name: 'BERT', reads: 'reads both ways', does: 'understands text', uses: 'search · classification' }),
  gpt: z.object({ name: z.string(), reads: z.string(), does: z.string(), uses: z.string() }).default({ name: 'GPT', reads: 'reads left to right', does: 'writes text', uses: 'today’s chatbots' }),
  sparkLine: z.string().default('Read, or write.'),
  durationSeconds: z.number().optional(),
});
export const btBranchesMeta = durMeta(6.6);
export const BtBranches: React.FC<z.infer<typeof btBranchesSchema>> = ({ title, trunk, bert, gpt, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const tIn = ease(ramp(t, 0.02, 0.08));
  const bIn = ease(ramp(t, 0.05, 0.14));
  const gIn = ease(ramp(t, 0.3, 0.38));
  const cIn = ease(ramp(t, 0.58, 0.66));
  const sIn = ease(ramp(t, 0.76, 0.84));
  const ty = P ? 290 : 200;
  const cw = P ? S.w : (S.w - 80) / 2;
  const cy = P ? 440 : 360;
  const ch = P ? 390 : 520;
  const cx = (i: number) => (P ? S.x : S.x + i * (cw + 80));
  const cyy = (i: number) => (P ? cy + i * (ch + 40) : cy);
  const card = (b: typeof bert, i: number, a: number, useA: number) => (
    <Card style={{ left: cx(i), top: cyy(i), width: cw, height: ch, opacity: a, ...(i === 1 ? { borderColor: ACC_TEXT } : {}), padding: P ? '30px 38px' : '40px 46px', display: 'flex', flexDirection: 'column', gap: P ? 12 : 18 }}>
      <span style={{ fontFamily: SERIF, fontSize: P ? 96 : 110, lineHeight: 1, color: i ? ACC_TEXT : CLAUDE.INK }}>{b.name}</span>
      <span style={{ fontFamily: SANS, fontSize: P ? 44 : 48, color: CLAUDE.INK }}>{b.reads}</span>
      <span style={{ fontFamily: SANS, fontSize: P ? 44 : 48, color: CLAUDE.INK }}>{b.does}</span>
      <div style={{ marginTop: 'auto', opacity: useA, display: 'flex', alignItems: 'center', gap: 16, fontSize: P ? 50 : 54 }}>
        <Arrow color={i ? ACC_TEXT : CLAUDE.INK} /><Pill text={b.uses} size={P ? 42 : 44} accent={i === 1} />
      </div>
    </Card>
  );
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: ty, width: S.w, textAlign: 'center', opacity: tIn }}>
        <Pill text={trunk} size={P ? 50 : 54} fill={CLAUDE.INK_SOFT} />
      </div>
      {!P && (
        <svg width={W(P)} height={H(P)} style={{ position: 'absolute', left: 0, top: 0 }}>
          <path d={`M${W(P) / 2} ${ty + 80} L${W(P) / 2} ${ty + 110} L${cx(0) + cw / 2} ${ty + 110} L${cx(0) + cw / 2} ${cy - 14}`} fill="none" stroke={CLAUDE.INK} strokeWidth={5} opacity={bIn} />
          <path d={`M${W(P) / 2} ${ty + 110} L${cx(1) + cw / 2} ${ty + 110} L${cx(1) + cw / 2} ${cy - 14}`} fill="none" stroke={ACC_TEXT} strokeWidth={5} opacity={gIn} />
        </svg>
      )}
      {card(bert, 0, bIn, sIn)}
      {card(gpt, 1, gIn, cIn)}
      <Spark st={st} text={sparkLine} at={0.9} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};
