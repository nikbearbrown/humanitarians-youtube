import React from 'react';
import { useCurrentFrame, interpolate } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';
import { useRise, useGlide, useCycle, useStagger, useSpreadDelay, Eyebrow, Page } from './IndexedOrInvisible';
import { Robo } from './KidEval';

/**
 * KidSSM — the kid-friendly cut of "a memory that never grows".
 *
 * Subject: a from-scratch state space model notebook. A linear time-invariant
 * SSM (S4-style), a selective SSM (Mamba-style) and a one-layer attention
 * model, all written in NumPy and raced on the selective-copying task. This
 * reel TEACHES.
 *
 * The spine is that a fixed-size memory only works if the model is allowed to
 * CHOOSE what goes into it:
 *   - The LTI model treats every token identically and plateaus at 58.4% of
 *     sequences, even though it has the same state size.
 *   - The selective model reaches 98.7%, and the gate it learned is visible:
 *     average step size 0.503 on data tokens against 0.056 on blanks, about
 *     nine times smaller. Nobody programmed that; it came from the loss.
 *   - Attention gets 87.0% by not compressing at all, and the reel says
 *     plainly that the one-layer, one-head baseline is why it trails here,
 *     rather than letting the chart imply SSMs beat Transformers in general.
 * The payoff is the memory curve: at a million tokens the KV cache is
 * 15,625 MB per layer against a 0.25 MB state.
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

const Punch: React.FC<{ t: number; children: React.ReactNode }> = ({ t, children }) => (
  <div style={{
    position: 'absolute', left: 96, right: 96, bottom: 72,
    fontFamily: S, fontSize: 40, lineHeight: 1.3, color: CLAUDE.INK,
    opacity: t, transform: `translateY(${(1 - t) * 12}px)`,
  }}>{children}</div>
);

/** One token in the strip: a blank, a data token or the marker. */
const Tok: React.FC<{
  x: number; y: number; label: string; kind: 'blank' | 'data' | 'mark';
  t?: number; dimmed?: boolean;
}> = ({ x, y, label, kind, t = 1, dimmed }) => {
  const bg = kind === 'data' ? '#FBEEE8' : kind === 'mark' ? CLAUDE.PILL : CLAUDE.PAGE;
  const bd = kind === 'data' ? CLAUDE.SPARK : CLAUDE.BORDER;
  return (
    <div style={{
      position: 'absolute', left: x, top: y, width: 58, height: 58,
      background: bg, border: `2px solid ${bd}`, borderRadius: 8,
      display: 'flex', alignItems: 'center', justifyContent: 'center',
      fontFamily: M, fontSize: 26,
      color: kind === 'data' ? CLAUDE.SEND : CLAUDE.GHOST,
      opacity: t * (dimmed ? 0.3 : 1),
      transform: `translateY(${(1 - t) * 10}px)`,
    }}>{label}</div>
  );
};

// ── 1. KidOneSuitcase — fixed memory vs a growing pile ─────────────────────

export const kidOneSuitcaseSchema = z.object({
  eyebrow: z.string().default('TWO WAYS TO REMEMBER'),
  beatSeconds: z.number().optional(),
});

export const KidOneSuitcase: React.FC<z.infer<typeof kidOneSuitcaseSchema>> =
  ({ eyebrow }) => {

    const frame = useCurrentFrame();
    const base = useRise(16);
    const pile = useGlide(0.14, 0.58);      // the pile keeps piling up while the voice talks
    const fixed = useGlide(0.60, 0.80);
    const punch = useGlide(0.88, 0.96);

    const n = Math.round(14 * pile);
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <Stage>
          <line x1={960} y1={210} x2={960} y2={800} stroke={CLAUDE.BORDER} strokeWidth={2} opacity={base} />
          <text x={480} y={270} textAnchor="middle" fontFamily={U} fontSize={28}
            fill={CLAUDE.INK_SOFT} opacity={base}>keep every page you have read</text>
          {Array.from({ length: n }, (_, i) => (
            <rect key={i} x={300 + (i % 7) * 52} y={700 - Math.floor(i / 7) * 46}
              width={44} height={38} rx={4} fill={CLAUDE.PILL}
              stroke={CLAUDE.BORDER} strokeWidth={1.6} />
          ))}
          <text x={1440} y={270} textAnchor="middle" fontFamily={U} fontSize={28}
            fill={CLAUDE.INK_SOFT} opacity={base}>one box, and it never gets bigger</text>
          <rect x={1320} y={560} width={240} height={150} rx={12}
            fill="none" stroke={CLAUDE.SPARK} strokeWidth={4} opacity={fixed} />
          {fixed > 0.3 && Array.from({ length: 4 }, (_, i) => (
            <rect key={i} x={1346 + i * 54} y={600} width={40} height={70} rx={5}
              fill={CLAUDE.SPARK} opacity={fixed * 0.85} />
          ))}
        </Stage>
        <div style={{
          position: 'absolute', left: 260, top: 760, width: 440, textAlign: 'center',
          fontFamily: U, fontSize: 25, color: CLAUDE.INK_SOFT, opacity: pile,
        }}>
          the longer it reads, the more it has to carry
        </div>
        <div style={{
          position: 'absolute', left: 1220, top: 760, width: 440, textAlign: 'center',
          fontFamily: U, fontSize: 25, color: CLAUDE.SEND, opacity: fixed,
        }}>
          the same box after a page or a million
        </div>
        <Punch t={punch}>
          A box that never grows is cheap. The whole problem is what you let into it.
        </Punch>
        <Robo x={1760} y={940} scale={0.6} frame={frame} />
      </Page>
    );
  };

// ── 2. KidCopyTask — the selective copying task ────────────────────────────

export const kidCopyTaskSchema = z.object({
  eyebrow: z.string().default('THE GAME'),
  strip: z.array(z.string()),
  answer: z.array(z.string()),
  beatSeconds: z.number().optional(),
});

export const KidCopyTask: React.FC<z.infer<typeof kidCopyTaskSchema>> =
  ({ eyebrow, strip, answer }) => {
    const ansT = useGlide(0.44, 0.54);
    const punch = useGlide(0.86, 0.95);
    const X0 = 180, Y = 420;
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        {strip.map((s, i) => {
          const t = useStagger(i, strip.length, 0.04, 0.40);
          const kind = s === '_' ? 'blank' : s === '|' ? 'mark' : 'data';
          return <Tok key={i} x={X0 + i * 70} y={Y} label={s} kind={kind as any} t={t} />;
        })}
        <div style={{
          position: 'absolute', left: X0, top: Y - 70, fontFamily: U, fontSize: 24,
          color: CLAUDE.GHOST,
        }}>what it reads</div>
        <div style={{
          position: 'absolute', left: X0, top: Y + 130, fontFamily: U, fontSize: 24,
          color: CLAUDE.GHOST, opacity: ansT,
        }}>what it must say back, in order</div>
        {answer.map((s, i) => {
          const t = useStagger(i, answer.length, 0.50, 0.84);
          return <Tok key={i} x={X0 + i * 70} y={Y + 180} label={s} kind="data" t={Math.min(t, ansT)} />;
        })}
        <Punch t={punch}>
          The four that matter move every time. There is no &ldquo;remember slot five&rdquo; to learn.
        </Punch>
      </Page>
    );
  };

// ── 3. KidGateOnBlanks — the learned step size ─────────────────────────────

export const kidGateOnBlanksSchema = z.object({
  eyebrow: z.string().default('WHAT IT LEARNED TO IGNORE'),
  strip: z.array(z.string()),
  dataDelta: z.string(),
  blankDelta: z.string(),
  ratio: z.string(),
  beatSeconds: z.number().optional(),
});

export const KidGateOnBlanks: React.FC<z.infer<typeof kidGateOnBlanksSchema>> =
  ({ eyebrow, strip, dataDelta, blankDelta, ratio }) => {

    const frame = useCurrentFrame();
    const strips = useRise(16);
    const bars = useGlide(0.30, 0.44);
    const nums = useGlide(0.70, 0.80);
    const punch = useGlide(0.88, 0.96);
    const X0 = 180, Y = 330;

    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        {strip.map((s, i) => {
          const t = useStagger(i, strip.length, 0.04, 0.26);
          const kind = s === '_' ? 'blank' : s === '|' ? 'mark' : 'data';
          return <Tok key={i} x={X0 + i * 70} y={Y} label={s} kind={kind as any}
            t={Math.min(t, strips)} />;
        })}
        <Stage>
          {strip.map((s, i) => {
            const isData = s !== '_' && s !== '|';
            const t = useStagger(i, strip.length, 0.34, 0.68);
            const k = Math.min(t, bars);
            const h = (isData ? 170 : 19) * k;
            return (
              <rect key={i} x={X0 + i * 70 + 6} y={Y + 110 + 180 - h}
                width={46} height={h} rx={4}
                fill={isData ? CLAUDE.SPARK : CLAUDE.GHOST} opacity={k} />
            );
          })}
          <line x1={X0 - 16} y1={Y + 290} x2={X0 + strip.length * 70} y2={Y + 290}
            stroke={CLAUDE.BORDER} strokeWidth={2} opacity={bars} />
        </Stage>
        <div style={{
          // rotate(-90) about left/top puts the text's line-height to the RIGHT of
          // this x, so it has to clear the first token at X0, not sit on it
          position: 'absolute', left: X0 - 62, top: Y + 120, fontFamily: U, fontSize: 22,
          color: CLAUDE.GHOST, opacity: bars, width: 120, transform: 'rotate(-90deg)',
          transformOrigin: 'left top',
        }}>how hard it writes</div>
        {/* The figures sit BELOW the chart. A 21-token strip reaches x=1636, so a
            panel on the right collided with both the tokens and the bars. */}
        <div style={{
          position: 'absolute', left: X0 - 16, top: Y + 360, width: 1560,
          display: 'flex', alignItems: 'flex-end', gap: 96, opacity: nums,
          transform: `translateY(${(1 - nums) * 12}px)`,
        }}>
          <div>
            <div style={{ fontFamily: U, fontSize: 23, color: CLAUDE.INK_SOFT }}>on a word that matters</div>
            <div style={{ fontFamily: M, fontSize: 68, color: CLAUDE.SPARK, lineHeight: 1.1 }}>{dataDelta}</div>
          </div>
          <div>
            <div style={{ fontFamily: U, fontSize: 23, color: CLAUDE.INK_SOFT }}>on a blank</div>
            <div style={{ fontFamily: M, fontSize: 68, color: CLAUDE.INK_SOFT, lineHeight: 1.1 }}>{blankDelta}</div>
          </div>
          <div style={{
            fontFamily: U, fontSize: 28, color: CLAUDE.SEND, paddingBottom: 12,
            borderLeft: `3px solid ${CLAUDE.SPARK}`, paddingLeft: 20,
          }}>{ratio} times smaller</div>
        </div>
        <Punch t={punch}>
          Nobody wrote that rule down. It is just the only way to fit the answer in the box.
        </Punch>
        <Robo x={130} y={930} scale={0.58} happy={punch > 0.5} frame={frame} />
      </Page>
    );
  };

// ── 4. KidThreeMemories — the scoreboard, with its caveat ──────────────────

export const kidThreeMemoriesSchema = z.object({
  eyebrow: z.string().default('THREE MEMORIES, ONE GAME'),
  rows: z.array(z.object({
    name: z.string(),
    blurb: z.string(),
    tokenAcc: z.string(),
    seqAcc: z.string(),
    seqPct: z.number(),
    delay: z.number(),
    lit: z.boolean(),
  })),
  caveat: z.string().default(''),
  beatSeconds: z.number().optional(),
});

export const KidThreeMemories: React.FC<z.infer<typeof kidThreeMemoriesSchema>> =
  ({ eyebrow, rows, caveat }) => {
    const head = useRise(14);
    const cav = useGlide(0.68, 0.80);
    const punch = useGlide(0.86, 0.95);
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <div style={{ position: 'absolute', left: 120, top: 190, right: 120 }}>
          <div style={{
            display: 'flex', gap: 24, opacity: head, paddingBottom: 12,
            fontFamily: U, fontSize: 20, letterSpacing: 2.2, textTransform: 'uppercase',
            color: CLAUDE.GHOST, borderBottom: `2px solid ${CLAUDE.BORDER}`,
          }}>
            <div style={{ width: 430 }} />
            <div style={{ flex: 1 }}>all four right</div>
            <div style={{ width: 190, textAlign: 'right' }}>sequences</div>
            <div style={{ width: 190, textAlign: 'right' }}>tokens</div>
          </div>
          {rows.map((r, i) => {
            const t = useSpreadDelay(r.delay, Math.max(1, ...rows.map((x) => x.delay)), 0.07, 0.62);
            return (
              <div key={i} style={{
                display: 'flex', gap: 24, alignItems: 'center', padding: '22px 0',
                borderBottom: `1px solid ${CLAUDE.BORDER}`,
                opacity: t, transform: `translateY(${(1 - t) * 12}px)`,
              }}>
                <div style={{ width: 430 }}>
                  <div style={{
                    fontFamily: U, fontSize: 28, color: r.lit ? CLAUDE.SPARK : CLAUDE.INK,
                    fontWeight: r.lit ? 600 : 400,
                  }}>{r.name}</div>
                  <div style={{ fontFamily: U, fontSize: 20, color: CLAUDE.INK_SOFT, marginTop: 4 }}>
                    {r.blurb}
                  </div>
                </div>
                <div style={{ flex: 1, height: 30, background: CLAUDE.PILL, borderRadius: 6 }}>
                  <div style={{
                    width: `${r.seqPct * t}%`, height: '100%', borderRadius: 6,
                    background: r.lit ? CLAUDE.SPARK : CLAUDE.INK_SOFT,
                  }} />
                </div>
                <div style={{
                  width: 190, textAlign: 'right', fontFamily: M, fontSize: 34,
                  color: r.lit ? CLAUDE.SPARK : CLAUDE.INK_SOFT,
                }}>{r.seqAcc}</div>
                <div style={{
                  width: 190, textAlign: 'right', fontFamily: M, fontSize: 28, color: CLAUDE.GHOST,
                }}>{r.tokenAcc}</div>
              </div>
            );
          })}
        </div>
        {caveat ? (
          <div style={{
            position: 'absolute', left: 120, right: 120, top: 700,
            fontFamily: U, fontSize: 24, color: CLAUDE.SEND, opacity: cav,
            borderLeft: `4px solid ${CLAUDE.SPARK}`, paddingLeft: 18,
          }}>{caveat}</div>
        ) : null}
        <Punch t={punch}>
          Same size box. The only difference is being allowed to choose what goes in it.
        </Punch>
      </Page>
    );
  };

// ── 5. KidMemoryCurve — what a fixed state buys at length ──────────────────

export const kidMemoryCurveSchema = z.object({
  eyebrow: z.string().default('AT A MILLION WORDS'),
  rows: z.array(z.object({
    tokens: z.string(),
    kv: z.string(),
    kvBar: z.number(),
    ssm: z.string(),
    delay: z.number(),
  })),
  footer: z.string().default(''),
  beatSeconds: z.number().optional(),
});

export const KidMemoryCurve: React.FC<z.infer<typeof kidMemoryCurveSchema>> =
  ({ eyebrow, rows, footer }) => {
    const head = useRise(14);
    const punch = useGlide(0.84, 0.94);
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <div style={{ position: 'absolute', left: 120, top: 200, right: 120 }}>
          <div style={{
            display: 'flex', gap: 24, opacity: head, paddingBottom: 12,
            borderBottom: `2px solid ${CLAUDE.BORDER}`,
            fontFamily: U, fontSize: 20, letterSpacing: 2.2, textTransform: 'uppercase',
            color: CLAUDE.GHOST,
          }}>
            <div style={{ width: 300 }}>words so far</div>
            <div style={{ flex: 1 }}>keep every page</div>
            <div style={{ width: 290, textAlign: 'right' }}>one box</div>
          </div>
          {rows.map((r, i) => {
            const maxD = Math.max(1, ...rows.map((x) => x.delay));
            const t = useSpreadDelay(r.delay, maxD, 0.08, 0.74);
            // only two rows here: the bar fills slowly from its own arrival so the
            // card is still changing between them
            // the ballooning IS this beat's argument, so the bar grows rather than
            // snaps — but it finishes soon after its row, not at the end of the beat
            const a = 0.08 + (r.delay / maxD) * 0.66;
            const fill = useGlide(a, Math.min(0.9, a + 0.2));
            return (
              <div key={i} style={{
                display: 'flex', gap: 24, alignItems: 'center', padding: '24px 0',
                borderBottom: `1px solid ${CLAUDE.BORDER}`,
                opacity: t, transform: `translateX(${(1 - t) * -16}px)`,
              }}>
                <div style={{ width: 300, fontFamily: M, fontSize: 30, color: CLAUDE.INK }}>
                  {r.tokens}
                </div>
                <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 18 }}>
                  <div style={{ flex: 1, height: 30, background: CLAUDE.PILL, borderRadius: 6 }}>
                    <div style={{
                      width: `${Math.max(1.2, r.kvBar * 100) * fill}%`, height: '100%',
                      borderRadius: 6, background: CLAUDE.INK_SOFT,
                    }} />
                  </div>
                  <div style={{ fontFamily: M, fontSize: 28, color: CLAUDE.INK_SOFT, width: 190 }}>
                    {r.kv}
                  </div>
                </div>
                <div style={{
                  width: 290, textAlign: 'right', fontFamily: M, fontSize: 30, color: CLAUDE.SPARK,
                }}>{r.ssm}</div>
              </div>
            );
          })}
        </div>
        {footer ? (
          <div style={{
            position: 'absolute', left: 120, right: 120, top: 700,
            fontFamily: U, fontSize: 24, color: CLAUDE.SEND, opacity: punch,
            borderLeft: `4px solid ${CLAUDE.SPARK}`, paddingLeft: 18,
          }}>{footer}</div>
        ) : null}
        <Punch t={punch}>
          That column does not move. That is the entire argument for doing it this way.
        </Punch>
      </Page>
    );
  };
