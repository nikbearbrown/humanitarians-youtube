import React from 'react';
import { useCurrentFrame, interpolate } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';
import { useRise, Eyebrow, SparkLine, Page, Card } from './IndexedOrInvisible';
import { Grader } from './EvalCartoon';

/**
 * KidMoE — the kid-friendly cut of "the team of specialists".
 *
 * Subject: a from-scratch Mixture-of-Experts notebook. A router sends each input
 * to one of eight experts, giving a big model's knowledge at a small model's
 * cost — except the router collapses onto two experts unless something forces
 * it to spread the work. This reel TEACHES.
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

/** A desk with a specialist at it. */
const Desk: React.FC<{
  x: number; y: number; label: string; share: number; busy: boolean; w?: number;
}> = ({ x, y, label, share, busy, w = 172 }) => (
  <div style={{ position: 'absolute', left: x, top: y, width: w, textAlign: 'center' }}>
    <div style={{
      height: 104, borderRadius: 12,
      background: busy ? '#FBEEE8' : CLAUDE.PILL,
      border: `2px solid ${busy ? CLAUDE.SPARK : CLAUDE.BORDER}`,
      display: 'flex', alignItems: 'center', justifyContent: 'center',
      fontFamily: M, fontSize: 30, color: busy ? CLAUDE.SEND : CLAUDE.GHOST,
    }}>{busy ? `${Math.round(share * 100)}%` : '—'}</div>
    <div style={{
      fontFamily: U, fontSize: 21, marginTop: 9,
      color: busy ? CLAUDE.INK : CLAUDE.GHOST,
    }}>{label}</div>
  </div>
);

// ── 1. KidOneOrMany — three ways to build it ───────────────────────────────

export const kidOneOrManySchema = z.object({
  rows: z.array(z.object({
    label: z.string(), acc: z.string(), work: z.string(),
    accN: z.number(), workN: z.number(), hero: z.boolean(), note: z.string(),
  })).default([]),
});
export type KidOneOrManyProps = z.infer<typeof kidOneOrManySchema>;

export const KidOneOrMany: React.FC<KidOneOrManyProps> = ({ rows }) => {
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="how good, and how much work per question" />
      </div>
      <div style={{ position: 'absolute', left: 130, right: 130, top: 220 }}>
        <div style={{ display: 'flex', gap: 30, marginBottom: 16, paddingLeft: 330 }}>
          <span style={{ flex: 1, fontFamily: U, fontSize: 21, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            HOW OFTEN IT IS RIGHT
          </span>
          <span style={{ flex: 1, fontFamily: U, fontSize: 21, letterSpacing: 2, color: CLAUDE.SEND }}>
            WORK FOR ONE QUESTION
          </span>
        </div>
        {rows.map((r, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(10 + i * 18);
          return (
            <div key={i} style={{
              display: 'flex', alignItems: 'center', gap: 30, marginBottom: 30, opacity: t,
              padding: '14px 16px', borderRadius: 10,
              background: r.hero ? '#FBEEE8' : 'transparent',
            }}>
              <div style={{ width: 300 }}>
                <div style={{
                  fontFamily: U, fontSize: 27, color: CLAUDE.INK,
                  fontWeight: r.hero ? 600 : 400,
                }}>{r.label}</div>
                <div style={{ fontFamily: U, fontSize: 21, color: CLAUDE.GHOST }}>{r.note}</div>
              </div>
              <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 16 }}>
                <div style={{ flex: 1, height: 40, background: CLAUDE.PILL, borderRadius: 7, overflow: 'hidden' }}>
                  <div style={{ width: `${r.accN * 100 * t}%`, height: '100%', background: CLAUDE.INK_SOFT, opacity: 0.6 }} />
                </div>
                <span style={{ width: 92, fontFamily: M, fontSize: 28, color: CLAUDE.INK }}>{r.acc}</span>
              </div>
              <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 16 }}>
                <div style={{ flex: 1, height: 40, background: CLAUDE.PILL, borderRadius: 7, overflow: 'hidden' }}>
                  <div style={{ width: `${r.workN * 100 * t}%`, height: '100%', background: CLAUDE.SPARK }} />
                </div>
                <span style={{ width: 110, fontFamily: M, fontSize: 26, color: CLAUDE.INK }}>{r.work}</span>
              </div>
            </div>
          );
        })}
      </div>
      <SparkLine text="A big brain is better. It also does all of itself, for every single question." delay={76} />
    </Page>
  );
};

// ── 2. KidReceptionist — routing one question ──────────────────────────────

export const kidReceptionistSchema = z.object({});

const EXPERTS = ['1', '2', '3', '4', '5', '6', '7', '8'];

export const KidReceptionist: React.FC = () => {
  const frame = useCurrentFrame();
  const a = useRise(5);
  const QS = ['a line of code', 'a sum', 'a verse', 'a contract'];
  const idx = Math.min(QS.length - 1, Math.floor(interpolate(frame, [20, 150], [0, QS.length],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })));
  const target = [2, 5, 0, 6][idx];
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="one question, one specialist" />
      </div>
      {/* question */}
      <div style={{ position: 'absolute', left: 140, top: 350, width: 420, opacity: a }}>
        <Card accent style={{ padding: '26px 30px', background: '#FBEEE8' }}>
          <div style={{ fontFamily: U, fontSize: 22, letterSpacing: 2, color: CLAUDE.SEND }}>THE QUESTION</div>
          <div style={{ fontFamily: M, fontSize: 32, color: CLAUDE.INK, marginTop: 12 }}>{QS[idx]}</div>
        </Card>
      </div>
      {/* the receptionist */}
      <Stage><Grader x={740} y={420} scale={1.6} mood="neutral" /></Stage>
      <div style={{
        position: 'absolute', left: 620, top: 540, width: 240, textAlign: 'center', opacity: a,
        fontFamily: U, fontSize: 23, color: CLAUDE.INK_SOFT,
      }}>decides who answers</div>

      {/* the desks */}
      {EXPERTS.map((e, i) => (
        <Desk key={e} x={980 + (i % 4) * 196} y={250 + Math.floor(i / 4) * 196}
          label={`specialist ${e}`} share={1} busy={i === target} w={172} />
      ))}
      <div style={{ position: 'absolute', left: 980, right: 130, top: 700 }}>
        <div style={{ fontFamily: S, fontSize: 44, color: CLAUDE.INK, lineHeight: 1.3 }}>
          Seven of them do nothing at all. That is the whole saving.
        </div>
      </div>
      <SparkLine text="A big team's worth of knowledge, at one specialist's worth of effort." delay={160} />
    </Page>
  );
};

// ── 3. KidRouterCollapse — everyone sends work to the same two ─────────────

export const kidRouterCollapseSchema = z.object({
  shares: z.array(z.number()).default([]),
  used: z.string().default('2'),
  total: z.string().default('8'),
});
export type KidRouterCollapseProps = z.infer<typeof kidRouterCollapseSchema>;

export const KidRouterCollapse: React.FC<KidRouterCollapseProps> = ({ shares, used, total }) => {
  const a = useRise(6);
  const punch = useRise(48);
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="but look who actually gets the work" />
      </div>
      <div style={{ position: 'absolute', left: 150, top: 230, opacity: a }}>
        {shares.map((s, i) => (
          <Desk key={i} x={(i % 4) * 196} y={Math.floor(i / 4) * 210}
            label={`specialist ${i + 1}`} share={s} busy={s > 0.01} />
        ))}
      </div>
      {punch > 0.02 ? (
        <div style={{ position: 'absolute', left: 150, right: 130, top: 680, opacity: punch }}>
          <div style={{ fontFamily: S, fontSize: 54, color: CLAUDE.INK, lineHeight: 1.28 }}>
            {used} of the {total} do everything. The rest never get asked.
          </div>
          <div style={{ fontFamily: U, fontSize: 27, color: CLAUDE.INK_SOFT, marginTop: 18 }}>
            We paid for eight specialists and hired two.
          </div>
        </div>
      ) : null}
      <SparkLine text="Whoever is slightly better early gets picked more, so gets better, so gets picked more." delay={58} />
    </Page>
  );
};

// ── 4. KidSpreadWork — forcing the work around ─────────────────────────────

export const kidSpreadWorkSchema = z.object({
  before: z.array(z.number()).default([]),
  after: z.array(z.number()).default([]),
  accBefore: z.string().default(''),
  accAfter: z.string().default(''),
});
export type KidSpreadWorkProps = z.infer<typeof kidSpreadWorkSchema>;

export const KidSpreadWork: React.FC<KidSpreadWorkProps> = ({
  before, after, accBefore, accAfter,
}) => {
  const frame = useCurrentFrame();
  const mix = interpolate(frame, [26, 90], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const now = before.map((b, i) => b + (after[i] - b) * mix);
  const nums = useRise(96);
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="make the rule share the work out" />
      </div>
      <div style={{
        position: 'absolute', left: 150, right: 150, top: 250,
        display: 'flex', alignItems: 'flex-end', gap: 22, height: 330,
      }}>
        {now.map((v, i) => (
          <div key={i} style={{ flex: 1, textAlign: 'center' }}>
            <div style={{ fontFamily: M, fontSize: 24, color: CLAUDE.INK, marginBottom: 8 }}>
              {Math.round(v * 100)}%
            </div>
            <div style={{
              height: Math.max(4, v * 560), borderRadius: '8px 8px 0 0',
              background: v > 0.01 ? CLAUDE.SPARK : CLAUDE.PILL,
            }} />
            <div style={{ fontFamily: U, fontSize: 20, color: CLAUDE.INK_SOFT, marginTop: 10 }}>{i + 1}</div>
          </div>
        ))}
      </div>
      {nums > 0.02 ? (
        <div style={{ position: 'absolute', left: 150, right: 130, top: 700, opacity: nums }}>
          <div style={{ fontFamily: S, fontSize: 46, color: CLAUDE.INK, lineHeight: 1.3 }}>
            Six of the eight now get real work — and it gets better at the job too.
          </div>
          <div style={{ display: 'flex', gap: 60, marginTop: 24 }}>
            <div>
              <div style={{ fontFamily: U, fontSize: 23, color: CLAUDE.INK_SOFT }}>before</div>
              <div style={{ fontFamily: M, fontSize: 42, color: CLAUDE.INK }}>{accBefore}</div>
            </div>
            <div>
              <div style={{ fontFamily: U, fontSize: 23, color: CLAUDE.SEND }}>after</div>
              <div style={{ fontFamily: M, fontSize: 42, color: CLAUDE.SEND }}>{accAfter}</div>
            </div>
          </div>
        </div>
      ) : null}
      <SparkLine text="Nothing about the specialists changed. Only the rule for picking them." delay={104} />
    </Page>
  );
};

// ── 5. KidMoEBoard — the final comparison ──────────────────────────────────

export const kidMoEBoardSchema = z.object({
  rows: z.array(z.object({
    label: z.string(), acc: z.string(), work: z.string(),
    accN: z.number(), workN: z.number(), hero: z.boolean(),
  })).default([]),
});
export type KidMoEBoardProps = z.infer<typeof kidMoEBoardSchema>;

export const KidMoEBoard: React.FC<KidMoEBoardProps> = ({ rows }) => {
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="everything, side by side" />
      </div>
      <div style={{ position: 'absolute', left: 120, right: 120, top: 200 }}>
        <div style={{ display: 'flex', gap: 26, marginBottom: 16, paddingLeft: 360 }}>
          <span style={{ flex: 1, fontFamily: U, fontSize: 21, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            HOW OFTEN RIGHT
          </span>
          <span style={{ flex: 1, fontFamily: U, fontSize: 21, letterSpacing: 2, color: CLAUDE.SEND }}>
            WORK PER QUESTION
          </span>
        </div>
        {rows.map((r, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(8 + i * 14);
          return (
            <div key={i} style={{
              display: 'flex', alignItems: 'center', gap: 26, marginBottom: 22, opacity: t,
              padding: '10px 14px', borderRadius: 9,
              background: r.hero ? '#FBEEE8' : 'transparent',
            }}>
              <span style={{
                width: 330, fontFamily: U, fontSize: 25, color: CLAUDE.INK,
                fontWeight: r.hero ? 600 : 400,
              }}>{r.label}</span>
              <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 14 }}>
                <div style={{ flex: 1, height: 34, background: CLAUDE.PILL, borderRadius: 6, overflow: 'hidden' }}>
                  <div style={{ width: `${r.accN * 100 * t}%`, height: '100%', background: CLAUDE.INK_SOFT, opacity: 0.6 }} />
                </div>
                <span style={{ width: 84, fontFamily: M, fontSize: 25, color: CLAUDE.INK }}>{r.acc}</span>
              </div>
              <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 14 }}>
                <div style={{ flex: 1, height: 34, background: CLAUDE.PILL, borderRadius: 6, overflow: 'hidden' }}>
                  <div style={{
                    width: `${r.workN * 100 * t}%`, height: '100%',
                    background: r.hero ? CLAUDE.SPARK : CLAUDE.GHOST,
                  }} />
                </div>
                <span style={{ width: 110, fontFamily: M, fontSize: 24, color: CLAUDE.INK }}>{r.work}</span>
              </div>
            </div>
          );
        })}
      </div>
      <SparkLine text="Nearly the big brain's answers, for nearly the small brain's effort." delay={90} />
    </Page>
  );
};
