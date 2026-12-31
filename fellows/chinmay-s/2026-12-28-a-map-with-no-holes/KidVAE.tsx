import React from 'react';
import { useCurrentFrame, interpolate } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';
import { useRise, useGlide, useCycle, useStagger, useSpreadDelay, useFocus, Eyebrow, Page } from './IndexedOrInvisible';
import { Robo } from './KidEval';

/**
 * KidVAE — the kid-friendly cut of "a map with no holes".
 *
 * Subject: a from-scratch variational autoencoder notebook. Blobs on a 16x16
 * grid controlled by exactly three hidden factors, a plain autoencoder and a
 * VAE given the same 8-dimensional bottleneck, then a beta sweep. This reel
 * TEACHES.
 *
 * The spine is that the tidier map is the WORSE copier and the only usable
 * one:
 *   - The plain autoencoder rebuilds more sharply (pixel error 0.0026 against
 *     0.0086) and still cannot generate: its random draws land 0.072 from any
 *     real picture, against the VAE's 0.023.
 *   - Turning the tidiness up has a sweet spot and a cliff. At beta 4 each
 *     factor gets its own dial (0.99 / 0.99 / 0.96). At beta 8 size is simply
 *     dropped (0.35) and the rebuild error nearly doubles again.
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

/** A soft blob, the notebook's data. `bad` makes it a double/smeared one. */
const Blob: React.FC<{
  x: number; y: number; r?: number; t?: number; bad?: number;
}> = ({ x, y, r = 34, t = 1, bad = 0 }) => (
  <g opacity={t}>
    <circle cx={x} cy={y} r={r} fill={CLAUDE.SPARK} opacity={0.22} />
    <circle cx={x} cy={y} r={r * 0.62} fill={CLAUDE.SPARK} opacity={0.55} />
    <circle cx={x} cy={y} r={r * 0.3} fill={CLAUDE.SEND} opacity={0.9} />
    {bad > 0 && (
      <>
        <circle cx={x + 30 * bad} cy={y - 18 * bad} r={r * 0.7} fill={CLAUDE.SPARK} opacity={0.2 * bad} />
        <circle cx={x - 26 * bad} cy={y + 22 * bad} r={r * 0.5} fill={CLAUDE.SPARK} opacity={0.16 * bad} />
      </>
    )}
  </g>
);

// ── 1. KidSqueezeAndRebuild — the autoencoder ──────────────────────────────

export const kidSqueezeAndRebuildSchema = z.object({
  eyebrow: z.string().default('SQUEEZE, THEN REBUILD'),
  nFactors: z.number().default(3),
  slots: z.number().default(8),
  beatSeconds: z.number().optional(),
});

export const KidSqueezeAndRebuild: React.FC<z.infer<typeof kidSqueezeAndRebuildSchema>> =
  ({ eyebrow, nFactors, slots }) => {

    const frame = useCurrentFrame();
    const left = useRise(16);
    const squeeze = useGlide(0.14, 0.44);    // the picture is pressed down slowly
    const rebuild = useGlide(0.46, 0.76);    // and drawn back out just as slowly
    const facts = useGlide(0.72, 0.82);
    const punch = useGlide(0.88, 0.96);

    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <Stage>
          <rect x={200} y={330} width={240} height={240} rx={14}
            fill={CLAUDE.CARD} stroke={CLAUDE.BORDER} strokeWidth={2} opacity={left} />
          <Blob x={320} y={450} r={56} t={left} />

          {Array.from({ length: slots }, (_, i) => {
            const t = useStagger(i, 8, 0.16, 0.46);
            const k = Math.min(t, squeeze);
            return (
              <rect key={i} x={860} y={330 + i * 32} width={180} height={22} rx={5}
                fill={i < nFactors ? CLAUDE.SPARK : CLAUDE.PILL}
                stroke={CLAUDE.BORDER} strokeWidth={1.4} opacity={k} />
            );
          })}

          <rect x={1460} y={330} width={240} height={240} rx={14}
            fill={CLAUDE.CARD} stroke={CLAUDE.BORDER} strokeWidth={2} opacity={rebuild} />
          <Blob x={1580} y={450} r={56} t={rebuild} />

          <line x1={460} y1={450} x2={840} y2={450} stroke={CLAUDE.BORDER}
            strokeWidth={2.4} opacity={squeeze} markerEnd="" />
          <line x1={1060} y1={450} x2={1440} y2={450} stroke={CLAUDE.BORDER}
            strokeWidth={2.4} opacity={rebuild} />
        </Stage>
        <div style={{
          position: 'absolute', left: 200, top: 290, fontFamily: U, fontSize: 24,
          color: CLAUDE.INK_SOFT, opacity: left,
        }}>a picture</div>
        <div style={{
          position: 'absolute', left: 860, top: 290, fontFamily: U, fontSize: 24,
          color: CLAUDE.INK_SOFT, opacity: squeeze,
        }}>{slots} numbers</div>
        <div style={{
          position: 'absolute', left: 1460, top: 290, fontFamily: U, fontSize: 24,
          color: CLAUDE.INK_SOFT, opacity: rebuild,
        }}>the same picture back</div>
        <div style={{
          position: 'absolute', left: 860, top: 620, width: 460, opacity: facts,
        }}>
          <div style={{ fontFamily: U, fontSize: 25, color: CLAUDE.SEND }}>
            but only {nFactors} things ever change
          </div>
          <div style={{ fontFamily: U, fontSize: 22, color: CLAUDE.INK_SOFT, marginTop: 8 }}>
            how far across &middot; how far up &middot; how big
          </div>
        </div>
        <Punch t={punch}>
          It gets {slots} numbers to describe {nFactors} things. Nobody tells it that.
        </Punch>
        <Robo x={1790} y={900} scale={0.58} frame={frame} />
      </Page>
    );
  };

// ── 2. KidHolesInTheMap — why the plain one cannot draw ────────────────────

export const kidHolesInTheMapSchema = z.object({
  eyebrow: z.string().default('NOW DRAW ME A NEW ONE'),
  aeDist: z.string(),
  vaeDist: z.string(),
  beatSeconds: z.number().optional(),
});

export const KidHolesInTheMap: React.FC<z.infer<typeof kidHolesInTheMapSchema>> =
  ({ eyebrow, aeDist, vaeDist }) => {

    const frame = useCurrentFrame();
    const maps = useRise(16);
    const poke = useGlide(0.18, 0.34);
    // the poke wanders the map rather than sitting on one spot: "poke anywhere"
    // is the claim, so the marker keeps moving while the voice makes it
    const tour = useGlide(0.20, 0.82, false);
    const draw = useGlide(0.48, 0.76);
    const nums = useGlide(0.74, 0.84);
    const punch = useGlide(0.88, 0.96);

    // scattered, clumpy codes on the left; a tidy disc on the right
    const rnd = (s: number) => {
      const x = Math.sin(s * 127.1) * 43758.5453;
      return x - Math.floor(x);
    };
    const clumps = [[-0.6, 0.5], [0.55, -0.1], [0.1, 0.75], [-0.3, -0.6]];

    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <Stage>
          {/* left panel */}
          <rect x={200} y={250} width={520} height={440} rx={14}
            fill={CLAUDE.CARD} stroke={CLAUDE.BORDER} strokeWidth={2} opacity={maps} />
          {Array.from({ length: 150 }, (_, i) => {
            const c = clumps[i % 4];
            const px = 460 + (c[0] + (rnd(i) - 0.5) * 0.36) * 230;
            const py = 470 + (c[1] + (rnd(i + 99) - 0.5) * 0.36) * 190;
            return <circle key={i} cx={px} cy={py} r={3.4} fill={CLAUDE.GHOST} opacity={maps} />;
          })}
          {/* right panel */}
          <rect x={1200} y={250} width={520} height={440} rx={14}
            fill={CLAUDE.CARD} stroke={CLAUDE.BORDER} strokeWidth={2} opacity={maps} />
          {Array.from({ length: 150 }, (_, i) => {
            const a = rnd(i + 7) * Math.PI * 2;
            const rr = Math.sqrt(rnd(i + 31)) * 180;
            return (
              <circle key={i} cx={1460 + Math.cos(a) * rr} cy={470 + Math.sin(a) * rr * 0.82}
                r={3.4} fill={CLAUDE.SPARK} opacity={maps * 0.75} />
            );
          })}
          <ellipse cx={1460} cy={470} rx={185} ry={152} fill="none"
            stroke={CLAUDE.SEND} strokeWidth={2.4} strokeDasharray="8 7" opacity={maps} />

          {/* poke a random spot */}
          {poke > 0.2 && (() => {
            const SPOTS = [[-0.62, -0.42], [0.3, 0.52], [-0.1, 0.1], [0.58, -0.5],
                           [-0.45, 0.62], [0.12, -0.68]];
            const u = tour * (SPOTS.length - 1);
            const k = Math.min(SPOTS.length - 2, Math.floor(u));
            const m = u - k;
            const ox = SPOTS[k][0] + (SPOTS[k + 1][0] - SPOTS[k][0]) * m;
            const oy = SPOTS[k][1] + (SPOTS[k + 1][1] - SPOTS[k][1]) * m;
            const r = 13 * poke * (1 + 0.35 * Math.sin(m * Math.PI));
            return (
              <>
                <circle cx={460 + ox * 230} cy={470 + oy * 190} r={r} fill="none"
                  stroke={CLAUDE.INK} strokeWidth={3} opacity={poke} />
                <circle cx={1460 + ox * 175} cy={470 + oy * 145} r={r} fill="none"
                  stroke={CLAUDE.INK} strokeWidth={3} opacity={poke} />
              </>
            );
          })()}
          {/* what comes out */}
          <Blob x={460} y={820} r={44} t={draw} bad={draw} />
          <Blob x={1460} y={820} r={44} t={draw} />
        </Stage>
        <div style={{
          position: 'absolute', left: 200, top: 205, fontFamily: U, fontSize: 25,
          color: CLAUDE.INK_SOFT, opacity: maps,
        }}>plain squeezer: clumps and gaps</div>
        <div style={{
          position: 'absolute', left: 1200, top: 205, fontFamily: U, fontSize: 25,
          color: CLAUDE.SEND, opacity: maps,
        }}>tidy version: one round blob of codes</div>
        <div style={{
          position: 'absolute', left: 200, top: 880, width: 520, textAlign: 'center',
          opacity: nums,
        }}>
          <div style={{ fontFamily: M, fontSize: 48, color: CLAUDE.INK_SOFT }}>{aeDist}</div>
          <div style={{ fontFamily: U, fontSize: 21, color: CLAUDE.GHOST }}>
            how far from anything real
          </div>
        </div>
        <div style={{
          position: 'absolute', left: 1200, top: 880, width: 520, textAlign: 'center',
          opacity: nums,
        }}>
          <div style={{ fontFamily: M, fontSize: 48, color: CLAUDE.SPARK }}>{vaeDist}</div>
          <div style={{ fontFamily: U, fontSize: 21, color: CLAUDE.GHOST }}>
            lower is more like a real picture
          </div>
        </div>
        <Punch t={punch}>
          Poke a gap and you get a smudge. There are no gaps on the right.
        </Punch>
      </Page>
    );
  };

// ── 3. KidCloudNotPoint — the one change that fixes it ─────────────────────

export const kidCloudNotPointSchema = z.object({
  eyebrow: z.string().default('ONE CHANGE'),
  tax: z.string().default(''),
  beatSeconds: z.number().optional(),
});

export const KidCloudNotPoint: React.FC<z.infer<typeof kidCloudNotPointSchema>> =
  ({ eyebrow, tax }) => {

    const frame = useCurrentFrame();
    const dots = useRise(16);
    const clouds = useGlide(0.22, 0.52);    // each dot blooms into a cloud
    const overlap = useGlide(0.54, 0.84);   // and the clouds drift into one another
    const punch = useGlide(0.88, 0.96);

    const pts = [[560, 420], [760, 560], [620, 640], [860, 420], [700, 330]];
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <Stage>
          {pts.map((p, i) => {
            const t = useStagger(i, pts.length, 0.04, 0.22);
            const k = Math.min(t, dots);
            const grow = clouds * (1 + overlap * 0.85);
            return (
              <g key={i}>
                {clouds > 0.05 && (
                  <circle cx={p[0]} cy={p[1]} r={86 * grow}
                    fill={CLAUDE.SPARK} opacity={0.14 * clouds} />
                )}
                <circle cx={p[0]} cy={p[1]} r={9} fill={CLAUDE.SEND} opacity={k} />
              </g>
            );
          })}
        </Stage>
        <div style={{
          position: 'absolute', left: 1120, top: 300, width: 660,
        }}>
          <div style={{
            fontFamily: S, fontSize: 38, color: CLAUDE.INK, opacity: dots, lineHeight: 1.35,
          }}>
            Before: each picture gets one exact spot on the map.
          </div>
          <div style={{
            fontFamily: S, fontSize: 38, color: CLAUDE.SEND, opacity: clouds,
            marginTop: 34, lineHeight: 1.35,
          }}>
            After: each picture gets a little cloud &mdash; somewhere about here, give or take this much.
          </div>
          {tax ? (
            <div style={{
              fontFamily: U, fontSize: 25, color: CLAUDE.INK_SOFT, opacity: overlap,
              marginTop: 40, borderLeft: `4px solid ${CLAUDE.SPARK}`, paddingLeft: 18,
            }}>{tax}</div>
          ) : null}
        </div>
        <Punch t={punch}>
          Make the clouds overlap and there is nowhere left on the map that means nothing.
        </Punch>
        <Robo x={300} y={900} scale={0.6} happy={punch > 0.5} frame={frame} />
      </Page>
    );
  };

// ── 4. KidTidinessDial — the beta sweep ────────────────────────────────────

export const kidTidinessDialSchema = z.object({
  eyebrow: z.string().default('HOW TIDY IS TOO TIDY?'),
  factors: z.array(z.string()),
  rows: z.array(z.object({
    beta: z.string(),
    err: z.string(),
    corrs: z.array(z.number()),
    delay: z.number(),
    verdict: z.string(),
    sweet: z.boolean(),
    dropped: z.number(),
  })),
  beatSeconds: z.number().optional(),
});

export const KidTidinessDial: React.FC<z.infer<typeof kidTidinessDialSchema>> =
  ({ eyebrow, factors, rows }) => {
    const head = useRise(14);
    const punch = useGlide(0.84, 0.94);
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <div style={{ position: 'absolute', left: 120, top: 190, right: 120 }}>
          <div style={{
            display: 'flex', gap: 22, opacity: head, paddingBottom: 12,
            borderBottom: `2px solid ${CLAUDE.BORDER}`,
            fontFamily: U, fontSize: 19, letterSpacing: 2, textTransform: 'uppercase',
            color: CLAUDE.GHOST,
          }}>
            <div style={{ width: 190 }}>tidiness</div>
            <div style={{ width: 190 }}>rebuild error</div>
            {factors.map((f, i) => (
              <div key={i} style={{ flex: 1, textAlign: 'center' }}>{f}</div>
            ))}
            <div style={{ width: 300 }} />
          </div>
          {rows.map((r, i) => {
            const t = useSpreadDelay(r.delay, Math.max(1, ...rows.map((x) => x.delay)), 0.07, 0.74);
            const f = useFocus(i, rows.length);
            return (
              <div key={i} style={{
                display: 'flex', gap: 22, alignItems: 'center', padding: '26px 0',
                borderBottom: `1px solid ${CLAUDE.BORDER}`,
                background: r.sweet ? '#FBEEE8' : `rgba(217,119,87,${0.11 * f})`,
                opacity: t,
                transform: `translateY(${(1 - t) * 12}px) translateX(${f * 14}px)`,
              }}>
                <div style={{
                  width: 190, fontFamily: M, fontSize: 32,
                  color: r.sweet ? CLAUDE.SEND : CLAUDE.INK, paddingLeft: r.sweet ? 12 : 0,
                }}>{r.beta}</div>
                <div style={{
                  width: 190, fontFamily: M, fontSize: 27, color: CLAUDE.INK_SOFT,
                }}>{r.err}</div>
                {r.corrs.map((c, k) => {
                  const dead = k === r.dropped;
                  return (
                    <div key={k} style={{ flex: 1, textAlign: 'center' }}>
                      <div style={{
                        fontFamily: M, fontSize: 36,
                        color: dead ? CLAUDE.GHOST : (c >= 0.95 ? CLAUDE.SPARK : CLAUDE.INK_SOFT),
                        fontWeight: c >= 0.95 ? 600 : 400,
                      }}>{c.toFixed(2)}</div>
                      <div style={{
                        margin: '7px auto 0', width: 92, height: 9, borderRadius: 5,
                        background: CLAUDE.PILL, overflow: 'hidden',
                      }}>
                        <div style={{
                          width: `${c * 100 * t}%`, height: '100%',
                          background: dead ? CLAUDE.GHOST : CLAUDE.SPARK,
                        }} />
                      </div>
                    </div>
                  );
                })}
                <div style={{
                  width: 300, fontFamily: U, fontSize: 22,
                  color: r.sweet ? CLAUDE.SEND : CLAUDE.INK_SOFT,
                }}>{r.verdict}</div>
              </div>
            );
          })}
        </div>
        <Punch t={punch}>
          Squeeze a little and every dial means one thing. Squeeze harder and it throws a dial away.
        </Punch>
      </Page>
    );
  };

// ── 5. KidVAEBoard — the verdict board ─────────────────────────────────────

export const kidVAEBoardSchema = z.object({
  // the two columns are NOT always plain-vs-tidy: the cliff beat compares two
  // tidiness settings against each other, so the headers have to follow the data
  leftHead: z.string().default('plain squeezer'),
  rightHead: z.string().default('tidy version'),
  eyebrow: z.string().default('WHAT THE NOTEBOOK FOUND'),
  rows: z.array(z.object({
    label: z.string(),
    plain: z.string(),
    tidy: z.string(),
    winner: z.string(),
    delay: z.number(),
  })),
  beatSeconds: z.number().optional(),
});

export const KidVAEBoard: React.FC<z.infer<typeof kidVAEBoardSchema>> =
  ({ eyebrow, rows, leftHead, rightHead }) => {
    const head = useRise(14);
    const punch = useGlide(0.84, 0.94);
    return (
      <Page>
        <div style={{ position: 'absolute', left: 96, top: 72 }}>
          <Eyebrow text={eyebrow} delay={6} />
        </div>
        <div style={{ position: 'absolute', left: 120, top: 200, right: 120 }}>
          <div style={{
            display: 'flex', gap: 24, opacity: head, paddingBottom: 14,
            borderBottom: `2px solid ${CLAUDE.BORDER}`,
            fontFamily: U, fontSize: 20, letterSpacing: 2.2, textTransform: 'uppercase',
            color: CLAUDE.GHOST,
          }}>
            <div style={{ flex: 1 }} />
            <div style={{ width: 280, textAlign: 'center' }}>{leftHead}</div>
            <div style={{ width: 280, textAlign: 'center' }}>{rightHead}</div>
          </div>
          {rows.map((r, i) => {
            const t = useSpreadDelay(r.delay, Math.max(1, ...rows.map((x) => x.delay)), 0.07, 0.74);
            const f = useFocus(i, rows.length);
            const plainWins = r.winner === 'plain';
            return (
              <div key={i} style={{
                display: 'flex', gap: 24, alignItems: 'center', padding: '26px 0',
                borderBottom: `1px solid ${CLAUDE.BORDER}`,
                background: `rgba(217,119,87,${0.11 * f})`,
                opacity: t,
                transform: `translateY(${(1 - t) * 12}px) translateX(${f * 14}px)`,
              }}>
                <div style={{ flex: 1, fontFamily: U, fontSize: 28, color: CLAUDE.INK }}>
                  {r.label}
                </div>
                <div style={{
                  width: 280, textAlign: 'center', fontFamily: M, fontSize: 34,
                  color: plainWins ? CLAUDE.SPARK : CLAUDE.INK_SOFT,
                  fontWeight: plainWins ? 600 : 400,
                }}>{r.plain}</div>
                <div style={{
                  width: 280, textAlign: 'center', fontFamily: M, fontSize: 34,
                  color: !plainWins ? CLAUDE.SPARK : CLAUDE.INK_SOFT,
                  fontWeight: !plainWins ? 600 : 400,
                }}>{r.tidy}</div>
              </div>
            );
          })}
        </div>
        <Punch t={punch}>
          The sharper copier is the one that cannot draw. Those are the same fact.
        </Punch>
      </Page>
    );
  };
