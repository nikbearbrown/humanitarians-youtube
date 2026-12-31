import React from 'react';
import { useCurrentFrame, interpolate } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';
import { useRise, useGlide, useCycle, useStagger, useSpreadDelay, useFocus, Eyebrow, Page } from './IndexedOrInvisible';
import { Robo } from './KidEval';

/**
 * KidRL — the kid-friendly cut of "learning by falling over".
 *
 * Subject: a from-scratch reinforcement learning notebook. CartPole built from
 * its physics equations, then REINFORCE, actor-critic and PPO written in
 * NumPy and raced against each other over three seeds. This reel TEACHES.
 *
 * The spine is that the result is NOT the textbook ranking, and the notebook
 * says so:
 *   - PPO wins on all three seeds (500, 500, 500).
 *   - REINFORCE, the oldest and simplest, beats actor-critic (500/500/314).
 *   - Actor-critic, the one with the clever improvement, comes LAST
 *     (217/394/356) — and the notebook names the reason as its own unfair
 *     setup (a 3x larger learning rate for REINFORCE, one update per batch
 *     for actor-critic against six for PPO), not as evidence that advantages
 *     are a bad idea.
 * The reel leads with that, and with the spread across seeds, because a
 * single run would have told you a different story each time.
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

/** A cart with a pole hinged on it. angle in degrees, positive leans right. */
const Cart: React.FC<{ x: number; y: number; angle: number; scale?: number; t?: number }> =
  ({ x, y, angle, scale = 1, t = 1 }) => {
    const a = (angle * Math.PI) / 180;
    const L = 210 * scale;
    return (
      <g opacity={t}>
        <line x1={x - 190 * scale} y1={y + 26 * scale} x2={x + 190 * scale} y2={y + 26 * scale}
          stroke={CLAUDE.BORDER} strokeWidth={4} />
        <rect x={x - 62 * scale} y={y - 20 * scale} width={124 * scale} height={44 * scale}
          rx={8} fill={CLAUDE.INK} />
        <circle cx={x - 34 * scale} cy={y + 26 * scale} r={11 * scale} fill={CLAUDE.INK_SOFT} />
        <circle cx={x + 34 * scale} cy={y + 26 * scale} r={11 * scale} fill={CLAUDE.INK_SOFT} />
        <line x1={x} y1={y - 20 * scale}
          x2={x + Math.sin(a) * L} y2={y - 20 * scale - Math.cos(a) * L}
          stroke={CLAUDE.SPARK} strokeWidth={11 * scale} strokeLinecap="round" />
        <circle cx={x + Math.sin(a) * L} cy={y - 20 * scale - Math.cos(a) * L}
          r={15 * scale} fill={CLAUDE.SEND} />
      </g>
    );
  };

// ── 1. KidPoleOnHand — the task ─────────────────────────────────────────────

export const kidPoleOnHandSchema = z.object({
  eyebrow: z.string().default('THE WHOLE GAME'),
  randomSteps: z.string(),
  ruleSteps: z.string(),
  maxSteps: z.string(),
  beatSeconds: z.number().optional(),
});

export const KidPoleOnHand: React.FC<z.infer<typeof kidPoleOnHandSchema>> =
  ({ eyebrow, randomSteps, ruleSteps, maxSteps }) => {
    const frame = useCurrentFrame();
    const show = useRise(14);
    const wobble = useGlide(0.16, 0.54);       // the pole takes a long time to go over
    const randT = useGlide(0.52, 0.62);
    const ruleT = useGlide(0.66, 0.76);
    const punch = useGlide(0.88, 0.96);
    const bal = useCycle(2.6);                 // the good cart never stops correcting

    // left cart tips over; right cart stays near upright by working at it
    const leftAngle = wobble * 46 * (1 - Math.max(0, 1 - frame / 10));
    const rightAngle = (Math.sin(frame * 0.07) * 4.5 + bal * 2.2) * show;

    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <Stage>
          <Cart x={520} y={640} angle={leftAngle} t={show} />
          <Cart x={1400 + bal * 26} y={640} angle={rightAngle} t={show} />
          <line x1={960} y1={250} x2={960} y2={760} stroke={CLAUDE.BORDER} strokeWidth={2} opacity={show} />
        </Stage>
        <div style={{
          position: 'absolute', left: 300, top: 740, width: 440, textAlign: 'center',
          opacity: randT,
        }}>
          <div style={{ fontFamily: U, fontSize: 26, color: CLAUDE.INK_SOFT }}>pushing at random</div>
          <div style={{ fontFamily: M, fontSize: 74, color: CLAUDE.INK_SOFT, marginTop: 6 }}>
            {randomSteps}
          </div>
        </div>
        <div style={{
          position: 'absolute', left: 1180, top: 740, width: 440, textAlign: 'center',
          opacity: ruleT,
        }}>
          <div style={{ fontFamily: U, fontSize: 26, color: CLAUDE.INK_SOFT }}>
            one sentence of advice
          </div>
          <div style={{ fontFamily: M, fontSize: 74, color: CLAUDE.SPARK, marginTop: 6 }}>
            {ruleSteps}
          </div>
        </div>
        <div style={{
          position: 'absolute', left: 96, top: 170, fontFamily: U, fontSize: 24,
          color: CLAUDE.GHOST, opacity: show,
        }}>
          one point for every moment it stays up &middot; {maxSteps} is a perfect score
        </div>
        <Punch t={punch}>
          The advice is &ldquo;lean the way it is falling&rdquo;. Nobody gives the learner that.
        </Punch>
        <Robo x={1760} y={930} scale={0.62} frame={frame} />
      </Page>
    );
  };

// ── 2. KidThreeLearners — three methods, three seeds each ──────────────────

export const kidThreeLearnersSchema = z.object({
  eyebrow: z.string().default('THREE WAYS OF LEARNING'),
  max: z.number().default(500),
  groups: z.array(z.object({
    name: z.string(),
    blurb: z.string(),
    scores: z.array(z.number()),
    delay: z.number(),
    win: z.boolean(),
  })),
  beatSeconds: z.number().optional(),
});

export const KidThreeLearners: React.FC<z.infer<typeof kidThreeLearnersSchema>> =
  ({ eyebrow, max, groups }) => {
    const axis = useRise(14);
    const punch = useGlide(0.84, 0.94);
    const X0 = 520, X1 = 1680;
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <Stage>
          <line x1={X0} y1={820} x2={X1} y2={820} stroke={CLAUDE.BORDER} strokeWidth={2.5} opacity={axis} />
          <line x1={X1} y1={250} x2={X1} y2={830} stroke={CLAUDE.SPARK} strokeWidth={2}
            strokeDasharray="7 7" opacity={axis * 0.75} />
          {groups.map((g, gi) => {
            const maxD = Math.max(1, ...groups.map((x) => x.delay));
            const t = useSpreadDelay(g.delay, maxD, 0.08, 0.72);
            // The dots ENCODE the scores printed beside them, so they land on the
            // real value as the row arrives. Stretching that traverse across the
            // beat made the chart disagree with its own labels for ~25s.
            const f = useFocus(gi, groups.length);
            const y = 330 + gi * 160;
            return (
              <g key={gi} opacity={t}>
                <rect x={X0 - 40} y={y - 64} width={X1 - X0 + 80} height={128} rx={10}
                  fill={CLAUDE.SPARK} opacity={0.07 * f} />
                {g.scores.map((s, si) => (
                  <circle key={si}
                    cx={X0 + ((X1 - X0) * s * t) / max}
                    cy={y + (si - 1) * 26}
                    r={16} fill={g.win ? CLAUDE.SPARK : CLAUDE.INK_SOFT}
                    opacity={g.win ? 1 : 0.8} />
                ))}
              </g>
            );
          })}
        </Stage>
        {groups.map((g, gi) => {
          const t = useSpreadDelay(g.delay, Math.max(1, ...groups.map((x) => x.delay)), 0.08, 0.72);
          const f = useFocus(gi, groups.length);
          const y = 330 + gi * 160;
          return (
            <div key={gi} style={{
              position: 'absolute', left: 110, top: y - 46, width: 390,
              opacity: t,
              transform: `translateX(${(1 - t) * -16 + f * 14}px)`,
            }}>
              <div style={{
                fontFamily: U, fontSize: 30, color: g.win ? CLAUDE.SPARK : CLAUDE.INK,
                fontWeight: g.win ? 600 : 400,
              }}>{g.name}</div>
              <div style={{ fontFamily: U, fontSize: 21, color: CLAUDE.INK_SOFT, marginTop: 5 }}>
                {g.blurb}
              </div>
              <div style={{ fontFamily: M, fontSize: 25, color: CLAUDE.INK_SOFT, marginTop: 7 }}>
                {g.scores.join('  ·  ')}
              </div>
            </div>
          );
        })}
        <div style={{
          position: 'absolute', left: X1 - 120, top: 200, width: 240, textAlign: 'center',
          fontFamily: U, fontSize: 22, color: CLAUDE.SPARK, opacity: axis,
        }}>perfect &mdash; {max}</div>
        <Punch t={punch}>
          Three goes each. Look at how far apart the three dots on a row can be.
        </Punch>
      </Page>
    );
  };

// ── 3. KidSmallSteps — the clipped update ──────────────────────────────────

export const kidSmallStepsSchema = z.object({
  eyebrow: z.string().default('SMALL, SAFE CHANGES'),
  clipPct: z.string().default('20%'),
  beatSeconds: z.number().optional(),
});

export const KidSmallSteps: React.FC<z.infer<typeof kidSmallStepsSchema>> =
  ({ eyebrow, clipPct }) => {
    const frame = useCurrentFrame();
    const base = useRise(16);
    const leap = useGlide(0.12, 0.38);      // the reckless side swings further and further
    const crash = useGlide(0.40, 0.56);     // ...then goes
    const safe = useGlide(0.58, 0.86);      // the careful side climbs the whole time
    const punch = useGlide(0.88, 0.96);

    const bars = [0.42, 0.58, 0.35, 0.66, 0.5];
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <Stage>
          {/* left: one huge update wrecks it */}
          <text x={480} y={230} textAnchor="middle" fontFamily={U} fontSize={27}
            fill={CLAUDE.INK_SOFT} opacity={base}>change your mind all at once</text>
          {bars.map((b, i) => {
            const grown = b + (1 - b) * leap * (i % 2 === 0 ? 1 : -0.8);
            const h = 260 * Math.max(0.04, grown * (1 - crash) + 0.05 * crash) * base;
            return (
              <rect key={i} x={300 + i * 76} y={600 - h} width={52} height={h}
                rx={5} fill={crash > 0.4 ? CLAUDE.GHOST : CLAUDE.INK_SOFT} opacity={base} />
            );
          })}
          {crash > 0.3 && (
            <text x={480} y={680} textAnchor="middle" fontFamily={U} fontSize={30}
              fill={CLAUDE.INK_SOFT} opacity={crash}>and it is gone</text>
          )}

          <line x1={960} y1={200} x2={960} y2={760} stroke={CLAUDE.BORDER} strokeWidth={2} opacity={base} />

          {/* right: fenced update keeps improving */}
          <text x={1440} y={230} textAnchor="middle" fontFamily={U} fontSize={27}
            fill={CLAUDE.INK_SOFT} opacity={base}>change it a little, six times</text>
          {bars.map((b, i) => {
            const h = 260 * (b + 0.26 * safe) * base;
            return (
              <g key={i}>
                <rect x={1260 + i * 76} y={600 - 260 * (b * 1.26) * base}
                  width={52} height={260 * (b * 1.26) * base} rx={5}
                  fill="none" stroke={CLAUDE.BORDER} strokeWidth={2}
                  strokeDasharray="5 5" opacity={safe * 0.9} />
                <rect x={1260 + i * 76} y={600 - h} width={52} height={h} rx={5}
                  fill={CLAUDE.SPARK} opacity={base} />
              </g>
            );
          })}
          {safe > 0.3 && (
            <text x={1440} y={680} textAnchor="middle" fontFamily={M} fontSize={28}
              fill={CLAUDE.SEND} opacity={safe}>never more than {clipPct}</text>
          )}
        </Stage>
        <Punch t={punch}>
          Same lesson, learned six times carefully, instead of once all at once.
        </Punch>
        <Robo x={180} y={910} scale={0.6} frame={frame} />
      </Page>
    );
  };

// ── 4. KidUnfairRace — why the loser lost ──────────────────────────────────

export const kidUnfairRaceSchema = z.object({
  eyebrow: z.string().default('WAS IT A FAIR RACE?'),
  rows: z.array(z.object({
    name: z.string(),
    lr: z.string(),
    updates: z.string(),
    note: z.string(),
    delay: z.number(),
  })),
  beatSeconds: z.number().optional(),
});

export const KidUnfairRace: React.FC<z.infer<typeof kidUnfairRaceSchema>> =
  ({ eyebrow, rows }) => {
    const head = useRise(14);
    const punch = useGlide(0.84, 0.94);
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <div style={{ position: 'absolute', left: 120, top: 200, right: 120 }}>
          <div style={{
            display: 'flex', gap: 22, opacity: head, paddingBottom: 14,
            borderBottom: `2px solid ${CLAUDE.BORDER}`,
            fontFamily: U, fontSize: 20, letterSpacing: 2.2, textTransform: 'uppercase',
            color: CLAUDE.GHOST,
          }}>
            <div style={{ width: 330 }} />
            <div style={{ width: 240, textAlign: 'center' }}>how big a step</div>
            <div style={{ width: 250, textAlign: 'center' }}>goes per batch</div>
            <div style={{ flex: 1 }} />
          </div>
          {rows.map((r, i) => {
            const t = useSpreadDelay(r.delay, Math.max(1, ...rows.map((x) => x.delay)), 0.08, 0.74);
            return (
              <div key={i} style={{
                display: 'flex', gap: 22, alignItems: 'center', padding: '24px 0',
                borderBottom: `1px solid ${CLAUDE.BORDER}`,
                opacity: t, transform: `translateY(${(1 - t) * 12}px)`,
              }}>
                <div style={{ width: 330, fontFamily: U, fontSize: 29, color: CLAUDE.INK }}>
                  {r.name}
                </div>
                <div style={{
                  width: 240, textAlign: 'center', fontFamily: M, fontSize: 32, color: CLAUDE.INK_SOFT,
                }}>{r.lr}</div>
                <div style={{
                  width: 250, textAlign: 'center', fontFamily: M, fontSize: 32, color: CLAUDE.INK_SOFT,
                }}>{r.updates}</div>
                <div style={{ flex: 1, fontFamily: U, fontSize: 23, color: CLAUDE.SEND }}>
                  {r.note}
                </div>
              </div>
            );
          })}
        </div>
        <Punch t={punch}>
          The one that came last was handed the smallest step and the fewest goes.
        </Punch>
      </Page>
    );
  };

// ── 5. KidRLBoard — the verdict board ──────────────────────────────────────

export const kidRLBoardSchema = z.object({
  eyebrow: z.string().default('WHAT THE NOTEBOOK FOUND'),
  rows: z.array(z.object({
    label: z.string(),
    value: z.string(),
    delay: z.number(),
    lit: z.boolean(),
  })),
  beatSeconds: z.number().optional(),
});

export const KidRLBoard: React.FC<z.infer<typeof kidRLBoardSchema>> =
  ({ eyebrow, rows }) => {
    const punch = useGlide(0.82, 0.93);
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <div style={{ position: 'absolute', left: 120, top: 200, right: 120 }}>
          {rows.map((r, i) => {
            const t = useSpreadDelay(r.delay, Math.max(1, ...rows.map((x) => x.delay)), 0.07, 0.72);
            return (
              <div key={i} style={{
                display: 'flex', alignItems: 'center', gap: 28, padding: '22px 0',
                borderBottom: `1px solid ${CLAUDE.BORDER}`,
                opacity: t, transform: `translateX(${(1 - t) * -16}px)`,
              }}>
                <div style={{ flex: 1, fontFamily: U, fontSize: 29, color: CLAUDE.INK }}>
                  {r.label}
                </div>
                <div style={{
                  fontFamily: M, fontSize: 36, minWidth: 330, textAlign: 'right',
                  color: r.lit ? CLAUDE.SPARK : CLAUDE.INK_SOFT,
                  fontWeight: r.lit ? 600 : 400,
                }}>{r.value}</div>
              </div>
            );
          })}
        </div>
        <Punch t={punch}>
          Three runs each is the smallest honest number. One run would have told four different stories.
        </Punch>
      </Page>
    );
  };
