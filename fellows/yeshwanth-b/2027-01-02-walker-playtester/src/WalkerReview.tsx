import React from 'react';
import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';

/**
 * WalkerReview — a brutalist evidence board for "Walker: what it is, what's broken, how to fix it"
 * (a contribution review). One component backs every beat; the beat's content is a list of PAGES, each a
 * list of typed BLOCKS, revealed on `cues` (seconds from the beat start, placed on the spoken phrases).
 *
 * Grammar: white ground, black ink, ONE red (#C8102E) for problems only (wrong lines, errors, "not found",
 * the contradiction). Monospace everywhere (Menlo). Hard edges, no gradients, no shadows. Every beat carries a
 * status tag in the top-right corner: OBSERVED or LIVE (solid), PROPOSED (outlined), PENDING (dashed).
 *
 * Block kinds (all take `at`: a cue index, or {c, dt} = cue index + seconds):
 *   text    {t, s: hero|xl|l, color: ink|red|gray, bold, center}   `backticks` render as inline code
 *   code    {path, lines[], hi[] (substrings in red), hiLines[] (red band rows), start (gutter line no.), lineAt[]}
 *   term    {title, logo, lines[{t, kind: cmd|err|ok|note|gap, at}]}
 *   flow    {items[{t, at}], wrap, vertical, colFrac}  boxes joined by arrows (portrait or vertical: stacked, ↓)
 *   img     {src (data URI), label, caption, h, hP, checker}   a real image; checker shows transparency
 *   list    {title, marks: num|box, items[{t, logo, at}]}
 *   cards   {cols, items[{n, title, path, body, at}]}
 *   compare {items[{path, value, at}], sepAt}  two claims with a red ≠ between them
 *   quote   {t, src}
 *   box     {label, lines[], invert}
 *   fix     {n, title, chip, problem, items[{t | code[], at}], show[]}
 *   row     {blocks[], weights[]}             landscape side by side; portrait stacks them
 * Long code lines wrap at the column width; a continuation row is indented and marked by a grey rule.
 * Layout reads useVideoConfig: 1920x1080 (16:9 id) or 1080x1920 (the *916 id). Portrait pages come from
 * `pagesP` when given (the tall frame holds less per page), else `pages`.
 */

const MONO = 'Menlo, "PT Mono", "DejaVu Sans Mono", monospace';
const ADV = 0.6021; // Menlo advance width / em

// Two skins share every layout. `brutal`: white / black / one red, monospace everywhere, hard edges.
// `claude`: the Claude fidelity palette (tokens/claude.ts) in the SkillTeardown card language — cream page,
// white cards on hairline borders, rounded corners, serif headline, sans caps eyebrow, italic serif spark
// caption; the one red becomes the warm WARN (#A44A32), terracotta stays the single focal accent.
const PAL = {
  brutal: { bg: '#FFFFFF', ink: '#000000', red: '#C8102E', gray: '#545454', wash: '#EDEDED', rule: '#9A9A9A',
    line: '#000000', card: '#FFFFFF', headBg: '#000000', headInk: '#FFFFFF', termBg: '#000000', termInk: '#FFFFFF',
    termNote: '#BDBDBD', termRule: '#545454', errBg: '#C8102E', errInk: '#FFFFFF', bandBg: '#C8102E', bandInk: '#FFFFFF',
    hotBg: '#000000', hotInk: '#FFFFFF', accent: '#C8102E', radius: 0, headRule: true },
  claude: { bg: CLAUDE.PAGE, ink: CLAUDE.INK, red: '#A44A32', gray: CLAUDE.INK_SOFT, wash: CLAUDE.PILL, rule: CLAUDE.GHOST,
    line: '#D9D4C7', card: CLAUDE.CARD, headBg: CLAUDE.FOOTER, headInk: CLAUDE.INK, termBg: CLAUDE.CARD, termInk: CLAUDE.INK,
    termNote: CLAUDE.INK_SOFT, termRule: '#D9D4C7', errBg: '#F6E4DD', errInk: '#A44A32', bandBg: '#F6E4DD', bandInk: '#A44A32',
    hotBg: '#FBEDE6', hotInk: CLAUDE.INK, accent: CLAUDE.SPARK, radius: 14, headRule: false },
};
let C: typeof PAL.brutal = PAL.brutal;
let TXT = MONO;       // prose face
let HEAD = MONO;      // heading face

// GATE T: lowercase x-height (Menlo 0.547 em) >= 1.9% of the frame height, so lowercase runs are >= 40 px
// on the 1080 canvas and >= 68 px on the 1920 canvas; caps-only labels may be smaller (cap height 0.73 em).
const SZB = {
  L: { hero: 210, xl: 60, l: 44, code: 40, label: 32, heading: 50, tag: 30, gap: 22, pad: 20, bw: 4,
       x0: 96, cw: 1728, top: 64, content: 178, bottom: 968, headTop: 64, headAdv: 0.62 },
  P: { hero: 190, xl: 84, l: 68, code: 68, label: 50, heading: 64, tag: 46, gap: 34, pad: 22, bw: 5,
       x0: 54, cw: 972, top: 120, content: 420, bottom: 1590, headTop: 240, headAdv: 0.62 },
};
// claude skin: sans x-height ~0.52 em and EB Garamond ~0.40 em, so prose >= 44 / 72 px and serif >= 64 / 92 px.
const SZC = {
  L: { hero: 200, xl: 56, l: 44, code: 40, label: 30, heading: 64, tag: 30, gap: 22, pad: 20, bw: 2,
       x0: 96, cw: 1728, top: 64, content: 208, bottom: 930, headTop: 104, headAdv: 0.47 },
  P: { hero: 190, xl: 84, l: 72, code: 68, label: 50, heading: 92, tag: 46, gap: 34, pad: 22, bw: 3,
       x0: 54, cw: 972, top: 120, content: 420, bottom: 1505, headTop: 300, headAdv: 0.47 },
};
const SZ = SZB;
type Sz = typeof SZB.L;

type Cue = number | { c: number; dt?: number } | undefined;

const Ctx = React.createContext<{ t: number; fps: number; frame: number; cues: number[]; S: Sz; portrait: boolean;
  logos: Record<string, string> }>({ t: 0, fps: 30, frame: 0, cues: [], S: SZ.L, portrait: false, logos: {} });

const useB = () => React.useContext(Ctx);

const cueTime = (cues: number[], at: Cue) => {
  if (at === undefined || at === null) return 0;
  if (typeof at === 'number') return at < 0 ? 0 : (cues[at] ?? 0);
  return (cues[at.c] ?? 0) + (at.dt ?? 0);
};

// A hard-edged reveal: 5 frames of opacity + a 10 px rise. Nothing before its cue.
const useReveal = (at: Cue) => {
  const { frame, fps, cues } = useB();
  const f0 = Math.round(cueTime(cues, at) * fps);
  const k = interpolate(frame, [f0, f0 + 5], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return { opacity: k, transform: `translateY(${(1 - k) * 10}px)` } as React.CSSProperties;
};

const Reveal: React.FC<{ at: Cue; style?: React.CSSProperties; children?: React.ReactNode }> = ({ at, style, children }) => {
  const r = useReveal(at);
  return <div style={{ ...style, ...r }}>{children}</div>;
};

// A file path that may wrap only after a '/', '_' or '-', or at a space (and only where it must).
const PathText: React.FC<{ t: string }> = ({ t }) => (
  <>{t.split(' ').map((word, k) => <React.Fragment key={k}>{k ? ' ' : ''}{word.split(/(?<=[/_-])/).map((seg, j, arr) =>
    <React.Fragment key={j}><span style={{ whiteSpace: 'nowrap' }}>{seg}</span>{j < arr.length - 1 ? <wbr /> : null}</React.Fragment>)}</React.Fragment>)}</>
);

// Inline `code` spans inside prose.
const Rich: React.FC<{ t: string }> = ({ t }) => {
  const parts = t.split('`');
  return <>{parts.map((p, i) => i % 2 === 1
    ? <span key={i} style={{ background: C.wash, padding: '0 0.25em', whiteSpace: 'pre-wrap' }}>{p}</span>
    : <span key={i}>{p}</span>)}</>;
};

// Wrap one source line into rows of at most `cols` characters, breaking after a space where possible.
const wrapLine = (s: string, cols: number): [number, number][] => {
  const rows: [number, number][] = [];
  let i = 0;
  let first = true;
  while (i < s.length || first) {
    const width = first ? cols : cols - 2;
    if (s.length - i <= width) { rows.push([i, s.length]); break; }
    let j = i + width;
    let best = -1;
    for (const set of [' ', '/,(;', '-']) {   // prefer a space, then path/punctuation, then a hyphen
      for (let q = j - 1; q > i + width * 0.35; q--) { if (set.includes(s[q])) { best = q; break; } }
      if (best > 0) break;
    }
    if (best > 0) j = best + 1;
    rows.push([i, j]);
    i = j;
    first = false;
  }
  return rows;
};

const Chip: React.FC<{ tag: string; size: number }> = ({ tag, size }) => {
  const T = tag.toUpperCase();
  const solid = T === 'OBSERVED' || T === 'LIVE';
  const dashed = T === 'PENDING';
  return (
    <div style={{ display: 'inline-block', fontFamily: TXT, fontWeight: 700, fontSize: size, letterSpacing: '0.08em',
      lineHeight: 1, padding: `${size * 0.42}px ${size * 0.6}px`, color: solid ? C.bg : C.ink, background: solid ? C.ink : C.bg,
      border: `${Math.max(C === PAL.brutal ? 4 : 3, size * 0.1)}px ${dashed ? 'dashed' : 'solid'} ${C.ink}`, borderRadius: C.radius ? 999 : 0 }}>{T}</div>
  );
};

// ── block renderers ─────────────────────────────────────────────────────────

const TextB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S } = useB();
  const fs = (S as any)[b.s ?? 'l'] as number;
  const color = b.color === 'red' ? C.red : b.color === 'gray' ? C.gray : C.ink;
  return (
    <Reveal at={b.at} style={{ width: w, fontFamily: TXT, fontSize: fs, fontWeight: b.bold || b.s === 'hero' ? 700 : 400,
      color, lineHeight: b.s === 'hero' ? 1 : 1.25, textAlign: b.center ? 'center' : 'left',
      letterSpacing: b.s === 'hero' ? '0.02em' : 0, overflowWrap: 'anywhere' }}>
      <Rich t={b.t} />
    </Reveal>
  );
};

// mk: [{s, at, line?}] — a substring that takes the accent highlight once its cue passes (keys named by the narration).
// nums: explicit gutter numbers (a verbatim excerpt that skips lines). scroll: {vh, vhP, a, b} — a fixed viewport
// that scrolls from the first row to the last between cues a and b.
const CodeRows: React.FC<{ lines: string[]; hi?: string[]; hiLines?: number[]; hiAt?: Cue; start?: number; w: number; fs: number;
  dark?: boolean; lineAt?: Cue[]; mk?: { s: string; at: Cue; line?: number }[]; nums?: number[];
  scroll?: { vh: number; vhP?: number; a: Cue; b: Cue } }> = ({ lines, hi = [], hiLines = [], hiAt, start, w, fs, dark, lineAt, mk = [], nums, scroll }) => {
  const { S, t, cues, portrait } = useB();
  const bandOn = t + 1e-6 >= cueTime(cues, hiAt);
  const gutter = nums ? String(Math.max(...nums)).length + 1 : start !== undefined ? String(start + lines.length - 1).length + 1 : 0;
  const cols = Math.max(8, Math.floor((w - 2 * S.pad) / (fs * ADV)) - gutter);
  const lh = fs * (portrait ? 1.3 : 1.27);
  const totalH = lines.reduce((a, line) => a + (line === '' ? lh * 0.5 : wrapLine(line, cols).length * lh), 0);
  const vh = scroll ? (portrait ? (scroll.vhP ?? scroll.vh) : scroll.vh) : 0;
  const k = scroll ? interpolate(t, [cueTime(cues, scroll.a), cueTime(cues, scroll.b)], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) : 0;
  const shift = scroll ? Math.max(0, totalH - vh) * (0.5 - 0.5 * Math.cos(Math.PI * k)) : 0;
  return (
    <div style={{ padding: `${S.pad * (portrait ? 0.7 : 0.4)}px ${S.pad}px`, fontFamily: MONO, fontSize: fs, lineHeight: `${lh}px`,
      color: dark ? C.bg : C.ink }}>
      <div style={scroll ? { height: vh, overflow: 'hidden' } : undefined}>
      <div style={scroll ? { transform: `translateY(${-shift}px)` } : undefined}>
      {lines.map((line, li) => {
        const mask: (false | 'r' | 'm')[] = new Array(line.length).fill(false);
        for (const h of hi) {
          let k = line.indexOf(h);
          while (k >= 0) { for (let q = k; q < k + h.length; q++) mask[q] = 'r'; k = line.indexOf(h, k + h.length); }
        }
        for (const m of mk) {
          if ((m.line ?? 0) !== li || t + 1e-6 < cueTime(cues, m.at)) continue;
          const k = line.indexOf(m.s);
          if (k >= 0) for (let q = k; q < k + m.s.length; q++) mask[q] = 'm';
        }
        const band = bandOn && hiLines.includes(li);
        const rows = wrapLine(line, cols);
        const inner = rows.map(([a, z2], ri) => {
          const runs: { s: string; red: false | 'r' | 'm' }[] = [];
          for (let q = a; q < z2; q++) {
            const red = mask[q];
            if (runs.length && runs[runs.length - 1].red === red) runs[runs.length - 1].s += line[q];
            else runs.push({ s: line[q], red });
          }
          return (
            <div key={ri} style={{ display: 'flex', whiteSpace: 'pre', position: 'relative' }}>
              {gutter > 0 && <span style={{ width: `${gutter}ch`, color: band ? C.bandInk : C.gray, flex: 'none' }}>
                {ri === 0 ? String(nums ? nums[li] : (start ?? 1) + li).padStart(gutter - 1, ' ') : ''}</span>}
              {ri > 0 && <span style={{ width: '2ch', flex: 'none', position: 'relative' }}>
                <span style={{ position: 'absolute', left: '0.6ch', top: lh * 0.18, bottom: lh * 0.18, width: Math.max(3, fs * 0.08),
                  background: band ? C.bandInk : C.rule }} /></span>}
              <span>{runs.map((r, k) => <span key={k} style={r.red === 'm' ? { background: C.hotBg, color: C.ink, fontWeight: 700,
                boxShadow: `inset 0 -${Math.max(3, fs * 0.09)}px 0 ${C.accent}` } : r.red && !band ? { color: C.red, fontWeight: 700 } : undefined}>{r.s}</span>)}</span>
            </div>
          );
        });
        const style: React.CSSProperties = band
          ? { background: C.bandBg, color: C.bandInk, fontWeight: 700, margin: `0 -${S.pad}px`, padding: `0 ${S.pad}px` }
          : {};
        if (line === '') return <div key={li} style={{ height: lh * 0.5 }} />;
        return lineAt && lineAt[li] !== undefined
          ? <Reveal key={li} at={lineAt[li]} style={style}>{inner}</Reveal>
          : <div key={li} style={style}>{inner}</div>;
      })}
      </div>
      </div>
    </div>
  );
};

const CodeB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S } = useB();
  return (
    <Reveal at={b.at} style={{ width: w, border: `${S.bw}px solid ${C.line}`, boxSizing: 'border-box', borderRadius: C.radius, overflow: 'hidden', background: C.card }}>
      <div style={{ background: C.headBg, color: C.headInk, fontFamily: MONO, fontSize: S.code, lineHeight: 1.3,
        padding: `${S.pad * 0.2}px ${S.pad}px` }}><PathText t={b.path} /></div>
      <CodeRows lines={b.lines} hi={b.hi} hiLines={b.hiLines} hiAt={b.hiAt} start={b.start} w={w - 2 * S.bw} fs={S.code} lineAt={b.lineAt}
        mk={b.mk} nums={b.nums} scroll={b.scroll} />
    </Reveal>
  );
};

const TermB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S, logos } = useB();
  const fs = S.code;
  const cols = Math.max(8, Math.floor((w - 2 * S.bw - 2 * S.pad) / (fs * ADV)));
  const lh = fs * 1.34;
  return (
    <Reveal at={b.at} style={{ width: w, background: C.termBg, border: `${S.bw}px solid ${C.line}`, boxSizing: 'border-box', borderRadius: C.radius, overflow: 'hidden' }}>
      {b.title && <div style={{ display: 'flex', alignItems: 'center', gap: S.pad * 0.6, padding: `${S.pad * 0.4}px ${S.pad}px`,
        borderBottom: `2px solid ${C.termRule}`, fontFamily: MONO, fontSize: S.label, fontWeight: 700, color: C.termNote, letterSpacing: '0.06em' }}>
        {b.logo && logos[b.logo] && <Img src={logos[b.logo]} style={{ height: S.label * 1.15, filter: C === PAL.brutal ? 'grayscale(1) invert(1)' : 'grayscale(1)' }} />}
        {b.title}</div>}
      <div style={{ padding: `${S.pad * 0.6}px ${S.pad}px`, fontFamily: MONO, fontSize: fs, lineHeight: `${lh}px` }}>
        {b.lines.map((ln: any, i: number) => {
          if (ln.kind === 'gap') return <div key={i} style={{ height: lh * 0.55 }} />;
          const rows = wrapLine(ln.t, cols);
          const err = ln.kind === 'err';
          const color = ln.kind === 'note' ? C.termNote : err ? C.errInk : C.termInk;
          return (
            <Reveal key={i} at={ln.at} style={{ color, fontWeight: ln.kind === 'cmd' || err ? 700 : 400,
              background: err ? C.errBg : 'transparent', margin: err ? `0 -${S.pad}px` : 0, padding: err ? `0 ${S.pad}px` : 0 }}>
              {rows.map(([a, z2], ri) => (
                <div key={ri} style={{ whiteSpace: 'pre', display: 'flex' }}>
                  {ri > 0 && <span style={{ width: '2ch', flex: 'none', position: 'relative' }}>
                    <span style={{ position: 'absolute', left: '0.6ch', top: lh * 0.18, bottom: lh * 0.18, width: Math.max(3, fs * 0.08),
                      background: err ? C.errInk : C.termRule }} /></span>}
                  <span>{ln.t.slice(a, z2)}</span>
                </div>
              ))}
            </Reveal>
          );
        })}
      </div>
    </Reveal>
  );
};

const FlowB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S, portrait } = useB();
  const fs = S.l;
  const arrowW = portrait ? 0 : fs * 1.3;
  const n = b.items.length;
  const boxStyle = (hot: boolean | 'deep'): React.CSSProperties => ({ border: `${S.bw}px solid ${C.line}`, boxSizing: 'border-box', borderRadius: C.radius, overflow: 'hidden',
    padding: `${S.pad * (portrait ? 0.3 : 0.6)}px ${S.pad * 0.8}px`, fontFamily: TXT, fontSize: fs, lineHeight: 1.25, fontWeight: 700,
    background: hot ? C.hotBg : C.card, color: hot ? C.hotInk : C.ink, textAlign: 'center',
    ...(hot && C !== PAL.brutal ? { borderColor: hot === 'deep' ? C.red : C.accent } : {}) });   // hot: 'deep' = the darker accent (4.5:1 on cream)
  if (portrait || b.vertical) {
    return (
      <div style={{ width: portrait ? w : w * (b.colFrac ?? 0.62), alignSelf: 'center', display: 'flex', flexDirection: 'column', alignItems: 'stretch' }}>
        {b.items.map((it: any, i: number) => (
          <React.Fragment key={i}>
            {i > 0 && <Reveal at={it.at} style={{ fontFamily: TXT, fontSize: fs * 0.9, lineHeight: 0.95, textAlign: 'center', color: C.ink }}>↓</Reveal>}
            <Reveal at={it.at} style={boxStyle(it.hot === 'deep' ? 'deep' : !!it.hot)}>{it.t.split(' ').map((word: string, k: number) => <React.Fragment key={k}>{k ? ' ' : ''}<span style={{ whiteSpace: 'nowrap' }}>{word}</span></React.Fragment>)}</Reveal>
          </React.Fragment>
        ))}
      </div>
    );
  }
  return (
    <div style={{ width: w, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
      {b.items.map((it: any, i: number) => (
        <React.Fragment key={i}>
          {i > 0 && <Reveal at={it.at} style={{ width: arrowW, flex: 'none', textAlign: 'center', fontFamily: TXT, fontSize: fs, color: C.ink }}>→</Reveal>}
          <Reveal at={it.at} style={{ ...boxStyle(it.hot === 'deep' ? 'deep' : !!it.hot), ...(b.wrap ? { flex: 1, minWidth: 0 } : { flex: 'none', whiteSpace: 'nowrap' }),
            ...(b.wrap ? { width: (w - arrowW * (n - 1)) * (it.w ?? 1) / b.items.reduce((a: number, x: any) => a + (x.w ?? 1), 0), flex: 'none' } : {}) }}>
            {it.t.split(' ').map((word: string, k: number) => <React.Fragment key={k}>{k ? ' ' : ''}<span style={{ whiteSpace: 'nowrap' }}>{word}</span></React.Fragment>)}</Reveal>
        </React.Fragment>
      ))}
    </div>
  );
};

const Mark: React.FC<{ kind: string; i: number; fs: number }> = ({ kind, i, fs }) => {
  const d = fs * 1.15;
  if (kind === 'num') {
    return <div style={{ width: d, height: d, flex: 'none', background: C.ink, color: C.bg, fontFamily: TXT, fontWeight: 700,
      fontSize: fs * 0.8, lineHeight: `${d}px`, textAlign: 'center' }}>{i + 1}</div>;
  }
  return <div style={{ width: fs * 0.55, height: fs * 0.55, flex: 'none', background: C.ink, marginTop: fs * 0.36 }} />;
};

const Label: React.FC<{ t: string; color?: string }> = ({ t, color }) => {
  const { S } = useB();
  return <div style={{ fontFamily: TXT, fontWeight: 700, fontSize: S.label, letterSpacing: '0.08em', color: color ?? C.ink,
    lineHeight: 1.2, marginBottom: S.gap * 0.45 }}>{t.toUpperCase()}</div>;
};

const ListB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S, logos } = useB();
  const fs = S.l;
  return (
    <Reveal at={b.at} style={{ width: w }}>
      {b.title && <Label t={b.title} />}
      <div style={{ display: 'flex', flexDirection: 'column', gap: S.gap * 0.55 }}>
        {b.items.map((it: any, i: number) => (
          <Reveal key={i} at={it.at} style={{ display: 'flex', gap: fs * 0.45, alignItems: it.logo ? 'center' : 'flex-start' }}>
            {b.marks !== 'none' && !it.logo && <Mark kind={b.marks ?? 'box'} i={i} fs={fs} />}
            {it.logo && logos[it.logo] && <div style={{ width: fs * 1.5, height: fs * 1.5, flex: 'none', display: 'flex',
              alignItems: 'center', justifyContent: 'center' }}><Img src={logos[it.logo]} style={{ maxWidth: '100%', maxHeight: '100%',
              filter: 'grayscale(1) contrast(1.4)' }} /></div>}
            <div style={{ fontFamily: TXT, fontSize: fs, lineHeight: 1.25, color: C.ink, minWidth: 0, overflowWrap: 'anywhere',
              fontWeight: it.bold ? 700 : 400 }}><Rich t={it.t} /></div>
          </Reveal>
        ))}
      </div>
    </Reveal>
  );
};

const CardsB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S, portrait } = useB();
  const cols = portrait ? 1 : (b.cols ?? 2);
  const cw = Math.floor((w - 2 - S.gap * (cols - 1)) / cols);   // 1 px inset: card edges stay inside title-safe
  const fs = S.l;
  return (
    <div style={{ width: w, display: 'flex', flexWrap: 'wrap', gap: S.gap, alignItems: 'stretch', padding: '0 1px', boxSizing: 'border-box' }}>
      {b.items.map((it: any, i: number) => (
        <Reveal key={i} at={it.at} style={{ width: cw, boxSizing: 'border-box', borderRadius: C.radius, overflow: 'hidden', border: `${S.bw}px solid ${C.line}`, display: 'flex', flexDirection: 'column' }}>
          <div style={{ display: 'flex', alignItems: 'stretch', borderBottom: `${S.bw}px solid ${C.line}` }}>
            <div style={{ background: C.ink, color: C.bg, fontFamily: TXT, fontWeight: 700, fontSize: fs, padding: `${S.pad * 0.4}px ${S.pad * 0.8}px`,
              display: 'flex', alignItems: 'center' }}>{it.n}</div>
            <div style={{ fontFamily: TXT, fontWeight: 700, fontSize: fs, padding: `${S.pad * 0.4}px ${S.pad * 0.8}px`, lineHeight: 1.2,
              color: C.ink }}>{it.title}</div>
          </div>
          <div style={{ padding: `${S.pad * 0.6}px ${S.pad * 0.8}px`, fontFamily: TXT, fontSize: fs, lineHeight: 1.25, color: C.ink }}>
            {it.path && <div style={{ marginBottom: S.gap * 0.3 }}><span style={{ background: C.wash, padding: '0 0.25em' }}>{it.path}</span></div>}
            <div><Rich t={it.body} /></div>
          </div>
        </Reveal>
      ))}
    </div>
  );
};

const CompareB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S, portrait } = useB();
  const sepW = portrait ? w : S.xl * 2;
  const bw = portrait ? w : (w - sepW) / 2;
  const side = (it: any) => (
    <Reveal at={it.at} style={{ width: bw, boxSizing: 'border-box', borderRadius: C.radius, overflow: 'hidden', border: `${S.bw}px solid ${C.line}` }}>
      <div style={{ background: C.headBg, color: C.headInk, fontFamily: MONO, fontSize: S.code, padding: `${S.pad * 0.35}px ${S.pad}px`,
        lineHeight: 1.3 }}><PathText t={`${it.path} says:`} /></div>
      <div style={{ padding: `${S.pad}px`, fontFamily: TXT, fontWeight: 700, fontSize: S.xl, lineHeight: 1.2, color: C.ink }}>
        <Rich t={it.value} /></div>
    </Reveal>
  );
  return (
    <div style={{ width: w, display: 'flex', flexDirection: portrait ? 'column' : 'row', alignItems: portrait ? 'stretch' : 'center' }}>
      {side(b.items[0])}
      <Reveal at={b.sepAt} style={{ width: sepW, textAlign: 'center', fontFamily: TXT, fontWeight: 700, fontSize: S.xl * 1.5,
        color: C.red, lineHeight: 1.2 }}>≠</Reveal>
      {side(b.items[1])}
    </div>
  );
};

const QuoteB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S, portrait } = useB();
  if (C !== PAL.brutal) {   // claude skin: the house quote card — terracotta mark, italic serif, small caps cite
    const fs = portrait ? 92 : 58;
    return (
      <Reveal at={b.at} style={{ width: w, textAlign: 'center', padding: portrait ? '0 10px' : '0 120px', boxSizing: 'border-box' }}>
        <div style={{ fontFamily: CLAUDE_FONT.serif, fontSize: fs * 2.6, lineHeight: 0.8, color: C.accent, height: fs * 1.4 }}>“</div>
        <div style={{ fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic', fontSize: fs, lineHeight: 1.22, color: C.ink }}>{b.t}</div>
        <div style={{ marginTop: S.gap * 1.6, fontFamily: TXT, fontWeight: 700, fontSize: S.label, letterSpacing: '0.16em',
          color: C.gray }}>{String(b.src).toUpperCase()}</div>
      </Reveal>
    );
  }
  return (
    <Reveal at={b.at} style={{ width: w, boxSizing: 'border-box', borderRadius: C.radius, overflow: 'hidden', borderLeft: `${S.bw * 4}px solid ${C.line}`, paddingLeft: S.pad * 1.6 }}>
      <div style={{ fontFamily: TXT, fontWeight: 700, fontSize: S.xl, lineHeight: 1.25, color: C.ink }}>“{b.t}”</div>
      <div style={{ marginTop: S.gap * 0.6, fontFamily: MONO, fontSize: S.code }}>
        <span style={{ background: C.wash, padding: '0 0.25em' }}>{b.src}</span></div>
    </Reveal>
  );
};

const BoxB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S } = useB();
  const inv = !!b.invert;
  return (
    <Reveal at={b.at} style={{ width: w, boxSizing: 'border-box', borderRadius: C.radius, overflow: 'hidden', border: `${S.bw}px solid ${C.line}`, background: inv ? C.ink : C.card,
      padding: `${S.pad}px ${S.pad * 1.2}px` }}>
      {b.label && <div style={{ fontFamily: TXT, fontWeight: 700, fontSize: S.label, letterSpacing: '0.08em', lineHeight: 1.2,
        color: inv ? C.bg : (b.labelColor === 'red' ? C.red : C.ink), marginBottom: S.gap * 0.45 }}>{b.label.toUpperCase()}</div>}
      {b.lines.map((ln: any, i: number) => {
        const it = typeof ln === 'string' ? { t: ln } : ln;
        return <Reveal key={i} at={it.at} style={{ fontFamily: TXT, fontSize: it.s === 'xl' ? S.xl : S.l, lineHeight: 1.25,
          fontWeight: it.bold ? 700 : 400, color: inv ? C.bg : (it.color === 'red' ? C.red : C.ink), marginTop: i ? S.gap * 0.4 : 0 }}>
          <Rich t={it.t} /></Reveal>;
      })}
    </Reveal>
  );
};

const FixB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S, portrait, logos } = useB();
  const show: number[] = b.show ?? b.items.map((_: any, i: number) => i);
  const leftW = portrait ? w : Math.round(w * (b.leftFrac ?? 0.27));
  const rightW = portrait ? w : w - leftW - S.gap;
  const fs = S.l;
  return (
    <div style={{ width: w }}>
      <Reveal at={b.at} style={{ display: 'flex', alignItems: 'center', gap: S.pad, flexWrap: 'wrap', marginBottom: S.gap }}>
        <div style={{ background: C.ink, color: C.bg, fontFamily: TXT, fontWeight: 700, fontSize: S.xl, padding: `${S.pad * 0.2}px ${S.pad * 0.7}px`,
          lineHeight: 1.15 }}>FIX {b.n}</div>
        {!b.compact && <div style={{ fontFamily: TXT, fontWeight: 700, fontSize: S.xl, lineHeight: 1.15, color: C.ink, flex: portrait ? '1 1 100%' : 'none' }}>{b.title}</div>}
      </Reveal>
      <div style={{ display: 'flex', flexDirection: portrait ? 'column' : 'row', gap: S.gap, alignItems: 'stretch' }}>
        {b.problem && <Reveal at={b.at} style={{ width: leftW, boxSizing: 'border-box', borderRadius: C.radius, overflow: 'hidden', border: `${S.bw}px solid ${C.red}`, padding: S.pad }}>
          <div style={{ fontFamily: TXT, fontWeight: 700, fontSize: S.label, letterSpacing: '0.08em', color: C.red, marginBottom: S.gap * 0.4 }}>PROBLEM</div>
          <div style={{ fontFamily: TXT, fontSize: fs, lineHeight: 1.25, color: C.ink }}><Rich t={b.problem} /></div>
        </Reveal>}
        {show.length > 0 && <div style={{ width: rightW, boxSizing: 'border-box', borderRadius: C.radius, overflow: 'hidden', border: `${S.bw}px solid ${C.line}`, padding: S.pad }}>
          {!b.noFixLabel && <div style={{ fontFamily: TXT, fontWeight: 700, fontSize: S.label, letterSpacing: '0.08em', color: C.ink, marginBottom: S.gap * 0.4 }}>
            {b.fixLabel ?? 'PROPOSED FIX'}</div>}
          <div style={{ display: 'flex', flexDirection: 'column', gap: S.gap * 0.5 }}>
            {show.map((i) => {
              const it = b.items[i];
              if (it.code) {
                return <Reveal key={i} at={it.at} style={{ border: `${S.bw}px solid ${C.line}` }}>
                  {it.path && <div style={{ background: C.headBg, color: C.headInk, fontFamily: MONO, fontSize: S.code, padding: `${S.pad * 0.3}px ${S.pad}px`,
                    lineHeight: 1.3 }}><PathText t={it.path} /></div>}
                  <CodeRows lines={it.code} w={rightW - 2 * S.pad - 2 * S.bw - 2 * S.bw} fs={S.code} />
                </Reveal>;
              }
              return <Reveal key={i} at={it.at} style={{ display: 'flex', gap: fs * 0.45, alignItems: 'flex-start' }}>
                {it.chip ? <div style={{ flex: 'none' }}><Chip tag={it.chip} size={S.tag} /></div> : <Mark kind="box" i={i} fs={fs} />}
                <div style={{ fontFamily: TXT, fontSize: fs, lineHeight: 1.25, color: C.ink, minWidth: 0 }}><Rich t={it.t} />
                  {it.logo && logos[it.logo] && <Img src={logos[it.logo]} style={{ height: fs * 1.1, verticalAlign: 'middle', marginLeft: fs * 0.3,
                    filter: 'grayscale(1)' }} />}</div>
              </Reveal>;
            })}
          </div>
        </div>}
      </div>
    </div>
  );
};

const RowB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S, portrait } = useB();
  if (portrait) return <Stack blocks={b.blocks} w={w} />;
  const ws: number[] = b.weights ?? b.blocks.map(() => 1);
  const sum = ws.reduce((a, c) => a + c, 0);
  const avail = w - S.gap * (b.blocks.length - 1);
  return (
    <div style={{ width: w, display: 'flex', gap: S.gap, alignItems: b.align ?? 'flex-start' }}>
      {b.blocks.map((c: any, i: number) => <Block key={i} b={c} w={Math.floor(avail * ws[i] / sum)} />)}
    </div>
  );
};

const LogoB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S } = useB();
  const src = b.public ? staticFile(b.public) : undefined;
  if (!src) return null;
  return <Reveal at={b.at} style={{ width: w, display: 'flex', justifyContent: b.center ? 'center' : 'flex-start' }}>
    <Img src={src} style={{ height: (b.h ?? 1) * S.xl, filter: 'grayscale(1) brightness(0)' }} /></Reveal>;
};

// A real image (data URI). `checker` draws it on a light checkerboard so transparent pixels read as transparent.
const ImgB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S, portrait } = useB();
  const side = Math.min(w, portrait ? (b.hP ?? b.h ?? 520) : (b.h ?? 420));
  const sq = Math.max(16, Math.round(side / 16));
  const checker = b.checker ? { backgroundColor: C.card, backgroundImage:
    `linear-gradient(45deg, ${C.wash} 25%, transparent 25%), linear-gradient(-45deg, ${C.wash} 25%, transparent 25%),` +
    `linear-gradient(45deg, transparent 75%, ${C.wash} 75%), linear-gradient(-45deg, transparent 75%, ${C.wash} 75%)`,
    backgroundSize: `${sq * 2}px ${sq * 2}px`, backgroundPosition: `0 0, 0 ${sq}px, ${sq}px -${sq}px, -${sq}px 0` } : { background: C.card };
  return (
    <Reveal at={b.at} style={{ width: w, display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
      {b.label && <Label t={b.label} />}
      <div style={{ width: side, height: side, border: `${S.bw}px solid ${C.line}`, borderRadius: C.radius, overflow: 'hidden',
        boxSizing: 'border-box', ...checker }}>
        <Img src={b.src} style={{ width: '100%', height: '100%', objectFit: 'contain', display: 'block' }} />
      </div>
      {b.caption && <div style={{ marginTop: S.gap * 0.5, fontFamily: MONO, fontSize: S.code, color: C.gray, textAlign: 'center',
        lineHeight: 1.25 }}><PathText t={b.caption} /></div>}
    </Reveal>
  );
};

// A markdown table, cell values verbatim. Landscape: a grid (`weights` per column, `mono` column indices).
// Portrait: one card per row — `pTitle` column as the card head, `pCols` columns below as "Head: value".
// rowAt[] reveals rows; `hot` rows take the accent band.
const LogoCell: React.FC<{ v: string; fs: number; mono?: boolean }> = ({ v, fs, mono }) => {
  const { logos } = useB();
  const m = /^@logo:([\w-]+)\s?(.*)$/.exec(v);
  if (!m) return mono   // a table cell may also wrap after '-' (long model ids)
    ? <>{v.split(/(?<=[/-])/).map((seg, j) => <React.Fragment key={j}>{j ? <wbr /> : null}{seg}</React.Fragment>)}</>
    : <Rich t={v} />;
  return <span style={{ display: 'inline-flex', alignItems: 'center', gap: fs * 0.3 }}>
    {logos[m[1]] && <Img src={logos[m[1]]} style={{ height: fs * 1.25, width: fs * 1.25, objectFit: 'contain' }} />}<span>{m[2]}</span></span>;
};

const TableB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S, portrait } = useB();
  const mono: number[] = b.mono ?? [];
  const fs = portrait ? S.l : (b.fs ?? S.code);
  const face = (i: number) => (mono.includes(i) ? MONO : TXT);
  if (portrait && !b.pGrid) {   // pGrid: keep the grid in portrait too (short cells)
    const tc: number = b.pTitle ?? 0;
    const pc: number[] = b.pCols ?? b.head.map((_: any, i: number) => i).filter((i: number) => i !== tc);
    return (
      <Reveal at={b.at} style={{ width: w, display: 'flex', flexDirection: 'column', gap: S.gap * 0.7 }}>
        {b.rows.map((r: string[], ri: number) => (
          <Reveal key={ri} at={b.rowAt?.[ri] ?? b.at} style={{ border: `${S.bw}px solid ${(b.hot ?? []).includes(ri) ? C.accent : C.line}`,
            borderRadius: C.radius, background: C.card, padding: `${S.pad * 0.6}px ${S.pad}px`, boxSizing: 'border-box' }}>
            <div style={{ fontFamily: face(tc), fontSize: mono.includes(tc) ? S.code : fs, fontWeight: 700, color: C.ink, lineHeight: 1.2,
              overflowWrap: 'anywhere' }}><LogoCell v={r[tc]} fs={fs} mono={mono.includes(tc)} /></div>
            {(b.pJoin ? [pc] : pc.map((c: number) => [c])).map((grp: number[], gi: number) => (
              <div key={gi} style={{ marginTop: S.gap * 0.3, fontFamily: TXT, fontSize: fs, lineHeight: 1.2, color: C.ink, overflowWrap: 'anywhere' }}>
                {grp.map((c: number, k: number) => <React.Fragment key={c}>{k ? <span style={{ color: C.gray }}> · </span> : null}
                  {!b.pJoin && <span style={{ color: C.gray }}><LogoCell v={b.head[c]} fs={fs} />: </span>}
                  <span style={{ fontFamily: face(c), fontSize: mono.includes(c) ? S.code : fs }}><LogoCell v={r[c]} fs={fs} mono={mono.includes(c)} /></span></React.Fragment>)}
              </div>
            ))}
          </Reveal>
        ))}
      </Reveal>
    );
  }
  const ws: number[] = b.weights ?? b.head.map(() => 1);
  const sum = ws.reduce((a, c) => a + c, 0);
  const inner = w - 2 * S.bw;
  const cell = (i: number, head: boolean, hot: boolean): React.CSSProperties => ({ width: Math.floor(inner * ws[i] / sum), flex: 'none',
    boxSizing: 'border-box', padding: `${S.pad * 0.35}px ${S.pad * 0.6}px`, fontFamily: head ? TXT : face(i), fontSize: head ? S.label : fs,
    fontWeight: head || hot ? 700 : 400, letterSpacing: head ? '0.06em' : 0, color: head ? C.gray : C.ink, lineHeight: 1.22,
    overflowWrap: 'anywhere', borderLeft: i ? `2px solid ${C.line}` : 'none' });
  return (
    <Reveal at={b.at} style={{ width: w, border: `${S.bw}px solid ${C.line}`, borderRadius: C.radius, overflow: 'hidden', background: C.card,
      boxSizing: 'border-box' }}>
      <div style={{ display: 'flex', background: C.headBg }}>
        {b.head.map((h: string, i: number) => <div key={i} style={cell(i, true, false)}>{h.startsWith('@logo:') ? <LogoCell v={h} fs={S.label} /> : h.toUpperCase()}</div>)}</div>
      {b.rows.map((r: string[], ri: number) => {
        const hot = (b.hot ?? []).includes(ri);
        return <Reveal key={ri} at={b.rowAt?.[ri] ?? b.at} style={{ display: 'flex', borderTop: `2px solid ${C.line}`, background: hot ? C.hotBg : 'transparent' }}>
          {r.map((v: string, i: number) => <div key={i} style={cell(i, false, hot)}><LogoCell v={v} fs={fs} mono={mono.includes(i)} /></div>)}</Reveal>;
      })}
    </Reveal>
  );
};

// Big serif numbers, each with a label under it; landscape side by side, portrait stacked.
const StatsB: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  const { S, portrait } = useB();
  const n = b.items.length;
  const cw = portrait ? w : Math.floor((w - S.gap * (n - 1)) / n);
  return (
    <div style={{ width: w, display: 'flex', flexDirection: portrait ? 'column' : 'row', gap: portrait ? S.gap * 1.4 : S.gap }}>
      {b.items.map((it: any, i: number) => (
        <Reveal key={i} at={it.at} style={{ width: cw, boxSizing: 'border-box', border: `${S.bw}px solid ${C.line}`, borderRadius: C.radius,
          background: C.card, padding: `${S.pad * (portrait ? 0.7 : 1.2)}px ${S.pad}px`, textAlign: portrait ? 'left' : 'center',
          display: 'flex', flexDirection: portrait ? 'row' : 'column', alignItems: portrait ? 'center' : 'stretch', gap: portrait ? S.pad : 0 }}>
          <div style={{ fontFamily: CLAUDE_FONT.serif, fontSize: portrait ? 150 : 150, lineHeight: 1, color: C.ink, flex: 'none',
            minWidth: portrait ? 230 : 0 }}>{it.n}</div>
          <div style={{ fontFamily: TXT, fontSize: S.l, lineHeight: 1.22, color: C.ink, marginTop: portrait ? 0 : S.gap * 0.6 }}><Rich t={it.label} /></div>
        </Reveal>
      ))}
    </div>
  );
};

const Block: React.FC<{ b: any; w: number }> = ({ b, w }) => {
  switch (b.k) {
    case 'table': return <TableB b={b} w={w} />;
    case 'stats': return <StatsB b={b} w={w} />;
    case 'img': return <ImgB b={b} w={w} />;
    case 'text': return <TextB b={b} w={w} />;
    case 'code': return <CodeB b={b} w={w} />;
    case 'term': return <TermB b={b} w={w} />;
    case 'flow': return <FlowB b={b} w={w} />;
    case 'list': return <ListB b={b} w={w} />;
    case 'cards': return <CardsB b={b} w={w} />;
    case 'compare': return <CompareB b={b} w={w} />;
    case 'quote': return <QuoteB b={b} w={w} />;
    case 'box': return <BoxB b={b} w={w} />;
    case 'fix': return <FixB b={b} w={w} />;
    case 'row': return <RowB b={b} w={w} />;
    case 'logo': return <LogoB b={b} w={w} />;
    case 'space': return <div style={{ height: b.h ?? 40 }} />;
    default: return null;
  }
};

const Stack: React.FC<{ blocks: any[]; w: number }> = ({ blocks, w }) => {
  const { S } = useB();
  return <div style={{ display: 'flex', flexDirection: 'column', gap: S.gap, width: w }}>
    {blocks.map((b, i) => <Block key={i} b={b} w={w} />)}
  </div>;
};

// ── the board ───────────────────────────────────────────────────────────────

export const walkerBoardSchema = z.object({
  skin: z.enum(['brutal', 'claude']).default('brutal'),
  tag: z.string().default('OBSERVED'),
  eyebrow: z.string().default(''),
  eyebrowP: z.string().optional(),
  heading: z.string().default(''),
  headingP: z.string().optional(),
  spark: z.string().default(''),
  sparkP: z.string().optional(),
  bug: z.string().optional(),        // public/ path of the channel mark (lower-right corner bug)
  bugText: z.string().optional(),    // or the channel handle as a serif wordmark in the same corner (e.g. @HumanitariansAI)
  footer: z.string().default(''),
  footerP: z.string().optional(),
  footerMono: z.boolean().default(false),   // a file:line source footer, in mono and its own case
  center: z.boolean().default(false),
  pages: z.array(z.any()).default([]),
  pagesP: z.array(z.any()).optional(),
  cues: z.array(z.number()).default([]),
  logos: z.record(z.string(), z.string()).default({}),
  durationSeconds: z.number().optional(),
});

export const WalkerBoard: React.FC<z.infer<typeof walkerBoardSchema>> = (props) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const portrait = height > width;
  const claude = props.skin === 'claude';
  C = claude ? PAL.claude : PAL.brutal;
  TXT = claude ? CLAUDE_FONT.ui : MONO;
  HEAD = claude ? CLAUDE_FONT.serif : MONO;
  const SS = claude ? SZC : SZB;
  const S = portrait ? SS.P : SS.L;
  const t = frame / fps;
  const pages = (portrait && props.pagesP) ? props.pagesP : props.pages;
  let cur = 0;
  pages.forEach((p: any, i: number) => { if (cueTime(props.cues, p.at) <= t + 1e-6) cur = i; });
  const page = pages[cur] ?? { blocks: [] };
  const heading = portrait ? (props.headingP ?? props.heading) : props.heading;
  const ctx = { t, fps, frame, cues: props.cues, S, portrait, logos: props.logos };
  const centered = props.center || page.center;
  // estimate the heading's wrapped line count and start the content below it
  const headW = portrait || claude ? S.cw : S.cw - 340;
  const headLines = (() => {
    if (!heading) return 0;
    const cols = Math.floor(headW / (S.heading * (claude ? S.headAdv : ADV + 0.02)));
    let lines = 1, used = 0;
    for (const word of heading.split(' ')) {
      const need = used ? used + 1 + word.length : word.length;
      if (need > cols) { lines++; used = word.length; } else used = need;
    }
    return lines;
  })();
  const ruleH = C.headRule ? S.bw * 2 + (portrait ? 26 : 16) : 0;
  const contentTop = portrait || claude
    ? S.headTop + headLines * S.heading * 1.12 + ruleH + (portrait ? 40 : 30)
    : S.content;
  const sparkFs = portrait ? 92 : 54;
  const eyebrow = portrait ? (props.eyebrowP ?? props.eyebrow) : props.eyebrow;
  const spark = portrait ? (props.sparkP ?? props.spark) : props.spark;
  const textBug = !props.bug && !!props.bugText;   // portrait: the handle takes the top row, the tag drops to the eyebrow row
  const bugIn = interpolate(frame, [0, 12], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return (
    <Ctx.Provider value={ctx}>
      <AbsoluteFill style={{ background: C.bg }}>
        <div style={{ position: 'absolute', right: S.x0, top: portrait ? (textBug ? S.top + 86 : S.top - 4) : S.top - 8 }}>
          <Chip tag={props.tag} size={S.tag} />
        </div>
        {eyebrow && <div style={{ position: 'absolute', left: S.x0, width: S.cw, textAlign: portrait ? 'left' : 'center',
          top: portrait ? S.top + 100 : S.top - 4, fontFamily: TXT, fontWeight: 700, fontSize: S.label, letterSpacing: '0.16em',
          color: C.gray, lineHeight: 1.2 }}>{eyebrow.toUpperCase()}</div>}
        {heading && <div style={{ position: 'absolute', left: S.x0, top: S.headTop,
          width: headW, fontFamily: HEAD, fontWeight: 700, fontSize: S.heading, lineHeight: claude ? 1.08 : 1.15, color: C.ink,
          letterSpacing: claude ? 0 : '0.02em' }}>
          {heading}
          {C.headRule && <div style={{ marginTop: portrait ? 26 : 16, height: S.bw * 2, width: S.cw, background: C.ink }} />}
        </div>}
        <div key={cur} style={{ position: 'absolute', left: S.x0, width: S.cw,
          top: centered && !heading ? 0 : (heading ? contentTop : S.top + 60),
          bottom: centered && !heading ? (portrait ? 1920 - 1651 : 1080 - 1026) : (portrait ? 1920 - S.bottom : 1080 - S.bottom),
          display: 'flex', flexDirection: 'column', justifyContent: centered ? 'center' : 'flex-start' }}>
          <Stack blocks={page.blocks ?? []} w={S.cw} />
        </div>
        {spark && <div style={{ position: 'absolute', left: S.x0, right: portrait ? S.x0 : 420,
          top: portrait ? 1651 - sparkFs * 1.3 : 1026 - sparkFs * 1.25, fontFamily: CLAUDE_FONT.serif, fontStyle: 'italic',
          fontSize: sparkFs, lineHeight: 1.1, color: C.ink, whiteSpace: 'nowrap' }}>
          <span style={{ color: C.accent, fontStyle: 'normal', marginRight: sparkFs * 0.3 }}>✻</span>{spark}</div>}
        {props.bug && <Img src={staticFile(props.bug)} style={{ position: 'absolute', opacity: 0.45 * bugIn,
          ...(portrait ? { left: S.x0, top: S.top + 2, height: 54 } : { right: S.x0, bottom: 1080 - 1026 + 14, height: 34 }) }} />}
        {!props.bug && props.bugText && <div style={{ position: 'absolute', opacity: bugIn, fontFamily: CLAUDE_FONT.serif, color: C.ink,
          lineHeight: 1, whiteSpace: 'nowrap',
          ...(portrait ? { left: S.x0, top: S.top - 20, fontSize: 86 } : { right: S.x0, bottom: 1080 - 1026 + 8, fontSize: 36 }) }}>{props.bugText}</div>}
        {(portrait ? (props.footerP ?? props.footer) : props.footer) && (props.footerMono
          ? <div style={{ position: 'absolute', left: S.x0, width: portrait ? S.cw : S.cw - 470, top: portrait ? S.bottom + 12 : S.bottom + 14,
              fontFamily: MONO, fontSize: portrait ? 68 : 38, lineHeight: 1.15, color: C.gray }}>
              <PathText t={portrait ? (props.footerP ?? props.footer) : props.footer} /></div>
          : <div style={{ position: 'absolute', left: S.x0, top: portrait ? S.bottom + 12 : S.bottom + 14,
          fontFamily: TXT, fontWeight: 700, fontSize: S.label * 0.95, letterSpacing: '0.08em', color: C.gray }}>{(portrait ? (props.footerP ?? props.footer) : props.footer).toUpperCase()}</div>)}
      </AbsoluteFill>
    </Ctx.Provider>
  );
};
