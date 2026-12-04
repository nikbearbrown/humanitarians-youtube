import React from 'react';
import { useCurrentFrame, interpolate } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';
import { useRise, Eyebrow, SparkLine, Page, Card } from './IndexedOrInvisible';
import { Grader } from './EvalCartoon';
import { Robo } from './KidEval';

/**
 * KidGAN — the kid-friendly cut of "a forger and a detective".
 *
 * Subject: a from-scratch GAN notebook. Two networks play a game; the notebook
 * deliberately runs both classic failure modes (the saturating loss, and mode
 * collapse) and shows one real fix. This reel TEACHES.
 *
 * Cast continuity: the Grader plays the detective, Robo plays the forger.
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

/** deterministic jitter so dots stay put between frames */
const jit = (i: number, k: number) => {
  const s = Math.sin(i * 91.7 + k * 47.3) * 43758.5453;
  return (s - Math.floor(s)) * 2 - 1;
};

// ── 1. KidForgerGame — the whole idea in two characters ────────────────────

export const kidForgerGameSchema = z.object({});

export const KidForgerGame: React.FC = () => {
  const frame = useCurrentFrame();
  const a = useRise(5);
  const b = useRise(26);
  const loop = (frame * 0.016) % 1;
  const noteX = 560 + Math.sin(loop * Math.PI * 2) * 300;
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="two machines, one game" />
      </div>
      <Robo x={420} y={430} scale={2.1} frame={frame} happy />
      <Stage><Grader x={1480} y={430} scale={2.1} mood="stern" /></Stage>
      {/* the passed note */}
      <div style={{
        position: 'absolute', left: noteX + 330, top: 400, opacity: a,
        transform: `rotate(${Math.sin(loop * Math.PI * 4) * 7}deg)`,
      }}>
        <Card accent style={{ padding: '14px 20px', background: '#FBEEE8' }}>
          <span style={{ fontFamily: M, fontSize: 22, color: CLAUDE.SEND }}>a fake</span>
        </Card>
      </div>
      <div style={{ position: 'absolute', left: 250, top: 640, width: 380, textAlign: 'center', opacity: a }}>
        <div style={{ fontFamily: U, fontSize: 30, fontWeight: 600, color: CLAUDE.INK }}>THE FORGER</div>
        <div style={{ fontFamily: U, fontSize: 24, color: CLAUDE.INK_SOFT, marginTop: 8 }}>
          makes things up, and wants them believed
        </div>
      </div>
      <div style={{ position: 'absolute', left: 1300, top: 640, width: 380, textAlign: 'center', opacity: b }}>
        <div style={{ fontFamily: U, fontSize: 30, fontWeight: 600, color: CLAUDE.INK }}>THE DETECTIVE</div>
        <div style={{ fontFamily: U, fontSize: 24, color: CLAUDE.INK_SOFT, marginTop: 8 }}>
          decides: real, or made up?
        </div>
      </div>
      <div style={{ position: 'absolute', left: 130, right: 130, top: 810, opacity: b }}>
        <div style={{ fontFamily: S, fontSize: 48, color: CLAUDE.INK, lineHeight: 1.3, textAlign: 'center' }}>
          Neither one is ever told what the real thing looks like. Only who won.
        </div>
      </div>
      <SparkLine text="They get good by trying to beat each other. That is the entire method." delay={42} />
    </Page>
  );
};

// ── 2. KidEightBlobs — coverage climbing ───────────────────────────────────

export const kidEightBlobsSchema = z.object({
  endModes: z.string().default('8'),
  endQuality: z.string().default('91%'),
});
export type KidEightBlobsProps = z.infer<typeof kidEightBlobsSchema>;

const BLOBS = Array.from({ length: 8 }, (_, i) => {
  const a = (i / 8) * Math.PI * 2;
  return [Math.cos(a), Math.sin(a)] as [number, number];
});

export const KidEightBlobs: React.FC<KidEightBlobsProps> = ({ endModes, endQuality }) => {
  const frame = useCurrentFrame();
  const prog = interpolate(frame, [22, 150], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const found = Math.min(8, Math.floor(prog * 8.6));
  const cx = 640, cy = 520, R = 265;
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="the thing it has to learn to copy" />
      </div>
      <Stage>
        {BLOBS.map(([x, y], i) => (
          <circle key={`t${i}`} cx={cx + x * R} cy={cy + y * R} r={46}
            fill="none" stroke={CLAUDE.BORDER} strokeWidth={3} strokeDasharray="5 6" />
        ))}
        {BLOBS.map(([x, y], i) => {
          if (i >= found) return null;
          return Array.from({ length: 22 }, (_, k) => (
            <circle key={`d${i}-${k}`}
              cx={cx + x * R + jit(i * 31 + k, 1) * 36}
              cy={cy + y * R + jit(i * 31 + k, 2) * 36}
              r={5} fill={CLAUDE.SPARK} opacity={0.75} />
          ));
        })}
      </Stage>
      <div style={{ position: 'absolute', right: 150, top: 330, width: 430 }}>
        <div style={{ fontFamily: U, fontSize: 27, color: CLAUDE.INK_SOFT }}>clumps it has found</div>
        <div style={{ fontFamily: M, fontSize: 108, color: CLAUDE.SEND, lineHeight: 1.1 }}>
          {found}<span style={{ fontSize: 50, color: CLAUDE.GHOST }}> / 8</span>
        </div>
        <div style={{ height: 24 }} />
        <div style={{ fontFamily: U, fontSize: 27, color: CLAUDE.INK_SOFT }}>how convincing they look</div>
        <div style={{ fontFamily: M, fontSize: 72, color: CLAUDE.INK }}>
          {Math.round(prog * parseFloat(endQuality))}%
        </div>
      </div>
      <SparkLine text="Eight clumps of dots. Copy them, without ever being shown them." delay={160} />
    </Page>
  );
};

// ── 3. KidOnlyOnePainting — mode collapse ──────────────────────────────────

export const kidOnlyOnePaintingSchema = z.object({});

export const KidOnlyOnePainting: React.FC = () => {
  const frame = useCurrentFrame();
  const a = useRise(6);
  const punch = useRise(54);
  const cx = 560, cy = 470, R = 215;
  const beat = Math.floor((frame * 0.03) % 8);
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="the famous way it goes wrong" />
      </div>
      <Stage>
        {BLOBS.map(([x, y], i) => (
          <circle key={`t${i}`} cx={cx + x * R} cy={cy + y * R} r={38}
            fill="none" stroke={CLAUDE.BORDER} strokeWidth={3} strokeDasharray="5 6" opacity={a} />
        ))}
        {Array.from({ length: 40 }, (_, k) => {
          const [x, y] = BLOBS[beat];
          return (
            <circle key={k}
              cx={cx + x * R + jit(k, 3) * 32}
              cy={cy + y * R + jit(k, 4) * 32}
              r={5} fill={CLAUDE.SPARK} opacity={0.8 * a} />
          );
        })}
      </Stage>
      <div style={{ position: 'absolute', left: 1020, top: 290, right: 130 }}>
        <Card style={{ padding: '28px 32px', opacity: a }}>
          <div style={{ fontFamily: U, fontSize: 24, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            THE FORGER'S REASONING
          </div>
          <div style={{ fontFamily: S, fontSize: 40, color: CLAUDE.INK, marginTop: 14, lineHeight: 1.3 }}>
            “This one fools the detective. So I will only ever make this one.”
          </div>
        </Card>
        {punch > 0.02 ? (
          <div style={{ marginTop: 34, opacity: punch }}>
            <div style={{ fontFamily: S, fontSize: 46, color: CLAUDE.INK, lineHeight: 1.3 }}>
              And it is not wrong. Nothing ever asked it for variety.
            </div>
            <div style={{ fontFamily: U, fontSize: 27, color: CLAUDE.INK_SOFT, marginTop: 16 }}>
              Every fake is judged on its own, one at a time. Never as a set.
            </div>
          </div>
        ) : null}
      </div>
      <SparkLine text="Grown-ups call this mode collapse. It is a rule problem, not a brain problem." delay={64} />
    </Page>
  );
};

// ── 4. KidStackOfFakes — the minibatch-std fix ─────────────────────────────

export const kidStackOfFakesSchema = z.object({
  plainModes: z.string().default('7.6'),
  fixModes: z.string().default('8.0'),
  plainQ: z.string().default('84%'),
  fixQ: z.string().default('86%'),
});
export type KidStackOfFakesProps = z.infer<typeof kidStackOfFakesSchema>;

export const KidStackOfFakes: React.FC<KidStackOfFakesProps> = ({
  plainModes, fixModes, plainQ, fixQ,
}) => {
  const frame = useCurrentFrame();
  const a = useRise(6);
  const b = useRise(34);
  const nums = useRise(60);
  const card = (t: number, x: number, title: string, same: boolean) => (
    <div style={{ position: 'absolute', left: x, top: 240, width: 520, opacity: t }}>
      <div style={{
        fontFamily: U, fontSize: 23, letterSpacing: 2,
        color: same ? CLAUDE.INK_SOFT : CLAUDE.SEND, marginBottom: 16,
      }}>{title}</div>
      <div style={{ display: 'flex', flexWrap: 'wrap', gap: 10 }}>
        {Array.from({ length: 12 }, (_, i) => {
          const idx = same ? 0 : i % 8;
          const [bx, by] = BLOBS[idx];
          return (
            <div key={i} style={{
              width: 112, height: 90, borderRadius: 8,
              background: CLAUDE.CARD, border: `1px solid ${CLAUDE.BORDER}`,
              position: 'relative', overflow: 'hidden',
            }}>
              {Array.from({ length: 10 }, (_, k) => (
                <div key={k} style={{
                  position: 'absolute',
                  left: 56 + bx * 26 + jit(i * 13 + k, 5) * 11,
                  top: 45 + by * 22 + jit(i * 13 + k, 6) * 10,
                  width: 6, height: 6, borderRadius: 3, background: CLAUDE.SPARK, opacity: 0.8,
                }} />
              ))}
            </div>
          );
        })}
      </div>
    </div>
  );
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="one small fix — show the detective the whole pile" />
      </div>
      {card(a, 150, 'A COLLAPSED PILE — ALL THE SAME', true)}
      {card(b, 760, 'A HEALTHY PILE — ALL DIFFERENT', false)}
      <Stage><Grader x={1680} y={430} scale={1.7} mood={b > 0.5 ? 'pleased' : 'stern'} /></Stage>

      {nums > 0.02 ? (
        <div style={{ position: 'absolute', left: 150, right: 130, top: 700, opacity: nums }}>
          <div style={{ fontFamily: S, fontSize: 44, color: CLAUDE.INK, lineHeight: 1.3 }}>
            Let the detective judge a whole pile at once, not one fake at a time.
          </div>
          <div style={{ display: 'flex', gap: 70, marginTop: 28 }}>
            <div>
              <div style={{ fontFamily: U, fontSize: 24, color: CLAUDE.INK_SOFT }}>before the fix</div>
              <div style={{ fontFamily: M, fontSize: 48, color: CLAUDE.INK }}>{plainModes} / 8</div>
              <div style={{ fontFamily: U, fontSize: 22, color: CLAUDE.GHOST }}>clumps · {plainQ} convincing</div>
            </div>
            <div>
              <div style={{ fontFamily: U, fontSize: 24, color: CLAUDE.SEND }}>after the fix</div>
              <div style={{ fontFamily: M, fontSize: 48, color: CLAUDE.SEND }}>{fixModes} / 8</div>
              <div style={{ fontFamily: U, fontSize: 22, color: CLAUDE.GHOST }}>clumps · {fixQ} convincing</div>
            </div>
          </div>
        </div>
      ) : null}
      <SparkLine text="A modest, real improvement on an easy problem. Not a cure." delay={70} />
    </Page>
  );
};

// ── 5. KidHardShape — the ring it stops drawing ────────────────────────────

export const kidHardShapeSchema = z.object({
  counts: z.array(z.object({ name: z.string(), n: z.number(), txt: z.string() })).default([]),
});
export type KidHardShapeProps = z.infer<typeof kidHardShapeSchema>;

const ShapeIcon: React.FC<{ kind: string; size: number; dim?: boolean }> = ({ kind, size, dim }) => {
  const c = size / 2, r = size * 0.32;
  const col = dim ? CLAUDE.GHOST : CLAUDE.INK;
  return (
    <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`}>
      {kind === 'square' && <rect x={c - r} y={c - r} width={r * 2} height={r * 2} rx={3} fill={col} />}
      {kind === 'cross' && (
        <g fill={col}>
          <rect x={c - r * 0.3} y={c - r} width={r * 0.6} height={r * 2} rx={2} />
          <rect x={c - r} y={c - r * 0.3} width={r * 2} height={r * 0.6} rx={2} />
        </g>
      )}
      {kind === 'ring' && <circle cx={c} cy={c} r={r} fill="none" stroke={col} strokeWidth={size * 0.1} />}
    </svg>
  );
};

export const KidHardShape: React.FC<KidHardShapeProps> = ({ counts }) => {
  const punch = useRise(62);
  const max = Math.max(1, ...counts.map((c) => c.n));
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="the same problem, on pictures" />
      </div>
      <div style={{ position: 'absolute', left: 150, right: 130, top: 220 }}>
        {counts.map((c, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(10 + i * 16);
          const weak = c.n < max * 0.35;
          return (
            <div key={c.name} style={{
              display: 'flex', alignItems: 'center', gap: 28, marginBottom: 34, opacity: t,
            }}>
              <ShapeIcon kind={c.name} size={86} dim={weak} />
              <span style={{ width: 150, fontFamily: U, fontSize: 28, color: weak ? CLAUDE.GHOST : CLAUDE.INK }}>
                {/^(s|x|z|ch|sh)$/.test(c.name.slice(-2)) || /[sxz]$/.test(c.name) ? `${c.name}es` : `${c.name}s`}
              </span>
              <div style={{ flex: 1, height: 52, background: CLAUDE.PILL, borderRadius: 8, overflow: 'hidden' }}>
                <div style={{
                  width: `${(c.n / max) * 100 * t}%`, height: '100%',
                  background: weak ? CLAUDE.GHOST : CLAUDE.SPARK,
                }} />
              </div>
              <span style={{ width: 120, textAlign: 'right', fontFamily: M, fontSize: 34, color: CLAUDE.INK }}>
                {c.txt}
              </span>
            </div>
          );
        })}
      </div>
      {punch > 0.02 ? (
        <div style={{ position: 'absolute', left: 150, right: 130, top: 660, opacity: punch }}>
          <div style={{ fontFamily: S, fontSize: 50, color: CLAUDE.INK, lineHeight: 1.3 }}>
            Rings are the hardest to draw. So it mostly stopped drawing them.
          </div>
          <div style={{ fontFamily: U, fontSize: 27, color: CLAUDE.INK_SOFT, marginTop: 16 }}>
            Even though a third of everything it was shown was a ring.
          </div>
        </div>
      ) : null}
      <SparkLine text="It found it easier to fool the detective with the shapes it already draws well." delay={72} />
    </Page>
  );
};
