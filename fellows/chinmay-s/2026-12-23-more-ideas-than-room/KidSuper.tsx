import React from 'react';
import { useCurrentFrame, interpolate } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';
import { useRise, useGlide, useCycle, useStagger, useSpreadDelay, Eyebrow, Page } from './IndexedOrInvisible';
import { Robo } from './KidEval';

/**
 * KidSuper — the kid-friendly cut of "more ideas than room".
 *
 * Subject: a from-scratch reproduction of Toy Models of Superposition plus a
 * sparse autoencoder. Twenty features, five hidden dimensions, and a sparsity
 * dial. This reel TEACHES.
 *
 * The spine is two findings and one uncomfortable one:
 *   1. The same architecture keeps 5 features when they are always on, and
 *      all 20 when each is on 1% of the time. Nothing changed but the data.
 *   2. From the inside that looks like nonsense: each of the 5 neurons
 *      responds to 10-14 unrelated features. The features are real, they just
 *      do not line up with the neurons.
 *   3. The SAE recovers all 20 — but the sweep shows the SAE that
 *      RECONSTRUCTS BEST is not the one that found the true features. At the
 *      smallest penalty it explains 99.9% of the variance and recovers 30%.
 *      At the penalty that recovers 100%, 14.5% of the variance is
 *      unexplained. Faithful and interpretable pull apart.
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

// ── 1. KidShelfOfFive — the squeeze ────────────────────────────────────────

export const kidShelfOfFiveSchema = z.object({
  eyebrow: z.string().default('TWENTY THINGS, FIVE SLOTS'),
  nFeat: z.number().default(20),
  nDim: z.number().default(5),
  beatSeconds: z.number().optional(),
});

export const KidShelfOfFive: React.FC<z.infer<typeof kidShelfOfFiveSchema>> =
  ({ eyebrow, nFeat, nDim }) => {

    const frame = useCurrentFrame();
    const things = useRise(16);
    const shelf = useGlide(0.26, 0.38);
    const cram = useGlide(0.44, 0.82);     // the cramming is the lesson: let it take time
    const punch = useGlide(0.88, 0.96);

    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <Stage>
          {/* the twenty things */}
          {Array.from({ length: nFeat }, (_, i) => {
            const t = useStagger(i, 20, 0.04, 0.24);
            const k = Math.min(t, things);
            const col = i % 10, row = Math.floor(i / 10);
            return (
              <rect key={i} x={200 + col * 68} y={280 + row * 74}
                width={54} height={54} rx={7}
                fill={CLAUDE.PILL} stroke={CLAUDE.BORDER} strokeWidth={2}
                opacity={k * (cram > 0.4 ? 0.3 : 1)} />
            );
          })}
          {/* the five slots */}
          {Array.from({ length: nDim }, (_, i) => {
            const t = useStagger(i, 5, 0.30, 0.56);
            const k = Math.min(t, shelf);
            return (
              <rect key={i} x={1120 + i * 130} y={300} width={104} height={300} rx={10}
                fill="none" stroke={CLAUDE.SPARK} strokeWidth={4} opacity={k} />
            );
          })}
          {/* crammed in: several things per slot, overlapping */}
          {cram > 0.2 && Array.from({ length: nFeat }, (_, i) => {
            const slot = i % nDim;
            const depth = Math.floor(i / nDim);
            return (
              <rect key={`c${i}`} x={1130 + slot * 130 + depth * 8}
                y={320 + depth * 64} width={78} height={56} rx={6}
                fill={CLAUDE.PILL} stroke={CLAUDE.SPARK} strokeWidth={1.6}
                opacity={cram * 0.9} />
            );
          })}
        </Stage>
        <div style={{
          position: 'absolute', left: 200, top: 230, fontFamily: U, fontSize: 25,
          color: CLAUDE.INK_SOFT, opacity: things,
        }}>{nFeat} different things it might need to say</div>
        <div style={{
          position: 'absolute', left: 1120, top: 230, fontFamily: U, fontSize: 25,
          color: CLAUDE.SEND, opacity: shelf,
        }}>{nDim} slots to say them with</div>
        <Punch t={punch}>
          It cannot be done neatly. The question is what it does instead.
        </Punch>
        <Robo x={160} y={880} scale={0.62} frame={frame} />
      </Page>
    );
  };

// ── 2. KidSparsityDial — the same model, different data ────────────────────

export const kidSparsityDialSchema = z.object({
  eyebrow: z.string().default('ONLY THE DATA CHANGED'),
  rows: z.array(z.object({
    active: z.string(),
    kept: z.number(),
    delay: z.number(),
  })),
  nDim: z.number().default(5),
  nFeat: z.number().default(20),
  beatSeconds: z.number().optional(),
});

export const KidSparsityDial: React.FC<z.infer<typeof kidSparsityDialSchema>> =
  ({ eyebrow, rows, nDim, nFeat }) => {
    const head = useRise(14);
    const punch = useGlide(0.84, 0.94);
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <div style={{ position: 'absolute', left: 130, top: 190, right: 130 }}>
          <div style={{
            display: 'flex', gap: 28, opacity: head, paddingBottom: 12,
            borderBottom: `2px solid ${CLAUDE.BORDER}`,
            fontFamily: U, fontSize: 20, letterSpacing: 2.2, textTransform: 'uppercase',
            color: CLAUDE.GHOST,
          }}>
            <div style={{ width: 380 }}>how often each one is needed</div>
            <div style={{ flex: 1 }}>how many it keeps</div>
            <div style={{ width: 140, textAlign: 'right' }}>of {nFeat}</div>
          </div>
          {rows.map((r, i) => {
            const t = useSpreadDelay(r.delay, Math.max(1, ...rows.map((x) => x.delay)), 0.07, 0.74);
            const over = r.kept > nDim;
            return (
              <div key={i} style={{
                display: 'flex', gap: 28, alignItems: 'center', padding: '20px 0',
                borderBottom: `1px solid ${CLAUDE.BORDER}`,
                opacity: t, transform: `translateX(${(1 - t) * -18}px)`,
              }}>
                <div style={{ width: 380, fontFamily: U, fontSize: 28, color: CLAUDE.INK }}>
                  {r.active} of the time
                </div>
                <div style={{ flex: 1, display: 'flex', gap: 7, alignItems: 'center' }}>
                  {Array.from({ length: r.kept }, (_, k) => (
                    <div key={k} style={{
                      width: 26, height: 40, borderRadius: 4,
                      background: k < nDim ? CLAUDE.INK_SOFT : CLAUDE.SPARK,
                      opacity: t,
                    }} />
                  ))}
                </div>
                <div style={{
                  width: 140, textAlign: 'right', fontFamily: M, fontSize: 40,
                  color: over ? CLAUDE.SPARK : CLAUDE.INK_SOFT,
                  fontWeight: over ? 600 : 400,
                }}>{r.kept}</div>
              </div>
            );
          })}
        </div>
        <div style={{
          position: 'absolute', left: 130, top: 690, fontFamily: U, fontSize: 24,
          color: CLAUDE.SEND, opacity: punch, borderLeft: `4px solid ${CLAUDE.SPARK}`,
          paddingLeft: 18,
        }}>
          grey slots are the {nDim} it actually has &middot; terracotta is everything past that
        </div>
        <Punch t={punch}>
          Same machine every time. Nothing changed but how often things are needed.
        </Punch>
      </Page>
    );
  };

// ── 3. KidMessyNeuron — polysemanticity ────────────────────────────────────

export const kidMessyNeuronSchema = z.object({
  eyebrow: z.string().default('SO WHAT IS ONE SLOT FOR?'),
  neurons: z.array(z.object({
    id: z.string(),
    count: z.number(),
    feats: z.array(z.number()),
    delay: z.number(),
  })),
  nFeat: z.number().default(20),
  beatSeconds: z.number().optional(),
});

export const KidMessyNeuron: React.FC<z.infer<typeof kidMessyNeuronSchema>> =
  ({ eyebrow, neurons, nFeat }) => {

    const frame = useCurrentFrame();
    const punch = useGlide(0.84, 0.94);
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <div style={{ position: 'absolute', left: 130, top: 200, right: 130 }}>
          {neurons.map((n, i) => {
            const t = useSpreadDelay(n.delay, Math.max(1, ...neurons.map((x) => x.delay)), 0.07, 0.74);
            const set = new Set(n.feats);
            return (
              <div key={i} style={{
                display: 'flex', gap: 24, alignItems: 'center', padding: '16px 0',
                opacity: t, transform: `translateX(${(1 - t) * -16}px)`,
              }}>
                <div style={{
                  width: 150, fontFamily: U, fontSize: 27, color: CLAUDE.INK,
                }}>{n.id}</div>
                <div style={{ display: 'flex', gap: 6 }}>
                  {Array.from({ length: nFeat }, (_, k) => (
                    <div key={k} style={{
                      width: 42, height: 42, borderRadius: 5,
                      background: set.has(k) ? CLAUDE.SPARK : CLAUDE.PILL,
                      opacity: t,
                    }} />
                  ))}
                </div>
                <div style={{
                  fontFamily: M, fontSize: 30, color: CLAUDE.SEND, marginLeft: 16,
                }}>{n.count}</div>
              </div>
            );
          })}
          <div style={{
            marginTop: 20, fontFamily: U, fontSize: 24, color: CLAUDE.INK_SOFT,
            opacity: punch,
          }}>
            each row is one slot &middot; terracotta means that thing sets this slot going
          </div>
        </div>
        <Punch t={punch}>
          Open one up and it means nothing. It is a bit of everything at once.
        </Punch>
        <Robo x={1770} y={300} scale={0.58} frame={frame} />
      </Page>
    );
  };

// ── 4. KidUntangler — the sparse autoencoder ───────────────────────────────

export const kidUntanglerSchema = z.object({
  eyebrow: z.string().default('PULLING THEM BACK APART'),
  nDim: z.number().default(5),
  dictSize: z.number().default(40),
  recovered: z.string(),
  total: z.string(),
  activePer: z.string(),
  truePer: z.string(),
  beatSeconds: z.number().optional(),
});

export const KidUntangler: React.FC<z.infer<typeof kidUntanglerSchema>> =
  ({ eyebrow, nDim, dictSize, recovered, total, activePer, truePer }) => {

    const frame = useCurrentFrame();
    const mix = useRise(16);
    const wide = useGlide(0.18, 0.52);      // the shelf stretches out over a long stretch
    const pick = useGlide(0.54, 0.78);      // then the ideas get picked apart one by one
    const nums = useGlide(0.74, 0.84);
    const punch = useGlide(0.88, 0.96);

    const lit = [6, 19];
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <Stage>
          {/* the muddled five */}
          {Array.from({ length: nDim }, (_, i) => (
            <rect key={i} x={200} y={300 + i * 72} width={210} height={54} rx={8}
              fill={CLAUDE.PILL} stroke={CLAUDE.BORDER} strokeWidth={2} opacity={mix} />
          ))}
          {/* the wide dictionary */}
          {Array.from({ length: dictSize }, (_, i) => {
            const t = useStagger(i, 40, 0.20, 0.62);
            const k = Math.min(t, wide);
            const on = pick > 0.4 && lit.includes(i);
            return (
              <rect key={i} x={900 + (i % 8) * 116} y={280 + Math.floor(i / 8) * 68}
                width={100} height={50} rx={7}
                fill={on ? CLAUDE.SPARK : CLAUDE.CARD}
                stroke={on ? CLAUDE.SEND : CLAUDE.BORDER} strokeWidth={on ? 3 : 2}
                opacity={k * (pick > 0.4 && !on ? 0.4 : 1)} />
            );
          })}
          {Array.from({ length: nDim }, (_, i) => (
            <line key={i} x1={420} y1={327 + i * 72} x2={880} y2={430}
              stroke={CLAUDE.BORDER} strokeWidth={2} opacity={wide * 0.6} />
          ))}
        </Stage>
        <div style={{
          position: 'absolute', left: 200, top: 250, fontFamily: U, fontSize: 24,
          color: CLAUDE.INK_SOFT, opacity: mix,
        }}>{nDim} muddled slots</div>
        <div style={{
          position: 'absolute', left: 900, top: 228, fontFamily: U, fontSize: 24,
          color: CLAUDE.INK_SOFT, opacity: wide,
        }}>{dictSize} named drawers &mdash; far more than it has slots</div>
        <div style={{
          position: 'absolute', left: 200, top: 700, width: 620, opacity: nums,
        }}>
          <div style={{ fontFamily: M, fontSize: 64, color: CLAUDE.SPARK, lineHeight: 1.1 }}>
            {recovered} of {total}
          </div>
          <div style={{ fontFamily: U, fontSize: 24, color: CLAUDE.INK_SOFT, marginTop: 8 }}>
            hidden things found again, pointing almost exactly the right way
          </div>
        </div>
        <div style={{
          position: 'absolute', left: 980, top: 700, width: 700, opacity: nums,
        }}>
          <div style={{ fontFamily: U, fontSize: 24, color: CLAUDE.INK_SOFT }}>
            drawers it opens per input
          </div>
          <div style={{ fontFamily: M, fontSize: 44, color: CLAUDE.INK, marginTop: 6 }}>
            {activePer} <span style={{ fontSize: 26, color: CLAUDE.GHOST }}>
              &middot; truly in use: {truePer}
            </span>
          </div>
        </div>
        <Punch t={punch}>
          Give it more drawers than slots, then charge it for every drawer it opens.
        </Punch>
        <Robo x={1800} y={940} scale={0.52} happy={punch > 0.5} frame={frame} />
      </Page>
    );
  };

// ── 5. KidTidyVsTrue — the uncomfortable trade ─────────────────────────────

export const kidTidyVsTrueSchema = z.object({
  eyebrow: z.string().default('THE UNCOMFORTABLE BIT'),
  rows: z.array(z.object({
    lam: z.string(),
    drawers: z.string(),
    missed: z.string(),
    missedBar: z.number(),
    found: z.string(),
    foundBar: z.number(),
    delay: z.number(),
    best: z.boolean(),
  })),
  beatSeconds: z.number().optional(),
});

export const KidTidyVsTrue: React.FC<z.infer<typeof kidTidyVsTrueSchema>> =
  ({ eyebrow, rows }) => {
    const head = useRise(14);
    const punch = useGlide(0.84, 0.94);
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <div style={{ position: 'absolute', left: 110, top: 186, right: 110 }}>
          <div style={{
            display: 'flex', gap: 20, opacity: head, paddingBottom: 12,
            borderBottom: `2px solid ${CLAUDE.BORDER}`,
            fontFamily: U, fontSize: 19, letterSpacing: 2, textTransform: 'uppercase',
            color: CLAUDE.GHOST,
          }}>
            <div style={{ width: 230 }}>charge per drawer</div>
            <div style={{ width: 180, textAlign: 'center' }}>drawers used</div>
            <div style={{ flex: 1 }}>what it fails to explain</div>
            <div style={{ flex: 1 }}>true things found</div>
          </div>
          {rows.map((r, i) => {
            const t = useSpreadDelay(r.delay, Math.max(1, ...rows.map((x) => x.delay)), 0.07, 0.74);
            return (
              <div key={i} style={{
                display: 'flex', gap: 20, alignItems: 'center', padding: '17px 0',
                borderBottom: `1px solid ${CLAUDE.BORDER}`,
                background: r.best ? '#FBEEE8' : 'transparent',
                opacity: t, transform: `translateY(${(1 - t) * 10}px)`,
              }}>
                <div style={{
                  width: 230, fontFamily: M, fontSize: 28,
                  color: r.best ? CLAUDE.SEND : CLAUDE.INK, paddingLeft: r.best ? 12 : 0,
                }}>{r.lam}</div>
                <div style={{
                  width: 180, textAlign: 'center', fontFamily: M, fontSize: 26,
                  color: CLAUDE.INK_SOFT,
                }}>{r.drawers}</div>
                <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 14 }}>
                  <div style={{ flex: 1, height: 24, background: CLAUDE.PILL, borderRadius: 5 }}>
                    <div style={{
                      width: `${Math.max(1.5, r.missedBar * 100) * t}%`, height: '100%',
                      borderRadius: 5, background: CLAUDE.INK_SOFT,
                    }} />
                  </div>
                  <div style={{ fontFamily: M, fontSize: 24, color: CLAUDE.INK_SOFT, width: 90 }}>
                    {r.missed}
                  </div>
                </div>
                <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 14 }}>
                  <div style={{ flex: 1, height: 24, background: CLAUDE.PILL, borderRadius: 5 }}>
                    <div style={{
                      width: `${r.foundBar * 100 * t}%`, height: '100%',
                      borderRadius: 5, background: CLAUDE.SPARK,
                    }} />
                  </div>
                  <div style={{
                    fontFamily: M, fontSize: 24, width: 90,
                    color: r.best ? CLAUDE.SEND : CLAUDE.INK_SOFT,
                    fontWeight: r.best ? 600 : 400,
                  }}>{r.found}</div>
                </div>
              </div>
            );
          })}
        </div>
        <Punch t={punch}>
          The tidiest rebuild is near the top. The true answer is further down.
        </Punch>
      </Page>
    );
  };
