import React from 'react';
import { useCurrentFrame, interpolate } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';
import { useRise, Eyebrow, SparkLine, Page, Card } from './IndexedOrInvisible';
import { Grader } from './EvalCartoon';
import { Robo } from './KidEval';

/**
 * KidSmall — the kid-friendly cut of "making it small".
 *
 * Subject: a from-scratch model-compression notebook covering quantization
 * (with the outlier problem and per-channel fix), quantization-aware training,
 * pruning, and knowledge distillation. This reel TEACHES.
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
const bob = (f: number, a = 5, s = 0.055) => Math.sin(f * s) * a;

// ── 1. KidBitsLadder — rounding, and the cliff ─────────────────────────────

export const kidBitsLadderSchema = z.object({
  rows: z.array(z.object({
    bits: z.string(), kb: z.string(), acc: z.string(), accN: z.number(), cliff: z.boolean(),
  })).default([]),
});
export type KidBitsLadderProps = z.infer<typeof kidBitsLadderSchema>;

export const KidBitsLadder: React.FC<KidBitsLadderProps> = ({ rows }) => {
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="store every number with fewer digits" />
      </div>
      <div style={{ position: 'absolute', left: 130, right: 130, top: 190 }}>
        <div style={{ display: 'flex', gap: 22, marginBottom: 14 }}>
          <span style={{ width: 190, fontFamily: U, fontSize: 21, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>DIGITS KEPT</span>
          <span style={{ width: 180, fontFamily: U, fontSize: 21, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>SIZE</span>
          <span style={{ flex: 1, fontFamily: U, fontSize: 21, letterSpacing: 2, color: CLAUDE.SEND }}>STILL RIGHT THIS OFTEN</span>
        </div>
        {rows.map((r, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(8 + i * 11);
          return (
            <div key={r.bits} style={{
              display: 'flex', alignItems: 'center', gap: 22, marginBottom: 13, opacity: t,
              padding: '9px 14px', borderRadius: 8,
              background: r.cliff ? '#FBEEE8' : 'transparent',
              border: `1px solid ${r.cliff ? CLAUDE.SPARK : 'transparent'}`,
            }}>
              <span style={{ width: 190, fontFamily: M, fontSize: 30, color: CLAUDE.INK }}>{r.bits}</span>
              <span style={{ width: 180, fontFamily: M, fontSize: 25, color: CLAUDE.INK_SOFT }}>{r.kb}</span>
              <div style={{ flex: 1, height: 38, background: CLAUDE.PILL, borderRadius: 7, overflow: 'hidden' }}>
                <div style={{
                  width: `${r.accN * 100 * t}%`, height: '100%',
                  background: r.cliff ? CLAUDE.SPARK : CLAUDE.INK_SOFT, opacity: r.cliff ? 1 : 0.6,
                }} />
              </div>
              <span style={{
                width: 110, textAlign: 'right', fontFamily: M, fontSize: 28,
                color: r.cliff ? CLAUDE.SEND : CLAUDE.INK, fontWeight: r.cliff ? 700 : 400,
              }}>{r.acc}</span>
            </div>
          );
        })}
      </div>
      <SparkLine text="Fine, fine, fine — and then straight off a cliff." delay={90} />
    </Page>
  );
};

// ── 2. KidOneGiant — the outlier wrecks the ruler ──────────────────────────

export const kidOneGiantSchema = z.object({
  normal: z.string().default('0.76'),
  outlier: z.string().default('10.37'),
  perTensor: z.string().default('10.0%'),
  perChannel: z.string().default('72.9%'),
});
export type KidOneGiantProps = z.infer<typeof kidOneGiantSchema>;

export const KidOneGiant: React.FC<KidOneGiantProps> = ({
  normal, outlier, perTensor, perChannel,
}) => {
  const frame = useCurrentFrame();
  const a = useRise(6);
  const squash = useRise(40);
  const fix = useRise(78);
  const N = 14;
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="why it falls off the cliff" />
      </div>
      {/* the weights, one of them enormous */}
      <div style={{
        position: 'absolute', left: 150, top: 250, right: 150, height: 300,
        display: 'flex', alignItems: 'flex-end', gap: 14, opacity: a,
      }}>
        {Array.from({ length: N }, (_, i) => {
          const giant = i === 9;
          const h = giant ? 280 : 20 + (i % 5) * 7;
          const crushed = squash > 0.4 && !giant;
          return (
            <div key={i} style={{ flex: 1, textAlign: 'center' }}>
              <div style={{
                height: crushed ? 4 : h, borderRadius: '6px 6px 0 0',
                background: giant ? CLAUDE.SPARK : CLAUDE.INK_SOFT,
                opacity: giant ? 1 : 0.65,
              }} />
              {giant ? (
                <div style={{ fontFamily: M, fontSize: 22, color: CLAUDE.SEND, marginTop: 8 }}>{outlier}</div>
              ) : null}
            </div>
          );
        })}
      </div>
      <div style={{ position: 'absolute', left: 150, top: 590, fontFamily: U, fontSize: 25, color: CLAUDE.INK_SOFT, opacity: a }}>
        most of the numbers are around {normal} — and one of them is {outlier}
      </div>

      {squash > 0.02 ? (
        <div style={{ position: 'absolute', left: 150, right: 150, top: 660, opacity: squash }}>
          <div style={{ fontFamily: S, fontSize: 46, color: CLAUDE.INK, lineHeight: 1.3 }}>
            Measure them all with one ruler long enough for the giant,
            and every normal number rounds to nothing.
          </div>
        </div>
      ) : null}
      {fix > 0.02 ? (
        <div style={{ position: 'absolute', left: 150, right: 150, top: 830, opacity: fix, display: 'flex', gap: 70 }}>
          <div>
            <div style={{ fontFamily: U, fontSize: 23, color: CLAUDE.INK_SOFT }}>one ruler for everything</div>
            <div style={{ fontFamily: M, fontSize: 44, color: CLAUDE.GHOST }}>{perTensor}</div>
          </div>
          <div>
            <div style={{ fontFamily: U, fontSize: 23, color: CLAUDE.SEND }}>a ruler per row</div>
            <div style={{ fontFamily: M, fontSize: 44, color: CLAUDE.SEND }}>{perChannel}</div>
          </div>
        </div>
      ) : null}
      <SparkLine text="One oversized number, and everything else gets crushed flat." delay={88} />
    </Page>
  );
};

// ── 3. KidCutBranches — pruning ────────────────────────────────────────────

export const kidCutBranchesSchema = z.object({
  rows: z.array(z.object({
    pct: z.string(), before: z.string(), after: z.string(),
    beforeN: z.number(), afterN: z.number(), bad: z.boolean(),
  })).default([]),
});
export type KidCutBranchesProps = z.infer<typeof kidCutBranchesSchema>;

export const KidCutBranches: React.FC<KidCutBranchesProps> = ({ rows }) => {
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="or: throw numbers away entirely" />
      </div>
      <div style={{ position: 'absolute', left: 130, right: 130, top: 200 }}>
        <div style={{ display: 'flex', gap: 24, marginBottom: 14, paddingLeft: 280 }}>
          <span style={{ flex: 1, fontFamily: U, fontSize: 21, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            STRAIGHT AFTER CUTTING
          </span>
          <span style={{ flex: 1, fontFamily: U, fontSize: 21, letterSpacing: 2, color: CLAUDE.SEND }}>
            AFTER A LITTLE PRACTICE
          </span>
        </div>
        {rows.map((r, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(9 + i * 13);
          const bar = (v: number, txt: string, warm: boolean) => (
            <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 14 }}>
              <div style={{ flex: 1, height: 34, background: CLAUDE.PILL, borderRadius: 6, overflow: 'hidden' }}>
                <div style={{
                  width: `${v * 100 * t}%`, height: '100%',
                  background: warm ? CLAUDE.SPARK : CLAUDE.INK_SOFT, opacity: warm ? 1 : 0.55,
                }} />
              </div>
              <span style={{ width: 88, fontFamily: M, fontSize: 25, color: CLAUDE.INK }}>{txt}</span>
            </div>
          );
          return (
            <div key={r.pct} style={{
              display: 'flex', alignItems: 'center', gap: 24, marginBottom: 18, opacity: t,
              padding: '8px 12px', borderRadius: 8,
              background: r.bad ? '#FBEEE8' : 'transparent',
            }}>
              <span style={{ width: 256, fontFamily: U, fontSize: 26, color: CLAUDE.INK }}>
                throw away {r.pct}
              </span>
              {bar(r.beforeN, r.before, false)}
              {bar(r.afterN, r.after, true)}
            </div>
          );
        })}
      </div>
      <SparkLine text="It survives losing half of itself. It does not survive losing almost all of it." delay={84} />
    </Page>
  );
};

// ── 4. KidTeacherStudent — distillation ────────────────────────────────────

export const kidTeacherStudentSchema = z.object({
  studentParams: z.string().default('3,434'),
  shrink: z.string().default('92x'),
  realOnly: z.string().default('39.5%'),
  fromTeacher: z.string().default('70.5%'),
  teacher: z.string().default('74.0%'),
});
export type KidTeacherStudentProps = z.infer<typeof kidTeacherStudentSchema>;

export const KidTeacherStudent: React.FC<KidTeacherStudentProps> = ({
  studentParams, shrink, realOnly, fromTeacher, teacher,
}) => {
  const frame = useCurrentFrame();
  const a = useRise(6);
  const b = useRise(40);
  const punch = useRise(76);
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="or: get a big one to teach a small one" />
      </div>
      <Stage><Grader x={330} y={370} scale={1.9} mood="pleased" /></Stage>
      <div style={{
        position: 'absolute', left: 180, top: 530, width: 310, textAlign: 'center', opacity: a,
      }}>
        <div style={{ fontFamily: U, fontSize: 26, fontWeight: 600, color: CLAUDE.INK }}>THE TEACHER</div>
        <div style={{ fontFamily: M, fontSize: 36, color: CLAUDE.INK, marginTop: 8 }}>{teacher}</div>
      </div>
      <Robo x={820} y={380 + bob(frame)} scale={1.6} frame={frame} happy={b > 0.5} />
      <div style={{
        position: 'absolute', left: 670, top: 530, width: 310, textAlign: 'center', opacity: b,
      }}>
        <div style={{ fontFamily: U, fontSize: 26, fontWeight: 600, color: CLAUDE.INK }}>THE STUDENT</div>
        <div style={{ fontFamily: U, fontSize: 23, color: CLAUDE.INK_SOFT, marginTop: 8 }}>
          {studentParams} numbers · {shrink} smaller
        </div>
      </div>

      {punch > 0.02 ? (
        <div style={{ position: 'absolute', left: 1080, top: 280, right: 130, opacity: punch }}>
          <div style={{ marginBottom: 30 }}>
            <div style={{ fontFamily: U, fontSize: 25, color: CLAUDE.INK_SOFT }}>
              taught from a few real answers
            </div>
            <div style={{ fontFamily: M, fontSize: 64, color: CLAUDE.GHOST }}>{realOnly}</div>
          </div>
          <div>
            <div style={{ fontFamily: U, fontSize: 25, color: CLAUDE.SEND }}>
              taught by copying the teacher
            </div>
            <div style={{ fontFamily: M, fontSize: 64, color: CLAUDE.SEND }}>{fromTeacher}</div>
          </div>
          <div style={{ fontFamily: S, fontSize: 40, color: CLAUDE.INK, marginTop: 34, lineHeight: 1.3 }}>
            The teacher's answers were worth more than the real ones.
          </div>
        </div>
      ) : null}
      <SparkLine text="Same student, same size, same practice time. Only the answer sheet changed." delay={86} />
    </Page>
  );
};

// ── 5. KidFinalSizes — the compression board ───────────────────────────────

export const kidFinalSizesSchema = z.object({
  rows: z.array(z.object({
    label: z.string(), size: z.string(), shrink: z.string(), acc: z.string(),
    sizeN: z.number(), hero: z.boolean(),
  })).default([]),
});
export type KidFinalSizesProps = z.infer<typeof kidFinalSizesSchema>;

export const KidFinalSizes: React.FC<KidFinalSizesProps> = ({ rows }) => {
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="how small, and what it cost" />
      </div>
      <div style={{ position: 'absolute', left: 120, right: 120, top: 210 }}>
        <div style={{ display: 'flex', gap: 24, marginBottom: 16, paddingLeft: 350 }}>
          <span style={{ flex: 1, fontFamily: U, fontSize: 21, letterSpacing: 2, color: CLAUDE.SEND }}>
            HOW BIG IT IS NOW
          </span>
          <span style={{ width: 130, fontFamily: U, fontSize: 21, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            STILL RIGHT
          </span>
        </div>
        {rows.map((r, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(8 + i * 13);
          return (
            <div key={i} style={{
              display: 'flex', alignItems: 'center', gap: 24, marginBottom: 20, opacity: t,
              padding: '10px 14px', borderRadius: 9,
              background: r.hero ? '#FBEEE8' : 'transparent',
            }}>
              <span style={{
                width: 320, fontFamily: U, fontSize: 25, color: CLAUDE.INK,
                fontWeight: r.hero ? 600 : 400,
              }}>{r.label}</span>
              <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 16 }}>
                <div style={{ flex: 1, height: 36, background: CLAUDE.PILL, borderRadius: 6, overflow: 'hidden' }}>
                  <div style={{
                    width: `${Math.max(0.6, r.sizeN * 100) * t}%`, height: '100%',
                    background: r.hero ? CLAUDE.SPARK : CLAUDE.INK_SOFT, opacity: r.hero ? 1 : 0.55,
                  }} />
                </div>
                <span style={{ width: 150, fontFamily: M, fontSize: 24, color: CLAUDE.INK }}>{r.size}</span>
                <span style={{ width: 80, fontFamily: U, fontSize: 22, color: CLAUDE.GHOST }}>{r.shrink}</span>
              </div>
              <span style={{ width: 130, textAlign: 'right', fontFamily: M, fontSize: 27, color: CLAUDE.INK }}>
                {r.acc}
              </span>
            </div>
          );
        })}
      </div>
      <SparkLine text="Every one of these is a trade. None of them is free." delay={90} />
    </Page>
  );
};
