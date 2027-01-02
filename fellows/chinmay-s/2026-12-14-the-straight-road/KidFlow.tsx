import React from 'react';
import { useCurrentFrame, interpolate } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';
import { useRise, useGlide, useCycle, useStagger, useSpreadDelay, Eyebrow, Page } from './IndexedOrInvisible';
import { Robo } from './KidEval';

/**
 * KidFlow — the kid-friendly cut of "the straight road".
 *
 * Subject: a from-scratch flow matching / rectified flow notebook. Draw a
 * straight line from a speck of static to a speck of the picture, train a net
 * to predict the velocity along it, then follow those arrows from noise to
 * data. This reel TEACHES.
 *
 * The spine is one paradox and one honest trade:
 *   1. EVERY practice line was straight, and the real journey still BENDS.
 *      Straightness comes out at 0.682. The bend is the averaging: at the
 *      start a speck could become any shape, so it aims at the middle of all
 *      of them, and only commits later.
 *   2. Reflow straightens it (0.998) and makes ONE step enough
 *      (MMD 0.9449 -> 0.0027). But given many steps the straightened flow is
 *      slightly WORSE than the one it copied (0.0018 against 0.0015), because
 *      it learned to imitate a flow, not the real data.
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

/** One little direction arrow, the thing the network predicts. */
const Arrow: React.FC<{
  x: number; y: number; ang: number; len?: number; t?: number; lit?: boolean;
}> = ({ x, y, ang, len = 38, t = 1, lit }) => {
  const dx = Math.cos(ang) * len * t;
  const dy = Math.sin(ang) * len * t;
  const col = lit ? CLAUDE.SPARK : CLAUDE.GHOST;
  return (
    <g opacity={t}>
      <line x1={x} y1={y} x2={x + dx} y2={y + dy}
        stroke={col} strokeWidth={lit ? 4 : 2.6} strokeLinecap="round" />
      <polygon
        points={`${x + dx},${y + dy} ${x + dx - 11 * Math.cos(ang - 0.42)},${y + dy - 11 * Math.sin(ang - 0.42)} ${x + dx - 11 * Math.cos(ang + 0.42)},${y + dy - 11 * Math.sin(ang + 0.42)}`}
        fill={col} />
    </g>
  );
};

/** A caption under a panel. */
const Cap: React.FC<{ x: number; y: number; text: string; t?: number; w?: number }> =
  ({ x, y, text, t = 1, w = 420 }) => (
    <div style={{
      position: 'absolute', left: x, top: y, width: w, textAlign: 'center',
      fontFamily: U, fontSize: 24, color: CLAUDE.INK_SOFT, opacity: t,
    }}>{text}</div>
  );

/** The punch line that lands late in every beat. */
const Punch: React.FC<{ t: number; children: React.ReactNode }> = ({ t, children }) => (
  <div style={{
    position: 'absolute', left: 96, right: 96, bottom: 72,
    fontFamily: S, fontSize: 40, lineHeight: 1.3, color: CLAUDE.INK,
    opacity: t, transform: `translateY(${(1 - t) * 12}px)`,
  }}>{children}</div>
);

// ── 1. KidArrowsEverywhere — the velocity field ─────────────────────────────

export const kidArrowsEverywhereSchema = z.object({
  eyebrow: z.string().default('EVERY SPOT HAS AN ARROW'),
  beatSeconds: z.number().optional(),
});

export const KidArrowsEverywhere: React.FC<z.infer<typeof kidArrowsEverywhereSchema>> =
  ({ eyebrow }) => {
    const frame = useCurrentFrame();
    const grid = useRise(12);
    const ride = useGlide(0.26, 0.34);          // the speck fades in
    const prog = useGlide(0.30, 0.90);          // ...then rides for the whole middle
    const punch = useGlide(0.88, 0.96);

    // the field: arrows curl gently toward the right-hand shape
    const cells: { x: number; y: number; ang: number }[] = [];
    for (let r = 0; r < 6; r++) {
      for (let c = 0; c < 11; c++) {
        const x = 230 + c * 142;
        const y = 300 + r * 104;
        const ang = Math.atan2(620 - y, 1560 - x) + Math.sin(x * 0.004 + y * 0.006) * 0.5;
        cells.push({ x, y, ang });
      }
    }

    // the speck's ride along the arrows
    const px = 250 + prog * 1290;
    const py = 330 + prog * 290 + Math.sin(prog * Math.PI) * 120;

    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <Stage>
          {cells.map((c, i) => {
            const t = useStagger(i, cells.length, 0.03, 0.26);
            // each arrow lights as the speck passes: the field stays alive for the
            // whole ride instead of settling once and holding
            const near = Math.hypot(c.x - px, c.y - py) < 170;
            return <Arrow key={i} x={c.x} y={c.y} ang={c.ang}
              t={Math.min(t, grid)} lit={ride > 0.5 && near} />;
          })}
          {/* the speck riding the current */}
          <circle cx={px} cy={py} r={18 * ride} fill={CLAUDE.SPARK} opacity={ride} />
          <circle cx={250} cy={330} r={13} fill="none" stroke={CLAUDE.INK_SOFT}
            strokeWidth={2.4} strokeDasharray="5 5" opacity={ride} />
        </Stage>
        <Cap x={120} y={244} text="a speck of static" t={grid} w={280} />
        <Cap x={1440} y={244} text="a speck of the picture" t={grid} w={340} />
        <Punch t={punch}>
          Drop it anywhere and let it ride the arrows. Where it stops is the picture.
        </Punch>
        <Robo x={1700} y={900} scale={0.74} happy={punch > 0.5} frame={frame} />
      </Page>
    );
  };

// ── 2. KidPracticeLines — the training objective ────────────────────────────

export const kidPracticeLinesSchema = z.object({
  eyebrow: z.string().default('WHAT IT PRACTISES ON'),
  lines: z.number().default(7),
  beatSeconds: z.number().optional(),
});

export const KidPracticeLines: React.FC<z.infer<typeof kidPracticeLinesSchema>> =
  ({ eyebrow, lines }) => {
    const draw = useRise(16);
    const ask = useGlide(0.26, 0.40);
    // the arrows swing round to the average over a long stretch. The averaging IS
    // the lesson of this beat, so it is a journey, not a cut.
    const merge = useGlide(0.46, 0.86);
    const punch = useGlide(0.88, 0.96);

    const CX = 960, CY = 560;   // the shared crossing point
    const ends = Array.from({ length: lines }, (_, i) => {
      const a = -0.95 + (i / (lines - 1)) * 1.9;
      return {
        x0: CX - Math.cos(a) * 480, y0: CY - Math.sin(a) * 300,
        x1: CX + Math.cos(a) * 480, y1: CY + Math.sin(a) * 300,
        ang: a,
      };
    });
    const meanAng = 0;

    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <Stage>
          {ends.map((e, i) => {
            const t = useStagger(i, ends.length, 0.03, 0.22);
            const k = Math.min(t, draw);
            return (
              <g key={i} opacity={k * (1 - merge * 0.7)}>
                <line x1={e.x0} y1={e.y0}
                  x2={e.x0 + (e.x1 - e.x0) * k} y2={e.y0 + (e.y1 - e.y0) * k}
                  stroke={CLAUDE.BORDER} strokeWidth={3.4} strokeLinecap="round" />
                <circle cx={e.x0} cy={e.y0} r={9} fill={CLAUDE.GHOST} />
                <circle cx={e.x1} cy={e.y1} r={9} fill={CLAUDE.INK_SOFT} />
              </g>
            );
          })}
          {/* the question asked at the crossing point */}
          <circle cx={CX} cy={CY} r={26 * ask} fill="none"
            stroke={CLAUDE.INK} strokeWidth={3} opacity={ask} />
          {ask > 0.02 && ends.map((e, i) => (
            <Arrow key={`q${i}`} x={CX} y={CY}
              ang={e.ang + (meanAng - e.ang) * merge}
              len={110 + 70 * merge} t={ask * (1 - merge * 0.8)} />
          ))}
          {merge > 0.04 && (
            <Arrow x={CX} y={CY} ang={meanAng} len={190} t={merge} lit />
          )}
        </Stage>
        <Cap x={CX - 210} y={CY + 80} text={merge > 0.45 ? 'it learns the average' : 'which way, and how fast?'}
          t={Math.max(ask, merge)} w={420} />
        <Punch t={punch}>
          Every practice line is dead straight. Not one of them bends.
        </Punch>
      </Page>
    );
  };

// ── 3. KidWhyItBends — the paradox ──────────────────────────────────────────

export const kidWhyItBendsSchema = z.object({
  eyebrow: z.string().default('SO WHY DOES IT BEND?'),
  straightness: z.string().default('0.682'),
  beatSeconds: z.number().optional(),
});

export const KidWhyItBends: React.FC<z.infer<typeof kidWhyItBendsSchema>> =
  ({ eyebrow, straightness }) => {
    const frame = useCurrentFrame();
    const shapes = useRise(16);
    const aim = useGlide(0.12, 0.42);        // the dashed aim at the middle draws slowly
    const commit = useGlide(0.44, 0.80);     // then the road bends away over a long stretch
    const num = useGlide(0.70, 0.78);
    const punch = useGlide(0.86, 0.95);

    const START = { x: 320, y: 620 };
    const TARGETS = [
      { x: 1480, y: 330, label: 'moon' },
      { x: 1540, y: 600, label: 'moon' },
      { x: 1460, y: 860, label: 'ring' },
    ];
    const MID = { x: 1493, y: 597 };

    // the bending path: aims at the middle, then swings to one target
    const pts: string[] = [];
    for (let i = 0; i <= 40; i++) {
      const u = i / 40;
      const toMid = { x: START.x + (MID.x - START.x) * u, y: START.y + (MID.y - START.y) * u };
      const w = Math.max(0, (u - 0.45) / 0.55) * commit;
      pts.push(`${toMid.x + (TARGETS[0].x - MID.x) * w},${toMid.y + (TARGETS[0].y - MID.y) * w}`);
    }

    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <Stage>
          {TARGETS.map((t, i) => {
            const s = useStagger(i, TARGETS.length, 0.02, 0.13);
            return (
              <circle key={i} cx={t.x} cy={t.y} r={54 * Math.min(s, shapes)}
                fill="none" stroke={CLAUDE.BORDER} strokeWidth={5} opacity={Math.min(s, shapes)} />
            );
          })}
          <circle cx={START.x} cy={START.y} r={15} fill={CLAUDE.GHOST} opacity={shapes} />
          {aim > 0.2 && (
            <>
              <line x1={START.x} y1={START.y}
                x2={START.x + (MID.x - START.x) * aim} y2={START.y + (MID.y - START.y) * aim}
                stroke={CLAUDE.GHOST} strokeWidth={3} strokeDasharray="8 8" opacity={aim * (1 - commit * 0.6)} />
              <circle cx={MID.x} cy={MID.y} r={11} fill="none" stroke={CLAUDE.GHOST}
                strokeWidth={2.6} opacity={aim * (1 - commit * 0.6)} />
            </>
          )}
          {commit > 0.05 && (
            <polyline points={pts.slice(0, Math.ceil(41 * commit)).join(' ')}
              fill="none" stroke={CLAUDE.SPARK} strokeWidth={5.4}
              strokeLinecap="round" strokeLinejoin="round" opacity={commit} />
          )}
        </Stage>
        {aim > 0.2 && commit < 0.3 && (
          <Cap x={MID.x - 210} y={MID.y + 70} text="the middle of everything" t={aim} w={420} />
        )}
        <div style={{
          position: 'absolute', left: 96, top: 250, opacity: num,
          transform: `translateY(${(1 - num) * 10}px)`,
        }}>
          <div style={{ fontFamily: M, fontSize: 96, color: CLAUDE.SPARK, lineHeight: 1 }}>
            {straightness}
          </div>
          <div style={{ fontFamily: U, fontSize: 23, color: CLAUDE.INK_SOFT, marginTop: 10, width: 300 }}>
            how straight the real journey came out &mdash; 1.0 would be a ruler
          </div>
        </div>
        <Punch t={punch}>
          Straight lines going in. A bent road coming out. The bend is the averaging.
        </Punch>
        <Robo x={200} y={930} scale={0.68} frame={frame} />
      </Page>
    );
  };

// ── 4. KidStepCount — how many steps you need ───────────────────────────────

export const kidStepCountSchema = z.object({
  eyebrow: z.string().default('HOW MANY STEPS?'),
  rows: z.array(z.object({
    steps: z.string(),
    mmd: z.string(),
    bar: z.number(),
    delay: z.number(),
    verdict: z.string(),
  })),
  beatSeconds: z.number().optional(),
});

export const KidStepCount: React.FC<z.infer<typeof kidStepCountSchema>> =
  ({ eyebrow, rows }) => {
    // rows arrive across the beat instead of landing in the first seconds and
    // leaving the card to sit for the rest of the narration
    const punch = useGlide(0.82, 0.93);
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <div style={{ position: 'absolute', left: 120, top: 190, right: 120 }}>
          {rows.map((r, i) => {
            const t = useSpreadDelay(r.delay, Math.max(1, ...rows.map((x) => x.delay)), 0.07, 0.72);
            const good = r.bar < 0.12;
            return (
              <div key={i} style={{
                display: 'flex', alignItems: 'center', gap: 26, marginBottom: 18,
                opacity: t, transform: `translateX(${(1 - t) * -18}px)`,
              }}>
                <div style={{
                  fontFamily: M, fontSize: 30, color: CLAUDE.INK, width: 150, textAlign: 'right',
                }}>{r.steps}</div>
                <div style={{ width: 760, height: 34, background: CLAUDE.PILL, borderRadius: 6 }}>
                  <div style={{
                    width: `${Math.max(2, r.bar * 100) * t}%`, height: '100%', borderRadius: 6,
                    background: good ? CLAUDE.GHOST : CLAUDE.SPARK,
                  }} />
                </div>
                <div style={{
                  fontFamily: M, fontSize: 27, color: good ? CLAUDE.INK_SOFT : CLAUDE.SEND, width: 120,
                }}>{r.mmd}</div>
                <div style={{ fontFamily: U, fontSize: 24, color: CLAUDE.INK_SOFT }}>{r.verdict}</div>
              </div>
            );
          })}
        </div>
        <Punch t={punch}>
          One step is a smear. The bend is what the shortcut runs into.
        </Punch>
      </Page>
    );
  };

// ── 5. KidReflowBoard — the straightening, and its price ────────────────────

export const kidReflowBoardSchema = z.object({
  eyebrow: z.string().default('STRAIGHTENING THE ROAD'),
  rows: z.array(z.object({
    label: z.string(),
    before: z.string(),
    after: z.string(),
    better: z.boolean(),
    delay: z.number(),
  })),
  footer: z.string().default(''),
  punch: z.string().default(''),
  beatSeconds: z.number().optional(),
});

export const KidReflowBoard: React.FC<z.infer<typeof kidReflowBoardSchema>> =
  ({ eyebrow, rows, footer, punch }) => {
    // Spans come from the beat itself, so a 21s board and a 35s board are both
    // still filling in while the narration talks. The closing line lands last.
    const head = useRise(14);
    const pulse = useCycle(3.4);
    const punchT = useGlide(punch ? 0.74 : 0.90, punch ? 0.86 : 0.97);
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <div style={{ position: 'absolute', left: 120, top: 186, right: 120 }}>
          <div style={{
            display: 'flex', gap: 24, opacity: head, paddingBottom: 14,
            borderBottom: `2px solid ${CLAUDE.BORDER}`,
            fontFamily: U, fontSize: 21, letterSpacing: 2.2, textTransform: 'uppercase',
            color: CLAUDE.GHOST,
          }}>
            <div style={{ width: 640 }} />
            <div style={{ width: 260, textAlign: 'center' }}>first road</div>
            <div style={{ width: 260, textAlign: 'center' }}>after straightening</div>
          </div>
          {rows.map((r, i) => {
            const t = useSpreadDelay(r.delay, Math.max(1, ...rows.map((x) => x.delay)), 0.07, punch ? 0.66 : 0.80);
            return (
              <div key={i} style={{
                display: 'flex', gap: 24, alignItems: 'center', padding: '20px 0',
                borderBottom: `1px solid ${CLAUDE.BORDER}`,
                opacity: t, transform: `translateY(${(1 - t) * 12}px)`,
              }}>
                <div style={{ width: 640, fontFamily: U, fontSize: 27, color: CLAUDE.INK }}>
                  {r.label}
                </div>
                <div style={{
                  width: 260, textAlign: 'center', fontFamily: M, fontSize: 34,
                  color: CLAUDE.INK_SOFT,
                }}>{r.before}</div>
                <div style={{
                  width: 260, textAlign: 'center', fontFamily: M, fontSize: 34,
                  color: r.better ? CLAUDE.SPARK : CLAUDE.INK_SOFT,
                  fontWeight: r.better ? 600 : 400,
                  transform: r.better ? `scale(${1 + 0.035 * pulse})` : undefined,
                }}>{r.after}</div>
              </div>
            );
          })}
        </div>
        {footer ? (
          <div style={{
            position: 'absolute', left: 120, right: 120, top: 760,
            fontFamily: U, fontSize: 25, color: CLAUDE.INK_SOFT, opacity: punchT,
          }}>{footer}</div>
        ) : null}
        {punch ? <Punch t={punchT}>{punch}</Punch> : null}
      </Page>
    );
  };
