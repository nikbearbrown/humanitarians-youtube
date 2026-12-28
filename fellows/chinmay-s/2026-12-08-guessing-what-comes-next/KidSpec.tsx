import React from 'react';
import { useCurrentFrame } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';
import { useRise, Eyebrow, Page } from './IndexedOrInvisible';
import { Robo } from './KidEval';
import { Grader } from './EvalCartoon';

/**
 * KidSpec — the kid-friendly cut of "guessing what comes next".
 *
 * Subject: a from-scratch speculative decoding notebook. A small draft model
 * guesses the next few tokens; the big target model checks all of them in ONE
 * forward pass; an accept/reject test plus a leftover distribution makes the
 * output provably identical to what the target would have written alone.
 * This reel TEACHES.
 *
 * The spine is the exactness claim and its proof. The notebook stress-tests
 * the algorithm with a DELIBERATELY BAD guesser whose own writing is visibly
 * different from the target's — and shows that used as a guesser inside the
 * trick, its output is as close to the target as two honest batches of the
 * target's own writing are to each other. A bad guesser costs speed, never
 * correctness.
 *
 * Claude palette only: cream, warm ink, one terracotta.
 */

const U = CLAUDE_FONT.ui;
const M = CLAUDE_FONT.mono;
const S = CLAUDE_FONT.serif;

const Stage: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg viewBox="0 0 1920 1080" width={1920} height={1080}
    style={{ position: 'absolute', left: 0, top: 0, pointerEvents: 'none' }}>
    {children}
  </svg>
);

/** One word in a sentence being built, with a verdict mark. */
const Word: React.FC<{
  x: number; y: number; text: string; mark?: 'ok' | 'no' | 'new' | null; t?: number;
}> = ({ x, y, text, mark, t = 1 }) => {
  const on = mark === 'ok' || mark === 'new';
  return (
    <div style={{
      position: 'absolute', left: x, top: y, opacity: t,
      transform: `translateY(${(1 - t) * 8}px)`,
    }}>
      <div style={{
        background: mark === 'no' ? CLAUDE.PILL : on ? '#FBEEE8' : CLAUDE.CARD,
        border: `2px solid ${mark === 'no' ? CLAUDE.BORDER : on ? CLAUDE.SPARK : CLAUDE.BORDER}`,
        borderRadius: 9, padding: '14px 20px',
        fontFamily: M, fontSize: 30,
        color: mark === 'no' ? CLAUDE.GHOST : CLAUDE.INK,
        textDecoration: mark === 'no' ? 'line-through' : 'none',
      }}>{text}</div>
      {mark ? (
        <div style={{
          textAlign: 'center', marginTop: 7, fontFamily: U, fontSize: 24,
          color: mark === 'no' ? CLAUDE.GHOST : CLAUDE.SEND,
        }}>{mark === 'no' ? '✕' : mark === 'new' ? '✦' : '✓'}</div>
      ) : null}
    </div>
  );
};

// ── 1. KidOneWordAtATime — why it is slow ──────────────────────────────────

export const kidOneWordAtATimeSchema = z.object({
  sentence: z.array(z.string()).default([]),
  trips: z.string().default('16'),
});
export type KidOneWordAtATimeProps = z.infer<typeof kidOneWordAtATimeSchema>;

export const KidOneWordAtATime: React.FC<KidOneWordAtATimeProps> = ({ sentence, trips }) => {
  const frame = useCurrentFrame();
  const punch = useRise(330);
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="one word, then stop, then start again" />
      </div>
      <Stage>
        <Grader x={250} y={300} scale={1.05} mood="neutral" />
      </Stage>
      <div style={{ position: 'absolute', left: 470, top: 268 }}>
        {sentence.slice(0, 8).map((w, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(15 + i * 34);
          return (
            <div key={`${w}-${i}`} style={{
              position: 'absolute', left: (i % 4) * 230, top: Math.floor(i / 4) * 112,
              opacity: t, transform: `translateY(${(1 - t) * 10}px)`,
            }}>
              <div style={{
                background: CLAUDE.CARD, border: `2px solid ${CLAUDE.BORDER}`,
                borderRadius: 9, padding: '14px 22px', fontFamily: M, fontSize: 31, color: CLAUDE.INK,
              }}>{w}</div>
              <div style={{
                fontFamily: U, fontSize: 18, color: CLAUDE.GHOST, marginTop: 6, textAlign: 'center',
              }}>trip {i + 1}</div>
            </div>
          );
        })}
      </div>
      <div style={{ position: 'absolute', left: 150, right: 130, top: 598, opacity: punch }}>
        <div style={{ fontFamily: S, fontSize: 46, lineHeight: 1.26, color: CLAUDE.INK }}>
          Every single word means fetching everything it knows, all over again.
        </div>
        <div style={{ display: 'flex', alignItems: 'baseline', gap: 20, marginTop: 34 }}>
          <span style={{ fontFamily: M, fontSize: 70, color: CLAUDE.SPARK }}>{trips}</span>
          <span style={{ fontFamily: U, fontSize: 27, color: CLAUDE.INK_SOFT }}>
            words in this review means {trips} separate trips to the library
          </span>
        </div>
      </div>
      <Stage>
        <Robo x={1640} y={300} scale={0.74} frame={frame} />
      </Stage>
    </Page>
  );
};

// ── 2. KidGuessAndCheck — the whole trick in one round ─────────────────────

export const kidGuessAndCheckSchema = z.object({
  guesses: z.array(z.string()).default([]),
  nOk: z.number().default(3),
  extra: z.string().default('was'),
  extraKind: z.string().default('fix'),
  kept: z.string().default('4'),
});
export type KidGuessAndCheckProps = z.infer<typeof kidGuessAndCheckSchema>;

export const KidGuessAndCheck: React.FC<KidGuessAndCheckProps> = ({
  guesses, nOk, extra, extraKind, kept,
}) => {
  const frame = useCurrentFrame();
  const guessT = useRise(10);
  const checkT = useRise(230);
  const punch = useRise(540);
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="the small one guesses, the big one checks them all at once" />
      </div>

      <div style={{ position: 'absolute', left: 150, top: 182, opacity: guessT }}>
        <div style={{ fontFamily: U, fontSize: 21, letterSpacing: 2.6, color: CLAUDE.INK_SOFT }}>
          THE FAST GUESSER
        </div>
        <div style={{ fontFamily: U, fontSize: 22, color: CLAUDE.GHOST, marginTop: 7 }}>
          small, cheap, often right
        </div>
      </div>
      <div style={{ position: 'absolute', left: 560, top: 172 }}>
        {guesses.map((g, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(20 + i * 26);
          return <Word key={`g${i}`} x={i * 205} y={0} text={g} t={t} />;
        })}
      </div>

      <div style={{ position: 'absolute', left: 150, top: 452, opacity: checkT }}>
        <div style={{ fontFamily: U, fontSize: 21, letterSpacing: 2.6, color: CLAUDE.SEND }}>
          THE BIG ONE CHECKS
        </div>
        <div style={{ fontFamily: U, fontSize: 22, color: CLAUDE.GHOST, marginTop: 7 }}>
          one trip, all the guesses
        </div>
      </div>
      <div style={{ position: 'absolute', left: 560, top: 442 }}>
        {guesses.map((g, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(240 + i * 45);
          return (
            <Word key={`c${i}`} x={i * 205} y={0} text={g}
              mark={i < nOk ? 'ok' : 'no'} t={t} />
          );
        })}
        <Word x={guesses.length * 205} y={0} text={extra} mark="new"
          t={useRise(240 + guesses.length * 45 + 30)} />
      </div>

      <div style={{ position: 'absolute', left: 150, right: 130, top: 724, opacity: punch }}>
        <div style={{ fontFamily: S, fontSize: 46, lineHeight: 1.26, color: CLAUDE.INK }}>
          {extraKind === 'fix'
            ? `${nOk} kept, ${guesses.length - nOk} thrown away — and the big one writes “${extra}” itself.`
            : `Every guess kept, and one free word on top: “${extra}”.`}
        </div>
        <div style={{ display: 'flex', alignItems: 'baseline', gap: 18, marginTop: 28 }}>
          <span style={{ fontFamily: M, fontSize: 62, color: CLAUDE.SPARK }}>{kept}</span>
          <span style={{ fontFamily: U, fontSize: 27, color: CLAUDE.INK_SOFT }}>
            words from one trip to the library, instead of one
          </span>
        </div>
      </div>
      <Stage>
        <Robo x={1770} y={176} scale={0.44} happy frame={frame} />
        <Grader x={1770} y={452} scale={0.44} mood="neutral" />
      </Stage>
    </Page>
  );
};

// ── 3. KidLeftoverJar — the rule that keeps it exact ───────────────────────

export const kidLeftoverJarSchema = z.object({
  word: z.string().default('.'),
  qPct: z.number().default(0.74),
  pPct: z.number().default(0.21),
});
export type KidLeftoverJarProps = z.infer<typeof kidLeftoverJarSchema>;

export const KidLeftoverJar: React.FC<KidLeftoverJarProps> = ({ word, qPct, pPct }) => {
  const a = useRise(15);
  const b = useRise(150);
  const c = useRise(300);
  const punch = useRise(470);
  const jar = (x: number, label: string, who: string, pct: number, t: number, accent: boolean) => (
    <div style={{ position: 'absolute', left: x, top: 196, width: 430, opacity: t }}>
      <div style={{ fontFamily: U, fontSize: 20, letterSpacing: 2.4, color: accent ? CLAUDE.SEND : CLAUDE.INK_SOFT }}>
        {label}
      </div>
      <div style={{ fontFamily: U, fontSize: 21, color: CLAUDE.GHOST, marginTop: 6, marginBottom: 18 }}>
        {who}
      </div>
      <div style={{
        height: 280, width: 230, border: `3px solid ${accent ? CLAUDE.SPARK : CLAUDE.BORDER}`,
        borderRadius: 14, position: 'relative', overflow: 'hidden', background: CLAUDE.PILL,
      }}>
        <div style={{
          position: 'absolute', left: 0, right: 0, bottom: 0,
          height: `${pct * 100 * t}%`, background: accent ? CLAUDE.SPARK : CLAUDE.GHOST,
        }} />
      </div>
      <div style={{ fontFamily: U, fontSize: 21, color: CLAUDE.GHOST, marginTop: 16 }}>
        how sure it was
      </div>
    </div>
  );
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="how sure was each of them about this word?" />
      </div>
      <div style={{
        position: 'absolute', right: 96, top: 78, fontFamily: U, fontSize: 18,
        letterSpacing: 1.6, color: CLAUDE.GHOST,
      }}>
        DRAWN TO EXPLAIN THE RULE — NOT MEASURED VALUES
      </div>
      <div style={{
        position: 'absolute', left: 150, top: 120, fontFamily: M, fontSize: 28, color: CLAUDE.GHOST,
      }}>
        the guess: <span style={{ color: CLAUDE.INK }}>&ldquo;{word}&rdquo;</span>
      </div>
      {jar(150, 'THE GUESSER WAS THIS SURE', 'so it offered the word', qPct, a, false)}
      {jar(640, 'THE BIG ONE IS ONLY THIS SURE', 'so it was over-confident', pPct, b, true)}

      <div style={{ position: 'absolute', left: 1160, top: 196, width: 620, opacity: c }}>
        <div style={{ fontFamily: U, fontSize: 20, letterSpacing: 2.4, color: CLAUDE.INK_SOFT }}>
          THE RULE
        </div>
        <div style={{ fontFamily: S, fontSize: 38, lineHeight: 1.3, color: CLAUDE.INK, marginTop: 18 }}>
          Keep the guess as often as the big one would have said it anyway. Throw it away the rest of the time.
        </div>
        <div style={{
          marginTop: 30, background: CLAUDE.CARD, border: `2px solid ${CLAUDE.SPARK}`,
          borderRadius: 12, padding: '22px 26px',
        }}>
          <div style={{ fontFamily: U, fontSize: 20, letterSpacing: 2, color: CLAUDE.SEND, marginBottom: 10 }}>
            AND WHEN IT IS THROWN AWAY
          </div>
          <div style={{ fontFamily: U, fontSize: 27, lineHeight: 1.4, color: CLAUDE.INK }}>
            pick the next word only from what the big one wanted and the guesser did not offer
          </div>
        </div>
      </div>

      <div style={{ position: 'absolute', left: 150, right: 130, bottom: 72, opacity: punch }}>
        <div style={{ fontFamily: S, fontSize: 44, lineHeight: 1.24, color: CLAUDE.INK }}>
          Those two halves add up to exactly what the big one would have written alone.
        </div>
        <div style={{ fontFamily: U, fontSize: 25, color: CLAUDE.GHOST, marginTop: 12 }}>
          not nearly the same &mdash; the same
        </div>
      </div>
    </Page>
  );
};

// ── 4. KidBadGuesserProof — the stress test ────────────────────────────────

export const kidBadGuesserProofSchema = z.object({
  rows: z.array(z.object({
    label: z.string(), words: z.string(), wordsN: z.number(),
    length: z.string(), first: z.string(), hero: z.boolean(), floor: z.boolean(),
    delay: z.number(),
  })).default([]),
});
export type KidBadGuesserProofProps = z.infer<typeof kidBadGuesserProofSchema>;

export const KidBadGuesserProof: React.FC<KidBadGuesserProofProps> = ({ rows }) => {
  const punch = useRise(600);
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="how far from the big one's own writing?" />
      </div>
      <div style={{ position: 'absolute', left: 140, right: 130, top: 210 }}>
        <div style={{ display: 'flex', gap: 26, marginBottom: 20, paddingLeft: 520 }}>
          <span style={{ flex: 1, fontFamily: U, fontSize: 19, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            WHICH WORDS IT USES
          </span>
          <span style={{ width: 160, fontFamily: U, fontSize: 19, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            HOW LONG
          </span>
          <span style={{ width: 170, fontFamily: U, fontSize: 19, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            HOW IT STARTS
          </span>
        </div>
        {rows.map((row, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(row.delay);
          const accent = row.hero || row.floor;
          return (
            <div key={row.label} style={{
              display: 'flex', alignItems: 'center', gap: 26, marginBottom: 26, opacity: t,
              background: row.hero ? '#FBEEE8' : 'transparent',
              borderRadius: 10, padding: '16px 16px', marginLeft: -16,
            }}>
              <span style={{ width: 504, fontFamily: U, fontSize: 25, color: CLAUDE.INK }}>
                {row.label}
              </span>
              <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 16 }}>
                <div style={{ flex: 1, height: 38, background: CLAUDE.PILL, borderRadius: 7, overflow: 'hidden' }}>
                  <div style={{
                    width: `${Math.min(1, row.wordsN / 0.2) * 100 * t}%`, height: '100%',
                    background: accent ? CLAUDE.GHOST : CLAUDE.SPARK,
                  }} />
                </div>
                <span style={{ width: 86, fontFamily: M, fontSize: 27, color: CLAUDE.INK }}>{row.words}</span>
              </div>
              <span style={{ width: 160, fontFamily: M, fontSize: 27, color: CLAUDE.INK_SOFT }}>{row.length}</span>
              <span style={{ width: 170, fontFamily: M, fontSize: 27, color: CLAUDE.INK_SOFT }}>{row.first}</span>
            </div>
          );
        })}
      </div>
      <div style={{ position: 'absolute', left: 140, right: 130, bottom: 80, opacity: punch }}>
        <div style={{ fontFamily: S, fontSize: 44, lineHeight: 1.24, color: CLAUDE.INK }}>
          A terrible guesser makes it slower. It never makes it different.
        </div>
        <div style={{ fontFamily: U, fontSize: 24, color: CLAUDE.GHOST, marginTop: 12 }}>
          smaller numbers mean closer to the big one&rsquo;s own writing
        </div>
      </div>
    </Page>
  );
};

// ── 5. KidSpeedBoard — words per trip, by guesser ──────────────────────────

export const kidSpeedBoardSchema = z.object({
  ks: z.array(z.number()).default([]),
  series: z.array(z.object({
    label: z.string(), alpha: z.string(), vals: z.array(z.number()), hero: z.boolean(),
  })).default([]),
  maxVal: z.number().default(6),
});
export type KidSpeedBoardProps = z.infer<typeof kidSpeedBoardSchema>;

export const KidSpeedBoard: React.FC<KidSpeedBoardProps> = ({ ks, series, maxVal }) => {
  const punch = useRise(430);
  const W = 1180, H = 430, L = 300, T = 212;
  const xOf = (i: number) => L + (i / Math.max(1, ks.length - 1)) * W;
  const yOf = (v: number) => T + H - (v / maxVal) * H;
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="how many words come back from one trip" />
      </div>
      <Stage>
        <line x1={L} y1={T + H} x2={L + W} y2={T + H} stroke={CLAUDE.BORDER} strokeWidth={2} />
        <line x1={L} y1={T} x2={L} y2={T + H} stroke={CLAUDE.BORDER} strokeWidth={2} />
        {[2, 4, 6].filter((v) => v <= maxVal).map((v) => (
          <g key={v}>
            <line x1={L} y1={yOf(v)} x2={L + W} y2={yOf(v)} stroke={CLAUDE.BORDER} strokeWidth={1} strokeDasharray="5 7" />
            <text x={L - 22} y={yOf(v) + 9} textAnchor="end" fontFamily={M} fontSize={25} fill={CLAUDE.GHOST}>{v}</text>
          </g>
        ))}
        {ks.map((k, i) => (
          <text key={k} x={xOf(i)} y={T + H + 44} textAnchor="middle" fontFamily={M} fontSize={25} fill={CLAUDE.GHOST}>
            {k}
          </text>
        ))}
        {series.map((s) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(s.hero ? 20 : 230);
          const col = s.hero ? CLAUDE.SPARK : CLAUDE.GHOST;
          const pts = s.vals.map((v, i) => `${xOf(i)},${yOf(v * t)}`).join(' ');
          return (
            <g key={s.label} opacity={t}>
              <polyline points={pts} fill="none" stroke={col} strokeWidth={s.hero ? 5 : 3} strokeLinejoin="round" />
              {s.vals.map((v, i) => (
                <circle key={i} cx={xOf(i)} cy={yOf(v * t)} r={s.hero ? 9 : 6} fill={col} />
              ))}
              <text x={xOf(s.vals.length - 1) + 22} y={yOf(s.vals[s.vals.length - 1] * t) + 9}
                fontFamily={U} fontSize={25} fill={col}>
                {s.label}
              </text>
            </g>
          );
        })}
      </Stage>
      <div style={{ position: 'absolute', left: L, top: T + H + 72, fontFamily: U, fontSize: 21, color: CLAUDE.GHOST }}>
        guesses made per round
      </div>
      <div style={{ position: 'absolute', left: 96, top: T + 10, width: 180 }}>
        {series.map((s, i) => (
          <div key={s.label} style={{ marginBottom: 28 }}>
            <div style={{ fontFamily: M, fontSize: 34, color: s.hero ? CLAUDE.SPARK : CLAUDE.GHOST }}>{s.alpha}</div>
            <div style={{ fontFamily: U, fontSize: 18, color: CLAUDE.GHOST }}>of guesses kept</div>
          </div>
        ))}
      </div>
      <div style={{ position: 'absolute', left: 140, right: 130, bottom: 72, opacity: punch }}>
        <div style={{ fontFamily: S, fontSize: 44, lineHeight: 1.24, color: CLAUDE.INK }}>
          A better guesser is worth far more than more guesses.
        </div>
        <div style={{ fontFamily: U, fontSize: 24, color: CLAUDE.GHOST, marginTop: 12 }}>
          one wrong guess throws away every guess behind it
        </div>
      </div>
    </Page>
  );
};
