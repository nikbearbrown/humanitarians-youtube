import React from 'react';
import { useCurrentFrame, interpolate } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';
import { useRise, Eyebrow, SparkLine, Page, Card } from './IndexedOrInvisible';
import { Robo } from './KidEval';

/**
 * KidLoRA — the kid-friendly cut of "the sticker".
 *
 * Subject: a from-scratch LoRA notebook. A small GPT is pretrained on restaurant
 * reviews, then adapted to hotel complaints by full fine-tuning and by LoRA at
 * several ranks. The notebook's honest surprise: LoRA did NOT forget less here,
 * contradicting the large-model literature, and it says so plainly.
 *
 * Claude palette only: cream, warm ink, one terracotta.
 */

const U = CLAUDE_FONT.ui;
const M = CLAUDE_FONT.mono;
const S = CLAUDE_FONT.serif;

const bob = (f: number, a = 5, s = 0.055) => Math.sin(f * s) * a;

// ── 1. KidTwoStyles — the old job and the new one ──────────────────────────

export const kidTwoStylesSchema = z.object({
  nExamples: z.string().default('300'),
});
export type KidTwoStylesProps = z.infer<typeof kidTwoStylesSchema>;

export const KidTwoStyles: React.FC<KidTwoStylesProps> = ({ nExamples }) => {
  const frame = useCurrentFrame();
  const a = useRise(6);
  const b = useRise(32);
  const panel = (t: number, x: number, title: string, lines: string[], accent: boolean, note: string) => (
    <div style={{ position: 'absolute', left: x, top: 240, width: 740, opacity: t }}>
      <div style={{
        fontFamily: U, fontSize: 24, letterSpacing: 2,
        color: accent ? CLAUDE.SEND : CLAUDE.INK_SOFT, marginBottom: 16,
      }}>{title}</div>
      {lines.map((l, i) => (
        <div key={i} style={{ marginBottom: 12 }}>
          <Card accent={accent} style={{
            padding: '20px 24px', background: accent ? '#FBEEE8' : CLAUDE.CARD,
          }}>
            <span style={{ fontFamily: M, fontSize: 24, color: CLAUDE.INK }}>{l}</span>
          </Card>
        </div>
      ))}
      <div style={{ fontFamily: U, fontSize: 25, color: CLAUDE.INK_SOFT, marginTop: 18 }}>{note}</div>
    </div>
  );
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="it is good at one thing. we want a second thing." />
      </div>
      {panel(a, 130, 'WHAT IT ALREADY WRITES', [
        'the soup was very cold .',
        'the staff was friendly .',
      ], false, 'it has seen thousands of these')}
      {panel(b, 1000, 'WHAT WE WANT INSTEAD', [
        'i asked for a towel but the clerk was rude .',
        'the room smelled musty .',
      ], true, `and we have only ${nExamples} of these`)}
      <SparkLine text="A different style, a different vocabulary, and barely any examples." delay={46} />
    </Page>
  );
};

// ── 2. KidRepaintVsSticker — two ways to change it ─────────────────────────

export const kidRepaintVsStickerSchema = z.object({
  total: z.string().default('109,751'),
  adapter: z.string().default('2,167'),
  pct: z.string().default('2.0%'),
});
export type KidRepaintVsStickerProps = z.infer<typeof kidRepaintVsStickerSchema>;

export const KidRepaintVsSticker: React.FC<KidRepaintVsStickerProps> = ({ total, adapter, pct }) => {
  const frame = useCurrentFrame();
  const a = useRise(6);
  const b = useRise(38);
  const COLS = 26, ROWS = 14;
  const dot = (changed: boolean, k: number) => (
    <div key={k} style={{
      width: 15, height: 15, borderRadius: 3,
      background: changed ? CLAUDE.SPARK : CLAUDE.PILL,
    }} />
  );
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="two ways to teach it the new style" />
      </div>
      {/* left: repaint everything */}
      <div style={{ position: 'absolute', left: 130, top: 230, width: 720, opacity: a }}>
        <div style={{ fontFamily: U, fontSize: 25, letterSpacing: 2, color: CLAUDE.INK_SOFT, marginBottom: 16 }}>
          CHANGE EVERY NUMBER
        </div>
        <div style={{ display: 'grid', gridTemplateColumns: `repeat(${COLS}, 1fr)`, gap: 5, width: 640 }}>
          {Array.from({ length: COLS * ROWS }, (_, k) => dot(true, k))}
        </div>
        <div style={{ fontFamily: M, fontSize: 40, color: CLAUDE.INK, marginTop: 20 }}>{total}</div>
        <div style={{ fontFamily: U, fontSize: 23, color: CLAUDE.INK_SOFT }}>numbers retrained</div>
      </div>
      {/* right: freeze + sticker */}
      <div style={{ position: 'absolute', left: 1030, top: 230, width: 720, opacity: b }}>
        <div style={{ fontFamily: U, fontSize: 25, letterSpacing: 2, color: CLAUDE.SEND, marginBottom: 16 }}>
          FREEZE IT, ADD A STICKER
        </div>
        <div style={{ display: 'grid', gridTemplateColumns: `repeat(${COLS}, 1fr)`, gap: 5, width: 640 }}>
          {Array.from({ length: COLS * ROWS }, (_, k) => dot(k % 48 === 0, k))}
        </div>
        <div style={{ fontFamily: M, fontSize: 40, color: CLAUDE.SEND, marginTop: 20 }}>{adapter}</div>
        <div style={{ fontFamily: U, fontSize: 23, color: CLAUDE.INK_SOFT }}>numbers trained — about {pct}</div>
      </div>
      <div style={{ position: 'absolute', left: 130, right: 130, top: 790, opacity: b }}>
        <div style={{ fontFamily: S, fontSize: 46, color: CLAUDE.INK, lineHeight: 1.3 }}>
          You never change the machine. You add something small on top of it.
        </div>
      </div>
      <SparkLine text="Everything underneath stays frozen. Only the sticker ever learns." delay={52} />
    </Page>
  );
};

// ── 3. KidPeelOff — swap it, remove it, get the original back ──────────────

export const kidPeelOffSchema = z.object({
  kb: z.string().default('33.9 KB'),
  modelKb: z.string().default('214 KB'),
  diff: z.string().default('1.29e-05'),
});
export type KidPeelOffProps = z.infer<typeof kidPeelOffSchema>;

export const KidPeelOff: React.FC<KidPeelOffProps> = ({ kb, modelKb, diff }) => {
  const frame = useCurrentFrame();
  const rows: [string, string, boolean][] = [
    ['no sticker', 'the dessert was very great . the food was awful .', false],
    ['sticker on', 'i asked for a towel but the clerk was awful .', true],
    ['sticker off again', 'the dessert was very great . the food was awful .', false],
  ];
  const last = useRise(62);
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="the part that makes it worth doing" />
      </div>
      <div style={{ position: 'absolute', left: 150, right: 130, top: 220 }}>
        {rows.map(([label, text, on], i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(10 + i * 20);
          return (
            <div key={i} style={{ marginBottom: 26, opacity: t }}>
              <div style={{
                fontFamily: U, fontSize: 23, letterSpacing: 2,
                color: on ? CLAUDE.SEND : CLAUDE.INK_SOFT, marginBottom: 10,
              }}>{label.toUpperCase()}</div>
              <Card accent={on} style={{ padding: '22px 26px', background: on ? '#FBEEE8' : CLAUDE.CARD }}>
                <span style={{ fontFamily: M, fontSize: 26, color: CLAUDE.INK }}>{text}</span>
              </Card>
            </div>
          );
        })}
      </div>
      {last > 0.02 ? (
        <div style={{ position: 'absolute', left: 150, right: 130, top: 680, opacity: last }}>
          <div style={{ fontFamily: S, fontSize: 48, color: CLAUDE.INK, lineHeight: 1.3 }}>
            Take the sticker off and the first machine is exactly back. Not nearly. Exactly.
          </div>
          <div style={{ display: 'flex', gap: 60, marginTop: 26 }}>
            <div>
              <div style={{ fontFamily: M, fontSize: 36, color: CLAUDE.SEND }}>{kb}</div>
              <div style={{ fontFamily: U, fontSize: 22, color: CLAUDE.INK_SOFT }}>one sticker</div>
            </div>
            <div>
              <div style={{ fontFamily: M, fontSize: 36, color: CLAUDE.INK }}>{modelKb}</div>
              <div style={{ fontFamily: U, fontSize: 22, color: CLAUDE.INK_SOFT }}>the whole machine</div>
            </div>
          </div>
        </div>
      ) : null}
      <Robo x={1700} y={430 + bob(frame)} scale={1.5} frame={frame} happy={last > 0.4} />
      <SparkLine text="One machine underneath. As many stickers as you have jobs." delay={70} />
    </Page>
  );
};

// ── 4. KidForgettingSurprise — the result that did not go to plan ──────────

export const kidForgettingSurpriseSchema = z.object({
  rows: z.array(z.object({
    label: z.string(), newJob: z.string(), oldJob: z.string(),
    newN: z.number(), oldN: z.number(), hero: z.boolean(),
  })).default([]),
  baseline: z.string().default('0.993'),
});
export type KidForgettingSurpriseProps = z.infer<typeof kidForgettingSurpriseSchema>;

export const KidForgettingSurprise: React.FC<KidForgettingSurpriseProps> = ({ rows, baseline }) => {
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="did the sticker protect the old skill?" />
      </div>
      <div style={{ position: 'absolute', left: 130, right: 130, top: 190 }}>
        <div style={{ display: 'flex', gap: 24, marginBottom: 14, paddingLeft: 330 }}>
          <span style={{ flex: 1, fontFamily: U, fontSize: 21, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>
            LEARNED THE NEW STYLE
          </span>
          <span style={{ flex: 1, fontFamily: U, fontSize: 21, letterSpacing: 2, color: CLAUDE.SEND }}>
            FORGOT THE OLD ONE  (lower is better)
          </span>
        </div>
        {rows.map((r, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(8 + i * 13);
          const bar = (v: number, txt: string, warm: boolean) => (
            <div style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 14 }}>
              <div style={{ flex: 1, height: 34, background: CLAUDE.PILL, borderRadius: 6, overflow: 'hidden' }}>
                <div style={{
                  width: `${Math.min(1, v) * 100 * t}%`, height: '100%',
                  background: warm ? CLAUDE.SPARK : CLAUDE.INK_SOFT, opacity: warm ? 1 : 0.6,
                }} />
              </div>
              <span style={{ width: 86, fontFamily: M, fontSize: 24, color: CLAUDE.INK }}>{txt}</span>
            </div>
          );
          return (
            <div key={i} style={{
              display: 'flex', alignItems: 'center', gap: 24, marginBottom: 16, opacity: t,
              padding: '10px 14px', borderRadius: 8,
              background: r.hero ? '#FBEEE8' : 'transparent',
            }}>
              <span style={{
                width: 300, fontFamily: U, fontSize: 25,
                color: CLAUDE.INK, fontWeight: r.hero ? 600 : 400,
              }}>{r.label}</span>
              {bar(r.newN, r.newJob, false)}
              {bar(r.oldN, r.oldJob, true)}
            </div>
          );
        })}
        <div style={{ fontFamily: U, fontSize: 23, color: CLAUDE.GHOST, marginTop: 14 }}>
          before any of this, the old skill scored {baseline}
        </div>
      </div>
      <SparkLine text="Every sticker forgot MORE than retraining everything. That is not what was supposed to happen." delay={84} />
    </Page>
  );
};

// ── 5. KidWherePlaced — placement trade-off ────────────────────────────────

export const kidWherePlacedSchema = z.object({
  rows: z.array(z.object({
    label: z.string(), learn: z.string(), forget: z.string(),
    learnN: z.number(), forgetN: z.number(), note: z.string(),
  })).default([]),
});
export type KidWherePlacedProps = z.infer<typeof kidWherePlacedSchema>;

export const KidWherePlaced: React.FC<KidWherePlacedProps> = ({ rows }) => {
  return (
    <Page>
      <div style={{ position: 'absolute', left: 96, top: 74 }}>
        <Eyebrow text="where you stick it changes everything" />
      </div>
      <div style={{ position: 'absolute', left: 130, right: 130, top: 230 }}>
        {rows.map((r, i) => {
          // eslint-disable-next-line react-hooks/rules-of-hooks
          const t = useRise(10 + i * 18);
          return (
            <div key={i} style={{ marginBottom: 40, opacity: t }}>
              <div style={{ display: 'flex', alignItems: 'baseline', gap: 18, marginBottom: 12 }}>
                <span style={{ fontFamily: U, fontSize: 30, fontWeight: 600, color: CLAUDE.INK }}>{r.label}</span>
                <span style={{ fontFamily: U, fontSize: 23, color: CLAUDE.GHOST }}>{r.note}</span>
              </div>
              <div style={{ display: 'flex', gap: 40 }}>
                <div style={{ flex: 1 }}>
                  <div style={{ fontFamily: U, fontSize: 21, color: CLAUDE.INK_SOFT }}>learned the new style</div>
                  <div style={{ height: 30, background: CLAUDE.PILL, borderRadius: 6, overflow: 'hidden', marginTop: 6 }}>
                    <div style={{ width: `${r.learnN * 100 * t}%`, height: '100%', background: CLAUDE.INK_SOFT, opacity: 0.6 }} />
                  </div>
                  <div style={{ fontFamily: M, fontSize: 26, color: CLAUDE.INK, marginTop: 6 }}>{r.learn}</div>
                </div>
                <div style={{ flex: 1 }}>
                  <div style={{ fontFamily: U, fontSize: 21, color: CLAUDE.SEND }}>forgot the old one</div>
                  <div style={{ height: 30, background: CLAUDE.PILL, borderRadius: 6, overflow: 'hidden', marginTop: 6 }}>
                    <div style={{ width: `${r.forgetN * 100 * t}%`, height: '100%', background: CLAUDE.SPARK }} />
                  </div>
                  <div style={{ fontFamily: M, fontSize: 26, color: CLAUDE.INK, marginTop: 6 }}>{r.forget}</div>
                </div>
              </div>
            </div>
          );
        })}
      </div>
      <SparkLine text="The one that learned best forgot most. There is no free placement." delay={76} />
    </Page>
  );
};
