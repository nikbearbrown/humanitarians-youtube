import React from 'react';
import { useCurrentFrame, interpolate } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';
import { useRise, Eyebrow, SparkLine, Page, Card } from './IndexedOrInvisible';
import { Robo } from './KidEval';

/**
 * KidCLIP — the kid-friendly cut of "matching pictures to words".
 *
 * Subject: a from-scratch CLIP notebook. Two encoders put pictures and captions
 * into one shared space; the model learns by matching each picture to its own
 * caption and away from everyone else's. It then classifies things it was never
 * trained to classify — and fails on colour/shape combinations it never saw.
 *
 * PALETTE NOTE: this reel is about recognising colour, so the shape swatches use
 * muted real hues. Everything else stays Claude cream / warm ink / terracotta,
 * and terracotta remains the only UI accent.
 */

const U = CLAUDE_FONT.ui;
const M = CLAUDE_FONT.mono;
const S = CLAUDE_FONT.serif;

// muted stand-ins for the notebook's red/green/blue/purple
const HUE = {
  red: '#C25B4E', green: '#6E8F62', blue: '#5B7A99', purple: '#7E6A91', gold: '#B8894A',
};

const Stage: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg viewBox="0 0 1920 1080" width={1920} height={1080}
    style={{ position: 'absolute', left: 0, top: 0, pointerEvents: 'none' }}>
    {children}
  </svg>
);
const bob = (f: number, a = 5, s = 0.055) => Math.sin(f * s) * a;

/** One little picture: a coloured shape on a card. */
const Shape: React.FC<{
  kind: 'circle' | 'square' | 'triangle' | 'cross'; hue: string; size: number;
}> = ({ kind, hue, size }) => {
  const c = size / 2, r = size * 0.33;
  return (
    <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`}>
      {kind === 'circle' && <circle cx={c} cy={c} r={r} fill={hue} />}
      {kind === 'square' && <rect x={c - r} y={c - r} width={r * 2} height={r * 2} rx={3} fill={hue} />}
      {kind === 'triangle' && <polygon points={`${c},${c - r} ${c + r},${c + r} ${c - r},${c + r}`} fill={hue} />}
      {kind === 'cross' && (
        <g fill={hue}>
          <rect x={c - r * 0.3} y={c - r} width={r * 0.6} height={r * 2} rx={2} />
          <rect x={c - r} y={c - r * 0.3} width={r * 2} height={r * 0.6} rx={2} />
        </g>
      )}
    </svg>
  );
};

// ── 1. KidMatchGrid — the diagonal should be bright ────────────────────────

export const kidMatchGridSchema = z.object({
  startPct: z.string().default('1%'),
  endPct: z.string().default('54%'),
});
export type KidMatchGridProps = z.infer<typeof kidMatchGridSchema>;

const GRID: ['circle' | 'square' | 'triangle' | 'cross', string][] = [
  ['circle', HUE.red], ['square', HUE.blue], ['triangle', HUE.green],
  ['cross', HUE.purple], ['circle', HUE.gold], ['square', HUE.green],
];

export const KidMatchGrid: React.FC<KidMatchGridProps> = ({ startPct, endPct }) => {
  const frame = useCurrentFrame();
  const a = useRise(5);
  const learn = interpolate(frame, [26, 150], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const pct = Math.round(interpolate(learn, [0, 1],
    [parseFloat(startPct), parseFloat(endPct)]));
  const N = GRID.length, cell = 92, x0 = 430, y0 = 250;
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="which caption belongs to which picture?" />
      </div>
      {/* row labels = pictures */}
      {GRID.map(([k, h], i) => (
        <div key={`r${i}`} style={{ position: 'absolute', left: x0 - 96, top: y0 + i * cell, opacity: a }}>
          <Shape kind={k} hue={h} size={74} />
        </div>
      ))}
      {/* the grid */}
      {GRID.map((_, r) => GRID.map((__, c) => {
        const diag = r === c;
        const lit = diag ? learn : Math.max(0, 0.45 - learn * 0.4);
        return (
          <div key={`${r}-${c}`} style={{
            position: 'absolute', left: x0 + c * cell, top: y0 + r * cell,
            width: cell - 8, height: cell - 8, borderRadius: 8,
            background: diag ? CLAUDE.SPARK : CLAUDE.INK_SOFT,
            opacity: a * (0.1 + 0.85 * lit),
          }} />
        );
      }))}
      {/* caption column header */}
      <div style={{
        position: 'absolute', left: x0, top: y0 - 54, width: N * cell,
        fontFamily: U, fontSize: 23, color: CLAUDE.INK_SOFT, letterSpacing: 1.6,
      }}>THE CAPTIONS →</div>

      <div style={{ position: 'absolute', right: 150, top: 330, width: 420 }}>
        <div style={{ fontFamily: U, fontSize: 27, color: CLAUDE.INK_SOFT }}>pairs matched correctly</div>
        <div style={{ fontFamily: M, fontSize: 104, color: CLAUDE.SEND, lineHeight: 1.1 }}>{pct}%</div>
        <div style={{ fontFamily: S, fontSize: 36, color: CLAUDE.INK, marginTop: 26, lineHeight: 1.3 }}>
          Every picture should light up its own caption, and nobody else's.
        </div>
      </div>
      <SparkLine text="Nobody ever told it what a circle is. It only learned what goes with what." delay={160} />
    </Page>
  );
};

// ── 2. KidSameDirection — pointing the same way ────────────────────────────

export const kidSameDirectionSchema = z.object({
  own: z.string().default('0.60'),
  other: z.string().default('0.14'),
});
export type KidSameDirectionProps = z.infer<typeof kidSameDirectionSchema>;

export const KidSameDirection: React.FC<KidSameDirectionProps> = ({ own, other }) => {
  const a = useRise(6);
  const b = useRise(40);
  const dial = (t: number, cx: number, label: string, caption: string, ang: number, hero: boolean) => (
    <>
      <Stage>
        <circle cx={cx} cy={420} r={118} fill={CLAUDE.CARD} stroke={CLAUDE.BORDER} strokeWidth={3} opacity={t} />
        <line x1={cx} y1={420} x2={cx + 100} y2={420} stroke={CLAUDE.INK_SOFT} strokeWidth={8}
          strokeLinecap="round" opacity={t * 0.75} />
        <g transform={`rotate(${-ang * t} ${cx} 420)`}>
          <line x1={cx} y1={420} x2={cx + 100} y2={420}
            stroke={hero ? CLAUDE.SPARK : CLAUDE.GHOST} strokeWidth={8} strokeLinecap="round" opacity={t} />
        </g>
        <circle cx={cx} cy={420} r={13} fill={CLAUDE.INK} opacity={t} />
      </Stage>
      <div style={{
        position: 'absolute', left: cx - 230, top: 580, width: 460, textAlign: 'center', opacity: t,
      }}>
        <div style={{ fontFamily: U, fontSize: 25, color: CLAUDE.INK_SOFT }}>{label}</div>
        <div style={{ fontFamily: M, fontSize: 56, color: hero ? CLAUDE.SEND : CLAUDE.INK, marginTop: 8 }}>
          {caption}
        </div>
      </div>
    </>
  );
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="how close is a picture to a sentence?" />
      </div>
      {dial(a, 620, 'picture vs its own caption', own, 8, true)}
      {dial(b, 1330, 'picture vs somebody else’s', other, 72, false)}
      <div style={{ position: 'absolute', left: 130, right: 130, top: 760 }}>
        <div style={{ fontFamily: S, fontSize: 46, color: CLAUDE.INK, lineHeight: 1.3, opacity: b }}>
          Its own caption points almost the same way. A stranger's points off somewhere else.
        </div>
      </div>
      <SparkLine text="That gap is the whole thing it learned." delay={58} />
    </Page>
  );
};

// ── 3. KidAskAnything — zero-shot ──────────────────────────────────────────

export const kidAskAnythingSchema = z.object({});

export const KidAskAnything: React.FC = () => {
  const frame = useCurrentFrame();
  const a = useRise(5);
  const OPTS = ['a circle', 'a square', 'a triangle', 'a cross'];
  const pick = 2;
  const reveal = useRise(52);
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="now ask it something nobody trained it for" />
      </div>
      <div style={{ position: 'absolute', left: 230, top: 290, opacity: a }}>
        <Card style={{ padding: 30 }}>
          <Shape kind="triangle" hue={HUE.green} size={230} />
        </Card>
        <div style={{ fontFamily: U, fontSize: 25, color: CLAUDE.INK_SOFT, marginTop: 18, textAlign: 'center' }}>
          a picture it has never seen
        </div>
      </div>
      <div style={{ position: 'absolute', left: 740, top: 270, right: 130 }}>
        <div style={{ fontFamily: U, fontSize: 26, color: CLAUDE.INK_SOFT, marginBottom: 20 }}>
          just write the choices as words, and see which fits best
        </div>
        {OPTS.map((o, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(12 + i * 9);
          const win = reveal > 0.3 && i === pick;
          return (
            <div key={o} style={{ marginBottom: 14, opacity: t }}>
              <Card accent={win} style={{
                padding: '20px 26px', display: 'flex', alignItems: 'center', gap: 20,
                background: win ? '#FBEEE8' : CLAUDE.CARD,
              }}>
                <span style={{ fontFamily: M, fontSize: 32, color: CLAUDE.INK, flex: 1 }}>“{o}”</span>
                {win ? (
                  <span style={{ fontFamily: U, fontSize: 26, color: CLAUDE.SEND, fontWeight: 700 }}>
                    best match
                  </span>
                ) : null}
              </Card>
            </div>
          );
        })}
        <div style={{ marginTop: 26, opacity: reveal, fontFamily: S, fontSize: 42, color: CLAUDE.INK, lineHeight: 1.3 }}>
          No list of categories. No retraining. Just words.
        </div>
      </div>
      <Robo x={1700} y={880 + bob(frame)} scale={1.5} frame={frame} happy={reveal > 0.5} />
      <SparkLine text="You can invent a new question at any time, and it will have an answer." delay={64} />
    </Page>
  );
};

// ── 4. KidColorVsShape — the split result ──────────────────────────────────

export const kidColorVsShapeSchema = z.object({
  rows: z.array(z.object({
    label: z.string(), seen: z.number(), held: z.number(),
    seenTxt: z.string(), heldTxt: z.string(), chance: z.number(), chanceTxt: z.string(),
  })).default([]),
});
export type KidColorVsShapeProps = z.infer<typeof kidColorVsShapeSchema>;

export const KidColorVsShape: React.FC<KidColorVsShapeProps> = ({ rows }) => {
  const W = 760;
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="on pictures like the ones it trained on — and on new mixtures" />
      </div>
      <div style={{ position: 'absolute', left: 130, right: 130, top: 210 }}>
        <div style={{ display: 'flex', gap: 30, marginBottom: 18, paddingLeft: 300 }}>
          <span style={{ width: W / 2, fontFamily: U, fontSize: 22, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            MIXTURES IT SAW
          </span>
          <span style={{ fontFamily: U, fontSize: 22, letterSpacing: 2, color: CLAUDE.SEND }}>
            MIXTURES IT NEVER SAW
          </span>
        </div>
        {rows.map((r, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(10 + i * 18);
          const bar = (v: number, txt: string, hero: boolean) => (
            <div style={{ flex: 1 }}>
              <div style={{ height: 46, background: CLAUDE.PILL, borderRadius: 8, overflow: 'hidden', position: 'relative' }}>
                <div style={{
                  width: `${v * 100 * t}%`, height: '100%',
                  background: hero ? CLAUDE.SPARK : CLAUDE.INK_SOFT, opacity: hero ? 1 : 0.65,
                }} />
                <div style={{
                  position: 'absolute', left: `${r.chance * 100}%`, top: 0, bottom: 0,
                  width: 2, background: CLAUDE.GHOST,
                }} />
              </div>
              <div style={{ fontFamily: M, fontSize: 28, color: CLAUDE.INK, marginTop: 8 }}>{txt}</div>
            </div>
          );
          return (
            <div key={r.label} style={{ marginBottom: 40, opacity: t }}>
              <div style={{ display: 'flex', alignItems: 'flex-start', gap: 30 }}>
                <span style={{ width: 270, fontFamily: U, fontSize: 30, color: CLAUDE.INK, paddingTop: 8 }}>
                  {r.label}
                </span>
                {bar(r.seen, r.seenTxt, false)}
                {bar(r.held, r.heldTxt, true)}
              </div>
            </div>
          );
        })}
        <div style={{ fontFamily: U, fontSize: 22, color: CLAUDE.GHOST }}>
          the thin line in each bar is pure guessing
        </div>
      </div>
      <SparkLine text="It really learned colour. It did not really learn shape." delay={70} />
    </Page>
  );
};

// ── 5. KidNewCombo — why it falls apart ────────────────────────────────────

export const kidNewComboSchema = z.object({});

export const KidNewCombo: React.FC = () => {
  const a = useRise(6);
  const b = useRise(34);
  const punch = useRise(66);
  const tile = (kind: 'circle' | 'square', hue: string, label: string, seen: boolean, t: number) => (
    <div style={{ opacity: t, textAlign: 'center' }}>
      <Card accent={!seen} style={{
        padding: 22, background: seen ? CLAUDE.CARD : '#FBEEE8',
        borderStyle: seen ? 'solid' : 'dashed',
      }}>
        <Shape kind={kind} hue={hue} size={150} />
      </Card>
      <div style={{
        fontFamily: U, fontSize: 24, marginTop: 12,
        color: seen ? CLAUDE.INK_SOFT : CLAUDE.SEND,
      }}>{label}</div>
    </div>
  );
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="why it falls apart" />
      </div>
      <div style={{
        position: 'absolute', left: 200, top: 250, display: 'flex', gap: 60, alignItems: 'flex-start',
      }}>
        {tile('circle', HUE.red, 'saw lots of these', true, a)}
        {tile('square', HUE.blue, 'and lots of these', true, a)}
        <div style={{
          alignSelf: 'center', fontFamily: U, fontSize: 46, color: CLAUDE.GHOST, opacity: b,
        }}>→</div>
        {tile('square', HUE.red, 'never saw this one', false, b)}
      </div>
      {punch > 0.02 ? (
        <div style={{ position: 'absolute', left: 200, right: 130, top: 680, opacity: punch }}>
          <div style={{ fontFamily: S, fontSize: 54, color: CLAUDE.INK, lineHeight: 1.28 }}>
            It knows red. It knows square. It cannot put them together.
          </div>
          <div style={{ fontFamily: U, fontSize: 28, color: CLAUDE.INK_SOFT, marginTop: 18 }}>
            Grown-ups call this compositional generalisation, and it is genuinely hard.
          </div>
        </div>
      ) : null}
      <SparkLine text="Learning the mixtures is not the same as learning the ingredients." delay={76} />
    </Page>
  );
};
