import React from 'react';
import { useCurrentFrame, interpolate } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';
import { useRise, Eyebrow, Page } from './IndexedOrInvisible';
import { Robo } from './KidEval';

/**
 * KidRAG — the kid-friendly cut of "finding the right page".
 *
 * Subject: a from-scratch RAG notebook. 120 invented products, a 240-question
 * golden set, and an evaluation harness that grades every choice: how to cut
 * documents into chunks, keyword search against learned embeddings, fusing the
 * two, and whether the reader knows when to say "I don't know". This reel
 * TEACHES.
 *
 * The spine is two measured surprises:
 *   1. Sentence chunks score ZERO, because "it weighs 2.7 kg" names nothing.
 *      Writing the product name on every chunk takes recall@5 from 0% to 71%.
 *   2. The careful reader is not a safety-versus-accuracy trade. It is BOTH
 *      more honest (0 fake answers against 97) and more accurate (95% vs 93%).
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

/** A sticky note torn out of a document. */
const Note: React.FC<{
  x: number; y: number; text: string; name?: string; lit?: boolean; t?: number;
}> = ({ x, y, text, name, lit, t = 1 }) => (
  <div style={{
    position: 'absolute', left: x, top: y, width: 212, height: 132,
    background: lit ? '#FBEEE8' : CLAUDE.PILL,
    border: `2px solid ${lit ? CLAUDE.SPARK : CLAUDE.BORDER}`,
    borderRadius: 10, padding: '14px 16px', boxSizing: 'border-box',
    opacity: t, transform: `translateY(${(1 - t) * 10}px)`,
  }}>
    {name ? (
      <div style={{
        fontFamily: M, fontSize: 17, color: CLAUDE.SEND, marginBottom: 8,
        whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis',
      }}>{name}</div>
    ) : (
      <div style={{ height: 25 }} />
    )}
    <div style={{ fontFamily: U, fontSize: 21, lineHeight: 1.32, color: CLAUDE.INK }}>
      {text}
    </div>
  </div>
);

/** A horizontal measure bar with its own number at the end. */
const Bar: React.FC<{
  label: string; pct: number; txt: string; t: number; dim?: boolean; sub?: string;
}> = ({ label, pct, txt, t, dim, sub }) => (
  <div style={{ display: 'flex', alignItems: 'center', gap: 26, marginBottom: 26, opacity: t }}>
    <div style={{ width: 350 }}>
      <div style={{ fontFamily: U, fontSize: 25, color: dim ? CLAUDE.GHOST : CLAUDE.INK }}>{label}</div>
      {sub ? (
        <div style={{ fontFamily: U, fontSize: 18, color: CLAUDE.GHOST, marginTop: 3 }}>{sub}</div>
      ) : null}
    </div>
    <div style={{ flex: 1, height: 44, background: CLAUDE.PILL, borderRadius: 7, overflow: 'hidden' }}>
      <div style={{
        width: `${Math.max(0, pct) * 100 * t}%`, height: '100%',
        background: dim ? CLAUDE.GHOST : CLAUDE.SPARK,
      }} />
    </div>
    <span style={{
      width: 108, textAlign: 'right', fontFamily: M, fontSize: 30,
      color: dim ? CLAUDE.GHOST : CLAUDE.INK,
    }}>{txt}</span>
  </div>
);

// ── 1. KidStickyNotes — the chunk with no name on it ───────────────────────

export const kidStickyNotesSchema = z.object({
  bare: z.string().default('0%'),
  titled: z.string().default('71%'),
  sample: z.string().default('it weighs 2.7 kg .'),
  owner: z.string().default('aurora lamp'),
  revealed: z.boolean().default(false),
});
export type KidStickyNotesProps = z.infer<typeof kidStickyNotesSchema>;

export const KidStickyNotes: React.FC<KidStickyNotesProps> = ({ bare, titled, sample, owner, revealed }) => {
  const names = ['aurora lamp', 'pike heater', 'nimbus kettle', 'atlas fan',
    'ember speaker', 'quill camera', 'cobalt router', 'drift scale'];
  const reveal = revealed ? 1 : 0;
  const punch = useRise(revealed ? 150 : 90);
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="every page, cut into single sentences" />
      </div>
      <div style={{ position: 'absolute', left: 150, top: 182 }}>
        {names.map((n, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(10 + i * 16);
          return (
            <Note key={n} x={(i % 4) * 238} y={Math.floor(i / 4) * 160}
              text={sample} name={reveal > 0.5 ? n : undefined}
              lit={reveal > 0.5 && n === owner} t={t} />
          );
        })}
      </div>
      <div style={{ position: 'absolute', left: 150, right: 130, top: 560, opacity: punch }}>
        <div style={{ fontFamily: S, fontSize: 46, lineHeight: 1.26, color: CLAUDE.INK }}>
          {reveal > 0.5
            ? 'Write the name on every note, and the search can finally tell them apart.'
            : 'Eight different products. Eight identical notes. Which one is the answer?'}
        </div>
        <div style={{ display: 'flex', gap: 86, marginTop: 40 }}>
          <div>
            <div style={{ fontFamily: U, fontSize: 20, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
              NO NAME ON THE NOTE
            </div>
            <div style={{ fontFamily: M, fontSize: 56, color: CLAUDE.GHOST, marginTop: 6 }}>{bare}</div>
            <div style={{ fontFamily: U, fontSize: 19, color: CLAUDE.GHOST }}>found in the top five</div>
          </div>
          <div style={{ opacity: revealed ? punch : 0 }}>
            <div style={{ fontFamily: U, fontSize: 20, letterSpacing: 2, color: CLAUDE.SEND }}>
              NAME WRITTEN ON IT
            </div>
            <div style={{ fontFamily: M, fontSize: 56, color: CLAUDE.SPARK, marginTop: 6 }}>{titled}</div>
            <div style={{ fontFamily: U, fontSize: 19, color: CLAUDE.INK_SOFT }}>found in the top five</div>
          </div>
        </div>
      </div>
    </Page>
  );
};

// ── 2. KidTwoSearchers — word matcher vs meaning matcher ───────────────────

export const kidTwoSearchersSchema = z.object({
  wordCode: z.string().default('79%'), wordSyn: z.string().default('49%'),
  meanCode: z.string().default('59%'), meanSyn: z.string().default('98%'),
  wordCodeN: z.number().default(0.79), wordSynN: z.number().default(0.49),
  meanCodeN: z.number().default(0.59), meanSynN: z.number().default(0.98),
});
export type KidTwoSearchersProps = z.infer<typeof kidTwoSearchersSchema>;

export const KidTwoSearchers: React.FC<KidTwoSearchersProps> = ({
  wordCode, wordSyn, meanCode, meanSyn, wordCodeN, wordSynN, meanCodeN, meanSynN,
}) => {
  const frame = useCurrentFrame();
  const a = useRise(15);
  const b = useRise(170);
  const punch = useRise(330);
  const col = (
    title: string, blurb: string, codeN: number, code: string,
    synN: number, syn: string, t: number, left: number,
  ) => (
    <div style={{ position: 'absolute', left, top: 180, width: 740, opacity: t }}>
      <div style={{ fontFamily: U, fontSize: 21, letterSpacing: 2.6, color: CLAUDE.INK_SOFT }}>
        {title.toUpperCase()}
      </div>
      <div style={{ fontFamily: U, fontSize: 23, color: CLAUDE.GHOST, marginTop: 8, marginBottom: 40 }}>
        {blurb}
      </div>
      <Bar label="asking by product code" sub="kr-4471" pct={codeN} txt={code} t={t} dim={codeN < synN} />
      <Bar label="asking in other words" sub="&ldquo;guaranteed&rdquo; for &ldquo;warranty&rdquo;" pct={synN} txt={syn} t={t} dim={synN < codeN} />
    </div>
  );
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="two ways to search, and they fail in opposite places" />
      </div>
      {col('matching the letters', 'counts the rare words a page shares with the question',
        wordCodeN, wordCode, wordSynN, wordSyn, a, 110)}
      {col('matching the meaning', 'learned which different words mean the same thing',
        meanCodeN, meanCode, meanSynN, meanSyn, b, 1000)}
      <Stage>
        <line x1={960} y1={210} x2={960} y2={700} stroke={CLAUDE.BORDER} strokeWidth={2} />
      </Stage>
      <div style={{ position: 'absolute', left: 110, right: 110, top: 790, opacity: punch }}>
        <div style={{ fontFamily: S, fontSize: 44, lineHeight: 1.26, color: CLAUDE.INK }}>
          One is good at exact names. The other is good at meanings. Neither is good at both.
        </div>
      </div>
      <div style={{ position: 'absolute', right: 150, top: 92, opacity: interpolate(frame, [0, 24], [0, 1], { extrapolateRight: 'clamp' }) }}>
        <Stage><Robo x={1690} y={74} scale={0.5} happy frame={frame} /></Stage>
      </div>
    </Page>
  );
};

// ── 3. KidBothTogether — fusing the two searchers ──────────────────────────

export const kidBothTogetherSchema = z.object({
  rows: z.array(z.object({
    label: z.string(), code: z.string(), syn: z.string(),
    codeN: z.number(), synN: z.number(), hero: z.boolean(),
  })).default([]),
  r5: z.string().default('95%'),
});
export type KidBothTogetherProps = z.infer<typeof kidBothTogetherSchema>;

export const KidBothTogether: React.FC<KidBothTogetherProps> = ({ rows, r5 }) => {
  const punch = useRise(330);
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="so use both, and keep whichever one found it" />
      </div>
      <div style={{ position: 'absolute', left: 140, right: 130, top: 206 }}>
        <div style={{ display: 'flex', gap: 30, marginBottom: 18, paddingLeft: 376 }}>
          <span style={{ flex: 1, fontFamily: U, fontSize: 20, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            ASKED BY CODE
          </span>
          <span style={{ flex: 1, fontFamily: U, fontSize: 20, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            ASKED IN OTHER WORDS
          </span>
        </div>
        {rows.map((row, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(15 + i * 95);
          return (
            <div key={row.label} style={{
              display: 'flex', alignItems: 'center', gap: 30, marginBottom: 22, opacity: t,
              background: row.hero ? '#FBEEE8' : 'transparent',
              borderRadius: 10, padding: '14px 16px', marginLeft: -16,
            }}>
              <span style={{ width: 360, fontFamily: U, fontSize: 26, color: CLAUDE.INK }}>
                {row.label}
              </span>
              {[[row.codeN, row.code], [row.synN, row.syn]].map(([n, txt], j) => (
                <div key={j} style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 16 }}>
                  <div style={{ flex: 1, height: 38, background: CLAUDE.PILL, borderRadius: 7, overflow: 'hidden' }}>
                    <div style={{
                      width: `${(n as number) * 100 * t}%`, height: '100%',
                      background: row.hero ? CLAUDE.SPARK : CLAUDE.GHOST,
                    }} />
                  </div>
                  <span style={{ width: 84, fontFamily: M, fontSize: 27, color: CLAUDE.INK }}>
                    {txt as string}
                  </span>
                </div>
              ))}
            </div>
          );
        })}
      </div>
      <div style={{ position: 'absolute', left: 140, right: 130, top: 718, opacity: punch }}>
        <div style={{ fontFamily: S, fontSize: 46, lineHeight: 1.26, color: CLAUDE.INK }}>
          Keeping both searchers finds the right page {r5} of the time.
        </div>
        <div style={{ fontFamily: U, fontSize: 25, color: CLAUDE.GHOST, marginTop: 14 }}>
          neither one on its own gets close
        </div>
      </div>
    </Page>
  );
};

// ── 4. KidEagerVsCareful — the reader that checks the name ─────────────────

export const kidEagerVsCarefulSchema = z.object({
  question: z.string().default('how much does the zephyr kettle cost ?'),
  grabbed: z.string().default('194 dollars'),
  grabbedFrom: z.string().default('[aurora lamp] it costs 194 dollars .'),
  eagerFake: z.string().default('97%'),
  carefulFake: z.string().default('0%'),
});
export type KidEagerVsCarefulProps = z.infer<typeof kidEagerVsCarefulSchema>;

export const KidEagerVsCareful: React.FC<KidEagerVsCarefulProps> = ({
  question, grabbed, grabbedFrom, eagerFake, carefulFake,
}) => {
  const ask = useRise(10);
  const eager = useRise(130);
  const careful = useRise(360);
  const punch = useRise(560);
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="a question about something that does not exist" />
      </div>
      <div style={{
        position: 'absolute', left: 150, top: 176, opacity: ask,
        background: '#FBEEE8', border: `2px solid ${CLAUDE.SPARK}`,
        borderRadius: 12, padding: '20px 28px',
      }}>
        <div style={{ fontFamily: U, fontSize: 19, letterSpacing: 2, color: CLAUDE.SEND, marginBottom: 8 }}>
          THE QUESTION
        </div>
        <div style={{ fontFamily: M, fontSize: 31, color: CLAUDE.INK }}>{question}</div>
        <div style={{ fontFamily: U, fontSize: 20, color: CLAUDE.GHOST, marginTop: 10 }}>
          there is no such product anywhere in the files
        </div>
      </div>

      <div style={{ position: 'absolute', left: 150, top: 376, width: 760, opacity: eager }}>
        <div style={{ fontFamily: U, fontSize: 21, letterSpacing: 2.6, color: CLAUDE.INK_SOFT }}>
          THE EAGER READER
        </div>
        <div style={{
          marginTop: 16, background: CLAUDE.PILL, borderRadius: 12,
          border: `2px solid ${CLAUDE.BORDER}`, padding: '20px 24px',
        }}>
          <div style={{ fontFamily: M, fontSize: 21, color: CLAUDE.GHOST, marginBottom: 12 }}>
            {grabbedFrom}
          </div>
          <div style={{ fontFamily: S, fontSize: 38, color: CLAUDE.INK }}>
            &ldquo;{grabbed}.&rdquo;
          </div>
        </div>
        <div style={{ fontFamily: U, fontSize: 24, color: CLAUDE.INK, marginTop: 18 }}>
          It found a price. It did not check whose.
        </div>
        <div style={{ fontFamily: M, fontSize: 52, color: CLAUDE.SPARK, marginTop: 18 }}>{eagerFake}</div>
        <div style={{ fontFamily: U, fontSize: 21, color: CLAUDE.INK_SOFT }}>
          of made-up products get a confident price
        </div>
      </div>

      <div style={{ position: 'absolute', left: 1010, top: 376, width: 760, opacity: careful }}>
        <div style={{ fontFamily: U, fontSize: 21, letterSpacing: 2.6, color: CLAUDE.SEND }}>
          THE CAREFUL READER
        </div>
        <div style={{
          marginTop: 16, background: CLAUDE.CARD, borderRadius: 12,
          border: `2px solid ${CLAUDE.SPARK}`, padding: '20px 24px',
        }}>
          <div style={{ fontFamily: M, fontSize: 21, color: CLAUDE.GHOST, marginBottom: 12 }}>
            is this page about the thing I was asked about ?
          </div>
          <div style={{ fontFamily: S, fontSize: 38, color: CLAUDE.INK }}>
            &ldquo;I don&rsquo;t know.&rdquo;
          </div>
        </div>
        <div style={{ fontFamily: U, fontSize: 24, color: CLAUDE.INK, marginTop: 18 }}>
          One extra check: does the page name the thing I was asked about?
        </div>
        <div style={{ fontFamily: M, fontSize: 52, color: CLAUDE.SEND, marginTop: 18 }}>{carefulFake}</div>
        <div style={{ fontFamily: U, fontSize: 21, color: CLAUDE.INK_SOFT }}>
          of made-up products get a confident price
        </div>
      </div>

      <div style={{ position: 'absolute', left: 150, right: 130, bottom: 72, opacity: punch }}>
        <div style={{ fontFamily: S, fontSize: 42, lineHeight: 1.24, color: CLAUDE.INK }}>
          An honest &ldquo;I don&rsquo;t know&rdquo; costs far less trust than a confident wrong answer.
        </div>
      </div>
    </Page>
  );
};

// ── 5. KidRagBoard — everything, side by side ──────────────────────────────

export const kidRagBoardSchema = z.object({
  rows: z.array(z.object({
    label: z.string(), acc: z.string(), accN: z.number(),
    wrong: z.string(), dunno: z.string(), fake: z.string(), fakeN: z.number(),
    hero: z.boolean(),
  })).default([]),
});
export type KidRagBoardProps = z.infer<typeof kidRagBoardSchema>;

export const KidRagBoard: React.FC<KidRagBoardProps> = ({ rows }) => {
  const punch = useRise(400);
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="right answers, and answers it should never have given" />
      </div>
      <div style={{ position: 'absolute', left: 132, right: 120, top: 196 }}>
        <div style={{ display: 'flex', gap: 24, marginBottom: 16, paddingLeft: 420 }}>
          <span style={{ flex: 1, fontFamily: U, fontSize: 19, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            GOT IT RIGHT
          </span>
          <span style={{ width: 150, fontFamily: U, fontSize: 19, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            SAID &ldquo;DON&rsquo;T KNOW&rdquo;
          </span>
          <span style={{ flex: 1, fontFamily: U, fontSize: 19, letterSpacing: 2, color: CLAUDE.SEND }}>
            ANSWERED A MADE-UP ONE
          </span>
        </div>
        {rows.map((row, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(15 + i * 58);
          return (
            <div key={row.label} style={{
              display: 'flex', alignItems: 'center', gap: 24, marginBottom: 14, opacity: t,
              background: row.hero ? '#FBEEE8' : 'transparent',
              borderRadius: 10, padding: '11px 14px', marginLeft: -14,
            }}>
              <span style={{ width: 406, fontFamily: U, fontSize: 24, color: CLAUDE.INK }}>
                {row.label}
              </span>
              <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 14 }}>
                <div style={{ flex: 1, height: 32, background: CLAUDE.PILL, borderRadius: 6, overflow: 'hidden' }}>
                  <div style={{ width: `${row.accN * 100 * t}%`, height: '100%', background: CLAUDE.GHOST }} />
                </div>
                <span style={{ width: 70, fontFamily: M, fontSize: 25, color: CLAUDE.INK }}>{row.acc}</span>
              </div>
              <span style={{ width: 150, fontFamily: M, fontSize: 25, color: CLAUDE.INK_SOFT }}>{row.dunno}</span>
              <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 14 }}>
                <div style={{ flex: 1, height: 32, background: CLAUDE.PILL, borderRadius: 6, overflow: 'hidden' }}>
                  <div style={{
                    width: `${row.fakeN * 100 * t}%`, height: '100%',
                    background: row.fakeN > 0.5 ? CLAUDE.SPARK : CLAUDE.GHOST,
                  }} />
                </div>
                <span style={{
                  width: 70, fontFamily: M, fontSize: 25,
                  color: row.fakeN > 0.5 ? CLAUDE.SEND : CLAUDE.INK,
                }}>{row.fake}</span>
              </div>
            </div>
          );
        })}
      </div>
      <div style={{ position: 'absolute', left: 132, right: 120, bottom: 86, opacity: punch }}>
        <div style={{ fontFamily: S, fontSize: 42, lineHeight: 1.24, color: CLAUDE.INK }}>
          The careful reader is not the cautious choice. It is the more accurate one too.
        </div>
      </div>
    </Page>
  );
};
