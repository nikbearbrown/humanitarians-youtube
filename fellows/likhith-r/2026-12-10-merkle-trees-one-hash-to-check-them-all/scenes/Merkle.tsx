/**
 * Merkle.tsx — reel-local, DUAL-ASPECT Remotion components for claude-hai-merkle-trees
 * ("Merkle Trees: One Hash to Check Them All", @HumanitariansAI). Layman cut: one idea per beat.
 *
 * Same contract as Rsa.tsx / RsaLayman.tsx (stage helpers from JevExplainer.tsx): one component per
 * pattern, registered twice (<Name> 1920×1080, <Name>916 1080×1920), laid out natively for each aspect,
 * every motion a pure function of progress, conformed via `durationSeconds`. Every hash and number from
 * OUR run comes from ./merkleData.ts, GENERATED from the reel's evidence/merkle.json
 * (hashlib SHA-256 + numpy, seed 1979). Dates, versions and RFC numbers are citations (FACTCHECK.md).
 *
 * GATE T lessons baked in: hashes sit in FILLED chips (white on INK / ACC_TEXT / SIB); drawn tiles,
 * grid cells and connectors use #888273 / #B9B3A3 (more than 48 RGB from INK and MUTE, so never "text");
 * accent fills use ACC_TEXT, never SPARK.
 *
 *   MerkleHook   — B02: millions of files → one 64-character fingerprint; one byte changes it. How?
 *   MerkleHash   — B03: SHA-256 avalanche: Merkle vs Merkld, 147 of 256 bits; our run's 1,000-trial mean
 *   MerkleBuild  — B04: 8 blocks → 8 leaf hashes → 4 → 2 → the Merkle root; Merkle 1979 patent / CRYPTO '87
 *   MerkleTamper — B05: one byte in block 5 → 4 of 15 hashes change; walk down from the root to find it
 *   MerkleProof  — B06: inclusion proof = 3 sibling hashes; ⌈log₂ n⌉ table: 10 / 20 / 30 hashes
 *   MerkleUses   — B07: Git (Merkle DAG), Bitcoin (root in every block header), Certificate Transparency
 *   MerkleCatch  — B08: SHAttered SHA-1 collision (2017); Git 2.13 detection, 2.29 SHA-256, 3.0 default planned
 *   MerkleTruth  — B09: a verified block can still be false: unchanged ≠ true
 */
import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { z } from 'zod';
import { CLAUDE } from './tokens/claude';
import { SERIF, SANS, MONO, ACC_TEXT, ramp, ease, useStage, durMeta, Bug, Title, Spark } from './JevExplainer';
import type { Stage } from './JevExplainer';
import { h, fmt, lerp, rise, mi, mn, mo, Pill, Arrow, Padlock, Box, EqCard, PyChip } from './Rsa';
import { MK } from './merkleData';

const TILE = '#888273';   // drawn tiles / unflipped bits: mid neutral, not "text" to GATE T, decent contrast
const WIRE = '#B9B3A3';   // tree connectors
const SIB = '#2F6690';    // proof siblings: cool blue, far from INK, MUTE and the accent
const SOFT_ACC = '#F2C2B0';
const hex4 = (s: string) => s.slice(0, 4);

// ===========================================================================
// the tree (levels 0 = leaves … 3 = root), shared by B04–B06
// ===========================================================================
type TreeProps = {
  st: Stage; x: number; y: number; w: number; h: number;
  cw: number; ch: number; fs: number;
  show?: (k: number, i: number) => number;
  fill?: (k: number, i: number) => string;
  text?: (k: number, i: number) => string;
  hot?: (k: number, i: number) => boolean;       // edge from (k,i) up to its parent drawn in accent
  dim?: (k: number, i: number) => number;
  tileA?: (i: number) => number;
  tileFill?: (i: number) => string;
  tileW: number; tileH: number;
  marker?: { k: number; i: number; a: number } | null;
};
const treeGeom = (p: Pick<TreeProps, 'x' | 'y' | 'w' | 'h' | 'ch' | 'tileH'>) => {
  const usable = p.h - p.tileH - 26;
  const rowY = (k: number) => p.y + (usable - p.ch) * (1 - k / 3);
  const cx = (k: number, i: number) => p.x + (p.w / 8) * (2 ** k) * (i + 0.5);
  return { usable, rowY, cx, tileY: p.y + usable + 26 };
};
const Tree: React.FC<TreeProps> = (p) => {
  const { st, cw, ch, fs } = p;
  const g = treeGeom(p);
  const show = p.show ?? (() => 1);
  const fill = p.fill ?? (() => CLAUDE.INK);
  const text = p.text ?? ((k: number, i: number) => (k === 3 ? MK.levels[k][i].slice(0, 8) : hex4(MK.levels[k][i])));
  const dim = p.dim ?? (() => 1);
  const W = st.P ? 1080 : 1920, H = st.P ? 1920 : 1080;
  const nodes: React.ReactNode[] = [];
  const edges: React.ReactNode[] = [];
  for (let k = 0; k < 4; k++) {
    const n = 8 >> k;
    for (let i = 0; i < n; i++) {
      const a = show(k, i);
      const w = k === 3 ? cw * 1.75 : cw;
      if (k < 3) {
        const pa = show(k + 1, i >> 1);
        const ea = Math.min(a, pa);
        if (ea > 0) {
          const hot = p.hot?.(k, i);
          edges.push(<line key={`e${k}${i}`} x1={g.cx(k, i)} y1={g.rowY(k)} x2={g.cx(k + 1, i >> 1)} y2={g.rowY(k + 1) + ch}
            stroke={hot ? ACC_TEXT : WIRE} strokeWidth={hot ? 7 : 5} strokeLinecap="round" opacity={ea} />);
        }
      }
      if (a <= 0) continue;
      nodes.push(
        <div key={`n${k}${i}`} style={{
          position: 'absolute', left: g.cx(k, i) - w / 2, top: g.rowY(k), width: w, height: ch, boxSizing: 'border-box',
          borderRadius: 12, background: fill(k, i), display: 'flex', alignItems: 'center', justifyContent: 'center',
          fontFamily: MONO, fontSize: fs, color: CLAUDE.CARD, opacity: a * dim(k, i), transform: `scale(${0.85 + 0.15 * a})`,
        }}>{text(k, i)}</div>,
      );
    }
  }
  const tiles: React.ReactNode[] = [];
  if (p.tileA) {
    for (let i = 0; i < 8; i++) {
      const a = p.tileA(i);
      if (a <= 0) continue;
      if (show(0, i) > 0) edges.push(<line key={`t${i}`} x1={g.cx(0, i)} y1={g.tileY} x2={g.cx(0, i)} y2={g.rowY(0) + ch}
        stroke={WIRE} strokeWidth={5} opacity={Math.min(a, show(0, i))} />);
      tiles.push(
        <div key={`b${i}`} style={{
          position: 'absolute', left: g.cx(0, i) - p.tileW / 2, top: g.tileY, width: p.tileW, height: p.tileH, boxSizing: 'border-box',
          borderRadius: '8px 22px 8px 8px', background: p.tileFill?.(i) ?? TILE, display: 'flex', alignItems: 'center', justifyContent: 'center',
          fontFamily: SERIF, fontSize: p.tileH * 0.58, color: CLAUDE.CARD, ...rise(a, 12),
        }}>{i}</div>,
      );
    }
  }
  const m = p.marker;
  return (
    <>
      <svg width={W} height={H} style={{ position: 'absolute', left: 0, top: 0 }}>{edges}</svg>
      {tiles}
      {nodes}
      {m && m.a > 0 && (
        <div style={{ position: 'absolute', left: g.cx(m.k, m.i) - 26, top: g.rowY(m.k) - 62, opacity: m.a }}>
          <Arrow size={52} color={ACC_TEXT} dir="d" />
        </div>
      )}
    </>
  );
};

// ===========================================================================
// MerkleHook — B02
// ===========================================================================
export const merkleHookSchema = z.object({
  title: z.string().default('One fingerprint for everything'),
  title916: z.string().default('One fingerprint'),
  files: z.string().default('millions of files'),
  fp: z.string().default('one fingerprint: 64 characters'),
  fp916: z.string().default('64 characters'),
  changed: z.string().default('1 byte changed'),
  question: z.string().default('How?'),
  durationSeconds: z.number().optional(),
});
export const merkleHookMeta = durMeta(5.6);
export const MerkleHook: React.FC<z.infer<typeof merkleHookSchema>> = ({ title, title916, files, fp, fp916, changed, question }) => {
  const st = useStage(); const { t, P, S } = st;
  const cols = 9, rows = P ? 5 : 6;
  const tw = P ? 78 : 76, th = P ? 92 : 90, gap = P ? 28 : 22;
  const gx = S.x, gy = P ? 300 : 210;
  const N = cols * rows;
  const tileA = (i: number) => ease(ramp(t, 0.02 + (i / N) * 0.14, 0.08 + (i / N) * 0.14));
  const hit = cols * 3 + 5;   // an interior tile: the 1.25× pop must stay inside SAFE
  const hitA = ease(ramp(t, 0.42, 0.48));
  const cardA = ease(ramp(t, 0.18, 0.28));
  const retype = ramp(t, 0.5, 0.68);
  const qA = ease(ramp(t, 0.78, 0.86));
  const r1 = MK.root, r2 = MK.tamper.root2;
  const shown = Math.round(retype * 64);
  const fs = P ? 56 : 60;
  const lines = [0, 1, 2, 3].map((l) => Array.from({ length: 16 }).map((_, j) => {
    const idx = l * 16 + j;
    const now = idx < shown;
    return <span key={j} style={{ color: now && r1[idx] !== r2[idx] ? SOFT_ACC : CLAUDE.CARD }}>{now ? r2[idx] : r1[idx]}</span>;
  }));
  const gridW = cols * tw + (cols - 1) * gap, gridH = rows * th + (rows - 1) * gap;
  const card = P ? { x: S.x, y: 1020 } : { x: 1130, y: 300 };
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={P ? title916 : title} />
      {Array.from({ length: N }).map((_, i) => (
        <div key={i} style={{
          position: 'absolute', left: gx + (i % cols) * (tw + gap), top: gy + Math.floor(i / cols) * (th + gap), width: tw, height: th,
          borderRadius: '6px 18px 6px 6px', background: i === hit && hitA > 0 ? ACC_TEXT : TILE, opacity: tileA(i),
          transform: i === hit ? `scale(${1 + 0.25 * hitA})` : undefined,
        }} />
      ))}
      <div style={{ position: 'absolute', left: gx, top: gy + gridH + 26, ...rise(tileA(N - 1)) }}><Pill text={files} size={44} fill={CLAUDE.INK_SOFT} /></div>
      <div style={{ position: 'absolute', left: gx + gridW - (P ? 310 : 300), top: gy + gridH + 26, ...rise(hitA) }}><Pill text={changed} size={44} accent /></div>
      {P
        ? <div style={{ position: 'absolute', left: S.x + 440, top: gy + gridH + 92, opacity: cardA }}><Arrow size={60} dir="d" /></div>
        : <div style={{ position: 'absolute', left: gx + gridW + 30, top: card.y + 120, opacity: cardA }}><Arrow size={150} /></div>}
      {!P && <div style={{ position: 'absolute', left: card.x, top: card.y - 80, ...rise(cardA) }}><Pill text={fp} size={42} /></div>}
      <Box style={{ left: card.x, top: card.y, padding: '30px 40px', ...rise(cardA) }}>
        {lines.map((l, i) => <div key={i} style={{ fontFamily: MONO, fontSize: fs, lineHeight: 1.3, color: CLAUDE.CARD, whiteSpace: 'pre' }}>{l}</div>)}
      </Box>
      {P && <div style={{ position: 'absolute', left: S.x + 670, top: card.y + 10, ...rise(cardA) }}><Pill text={fp916} size={36} /></div>}
      <div style={{
        position: 'absolute', left: P ? S.x + 670 : card.x, top: P ? card.y + 120 : card.y + 4 * fs * 1.3 + 110,
        fontFamily: SERIF, fontSize: P ? 118 : 150, lineHeight: 1, color: CLAUDE.INK, ...rise(qA, 24),
      }}>{question}</div>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// MerkleHash — B03
// ===========================================================================
export const merkleHashSchema = z.object({
  title: z.string().default('A hash: a fixed-size fingerprint'),
  title916: z.string().default('A hash'),
  fn: z.string().default('SHA-256'),
  oneBit: z.string().default('1 bit different'),
  bitsLabel: z.string().default('256 bits'),
  flippedOf: z.string().default('of 256 bits flipped'),
  runA: z.string().default('1,000 one-bit changes'),
  runB: z.string().default('on average'),
  sparkLine: z.string().default('Tiny change, total change.'),
  durationSeconds: z.number().optional(),
});
export const merkleHashMeta = durMeta(6.5);
export const MerkleHash: React.FC<z.infer<typeof merkleHashSchema>> = ({ title, title916, fn, oneBit, bitsLabel, flippedOf, runA, runB, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const A = MK.av;
  const aA = ease(ramp(t, 0.03, 0.12));
  const hA = ease(ramp(t, 0.1, 0.2));
  const gA = ease(ramp(t, 0.2, 0.3));
  const bA = ease(ramp(t, 0.38, 0.46));
  const hB = ease(ramp(t, 0.44, 0.52));
  const flipP = ramp(t, 0.5, 0.64);
  const cntA = ease(ramp(t, 0.6, 0.66));
  const runAA = ease(ramp(t, 0.7, 0.78));
  const flipIdx: number[] = [];
  for (let i = 0; i < 256; i++) if (A.flip[i] === '1') flipIdx.push(i);
  const lit = new Set(flipIdx.slice(0, Math.round(flipP * flipIdx.length)));
  const count = Math.round(flipP * A.bits);
  const hexLines = (s: string) => [0, 1, 2, 3].map((i) => s.slice(i * 16, i * 16 + 16));
  const HexCard: React.FC<{ s: string; a: number; fs: number; style: React.CSSProperties }> = ({ s, a, fs, style }) => (
    <Box style={{ padding: '18px 28px', ...rise(a), ...style }}>
      {hexLines(s).map((l, i) => <div key={i} style={{ fontFamily: MONO, fontSize: fs, lineHeight: 1.28, color: CLAUDE.CARD, whiteSpace: 'pre' }}>{l}</div>)}
    </Box>
  );
  const cell = P ? 30 : 34, cg = 0.24;
  const grid = P ? { x: S.x, y: 800 } : { x: 1280, y: 220 };
  const Grid = (
    <div style={{ position: 'absolute', left: grid.x, top: grid.y, width: 16 * cell, height: 16 * cell, opacity: gA }}>
      {Array.from({ length: 256 }).map((_, i) => (
        <div key={i} style={{
          position: 'absolute', left: (i % 16) * cell + cell * cg / 2, top: Math.floor(i / 16) * cell + cell * cg / 2,
          width: cell * (1 - cg), height: cell * (1 - cg), borderRadius: 3, background: lit.has(i) ? ACC_TEXT : TILE,
        }} />
      ))}
    </div>
  );
  const fnBox = (a: number, style: React.CSSProperties) => (
    <div style={{ display: 'flex', alignItems: 'center', gap: 18, ...rise(a), ...style }}>
      <Arrow size={P ? 56 : 58} />
      <Pill text={fn} size={P ? 48 : 46} fill={CLAUDE.INK_SOFT} />
      <Arrow size={P ? 56 : 58} />
    </div>
  );
  const inA = (s: string, accentLast: boolean) => (
    <span style={{ fontFamily: SERIF, fontSize: P ? 84 : 84, color: CLAUDE.INK, lineHeight: 1 }}>
      {s.slice(0, -1)}<span style={{ color: accentLast ? ACC_TEXT : CLAUDE.INK }}>{s.slice(-1)}</span>
    </span>
  );
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={P ? title916 : title} />
      {P ? (
        <>
          <div style={{ position: 'absolute', left: S.x, top: 290, ...rise(aA) }}>{inA(A.a, false)}</div>
          <div style={{ position: 'absolute', left: S.x + 500, top: 290, ...rise(bA) }}>{inA(A.b, true)}</div>
          {fnBox(hA, { position: 'absolute', left: S.x, top: 400 })}
          <div style={{ position: 'absolute', left: S.x + 500, top: 404, ...rise(bA) }}><Pill text={oneBit} size={40} accent /></div>
          <HexCard s={A.ha} a={hA} fs={40} style={{ left: S.x, top: 500 }} />
          <HexCard s={A.hb} a={hB} fs={40} style={{ left: S.x + 500, top: 500 }} />
          {Grid}
          <div style={{ position: 'absolute', left: grid.x, top: grid.y + 16 * cell + 14, ...rise(gA) }}><Pill text={bitsLabel} size={38} fill={CLAUDE.INK_SOFT} /></div>
          <div style={{ position: 'absolute', left: S.x + 520, top: grid.y - 10, display: 'flex', flexDirection: 'column', gap: 16, alignItems: 'flex-start' }}>
            <div style={{ fontFamily: SERIF, fontSize: 150, lineHeight: 1, color: ACC_TEXT, opacity: flipP > 0 ? 1 : 0 }}>{count}</div>
            <div style={{ ...rise(cntA) }}><Pill text={flippedOf} size={38} /></div>
            <div style={{ marginTop: 24, display: 'flex', flexDirection: 'column', gap: 14, alignItems: 'flex-start', ...rise(runAA) }}>
              <PyChip size={36} text="our run" />
              <Pill text={runA} size={38} />
              <Pill text={`${runB}: ${A.mean}`} size={38} accent />
              <Pill text={`= ${A.mean_pct} % of 256`} size={38} accent />
            </div>
          </div>
        </>
      ) : (
        <>
          <div style={{ position: 'absolute', left: S.x, top: 270, width: 300, ...rise(aA) }}>{inA(A.a, false)}</div>
          {fnBox(hA, { position: 'absolute', left: S.x + 290, top: 280 })}
          <HexCard s={A.ha} a={hA} fs={38} style={{ left: S.x + 700, top: 220 }} />
          <div style={{ position: 'absolute', left: S.x, top: 530, width: 300, ...rise(bA) }}>{inA(A.b, true)}</div>
          <div style={{ position: 'absolute', left: S.x, top: 640, ...rise(bA) }}><Pill text={oneBit} size={40} accent /></div>
          {fnBox(hB, { position: 'absolute', left: S.x + 290, top: 540 })}
          <HexCard s={A.hb} a={hB} fs={38} style={{ left: S.x + 700, top: 480 }} />
          {Grid}
          <div style={{ position: 'absolute', left: grid.x, top: grid.y + 16 * cell + 14, ...rise(gA) }}><Pill text={bitsLabel} size={38} fill={CLAUDE.INK_SOFT} /></div>
          <div style={{ position: 'absolute', left: S.x + 340, top: 700, display: 'flex', alignItems: 'center', gap: 24 }}>
            <div style={{ fontFamily: SERIF, fontSize: 140, lineHeight: 1, color: ACC_TEXT, opacity: flipP > 0 ? 1 : 0 }}>{count}</div>
            <div style={{ ...rise(cntA) }}><Pill text={flippedOf} size={42} /></div>
          </div>
          <div style={{ position: 'absolute', left: S.x, top: 890, display: 'flex', alignItems: 'center', gap: 18, ...rise(runAA) }}>
            <PyChip size={40} text="our run" />
            <Pill text={runA} size={42} />
            <Arrow size={54} />
            <Pill text={`${runB}: ${A.mean} of 256 (${A.mean_pct} %)`} size={42} accent />
          </div>
        </>
      )}
      <Spark st={st} text={''} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// geometry per aspect for the tree beats
const treeBox = (st: Stage, wide: boolean) => st.P
  ? { x: st.S.x, y: 320, w: st.S.w, h: 700, cw: 108, ch: 60, fs: 30, tileW: 84, tileH: 100 }
  : wide
    ? { x: st.S.x, y: 200, w: 1200, h: 800, cw: 132, ch: 74, fs: 40, tileW: 96, tileH: 110 }
    : { x: st.S.x, y: 200, w: 960, h: 800, cw: 108, ch: 66, fs: 32, tileW: 84, tileH: 104 };
const COL = { x: 1340, w: 484 };

// ===========================================================================
// MerkleBuild — B04
// ===========================================================================
export const merkleBuildSchema = z.object({
  title: z.string().default('Building the tree'),
  s1: z.string().default('1  hash each block'),
  s2: z.string().default('2  hash pairs'),
  s3: z.string().default('3  one left: the root'),
  who: z.string().default('Ralph Merkle'),
  pat: z.string().default('US patent, filed 1979'),
  paper: z.string().default("paper: CRYPTO '87"),
  durationSeconds: z.number().optional(),
});
export const merkleBuildMeta = durMeta(4.6);
export const MerkleBuild: React.FC<z.infer<typeof merkleBuildSchema>> = ({ title, s1, s2, s3, who, pat, paper }) => {
  const st = useStage(); const { t, P, S } = st;
  const g = treeBox(st, true);
  const lvlAt = [0.12, 0.32, 0.46, 0.6];
  const show = (k: number, i: number) => ease(ramp(t, lvlAt[k] + i * (k === 0 ? 0.018 : 0.025), lvlAt[k] + 0.08 + i * (k === 0 ? 0.018 : 0.025)));
  const tileA = (i: number) => ease(ramp(t, 0.02 + i * 0.008, 0.08 + i * 0.008));
  const pA = [ease(ramp(t, 0.12, 0.2)), ease(ramp(t, 0.32, 0.4)), ease(ramp(t, 0.62, 0.7))];
  const cardA = ease(ramp(t, 0.74, 0.82));
  const col = P ? { x: S.x, y: 1060 } : { x: COL.x, y: 230 };
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Tree st={st} {...g} show={show} tileA={tileA} fill={(k) => (k === 3 ? ACC_TEXT : CLAUDE.INK)} />
      <div style={{ position: 'absolute', left: col.x, top: col.y, display: 'flex', flexDirection: 'column', gap: P ? 18 : 24, alignItems: 'flex-start' }}>
        {[s1, s2, s3].map((s, i) => <div key={i} style={{ ...rise(pA[i]) }}><Pill text={s} size={P ? 40 : 42} accent={i === 2} /></div>)}
      </div>
      <Box style={{
        left: P ? S.x + 520 : col.x, top: P ? col.y : 560, width: P ? S.w - 520 : COL.w, padding: P ? '24px 28px' : '32px 36px',
        display: 'flex', flexDirection: 'column', gap: 14, ...rise(cardA),
      }}>
        <div style={{ fontFamily: SERIF, fontSize: P ? 54 : 62, color: CLAUDE.CARD, lineHeight: 1.1 }}>{who}</div>
        <div style={{ fontFamily: SANS, fontSize: P ? 36 : 40, color: CLAUDE.CARD, lineHeight: 1.25 }}>{pat}</div>
        <div style={{ fontFamily: SANS, fontSize: P ? 36 : 40, color: CLAUDE.CARD, lineHeight: 1.25 }}>{paper}</div>
      </Box>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// MerkleTamper — B05
// ===========================================================================
export const merkleTamperSchema = z.object({
  title: z.string().default('Change one byte'),
  blockLabel: z.string().default('block 5'),
  changedPill: z.string().default('4 of 15 hashes changed'),
  walkPill: z.string().default('walk down the path'),
  foundPill: z.string().default('found: block 5'),
  sparkLine: z.string().default('Only the path changes.'),
  durationSeconds: z.number().optional(),
});
export const merkleTamperMeta = durMeta(4.8);
export const MerkleTamper: React.FC<z.infer<typeof merkleTamperSchema>> = ({ title, blockLabel, changedPill, walkPill, foundPill, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const g = treeBox(st, true);
  const T = MK.tamper;
  const edit = ease(ramp(t, 0.05, 0.11));
  const order = T.changed.map(([k, i]) => `${k}:${i}`);
  const chAt = (k: number, i: number) => {
    const j = order.indexOf(`${k}:${i}`);
    return j < 0 ? -1 : ease(ramp(t, 0.13 + j * 0.07, 0.17 + j * 0.07));
  };
  const cpA = ease(ramp(t, 0.42, 0.48));
  const path: [number, number][] = [[3, 0], [2, 1], [1, 2], [0, 5]];
  const wp = ramp(t, 0.52, 0.82) * 3;
  const step = Math.min(3, Math.floor(wp + 0.0001));
  const markerA = ease(ramp(t, 0.5, 0.54));
  const foundA = ease(ramp(t, 0.84, 0.9));
  const walkA = ease(ramp(t, 0.52, 0.58));
  const fill = (k: number, i: number) => (chAt(k, i) > 0.5 ? ACC_TEXT : CLAUDE.INK);
  const text = (k: number, i: number) => {
    const src = chAt(k, i) > 0.5 ? T.levels2 : MK.levels;
    return k === 3 ? src[k][i].slice(0, 8) : hex4(src[k][i]);
  };
  const before = T.before.replace(/^block \d+: /, '');
  const after = T.after.replace(/^block \d+: /, '');
  const col = P ? { x: S.x, y: 1060 } : { x: COL.x, y: 230 };
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Tree st={st} {...g} fill={fill} text={text} tileA={() => 1} tileFill={(i) => (i === T.block && edit > 0.5 ? ACC_TEXT : TILE)}
        hot={(k, i) => chAt(k, i) > 0.5 && chAt(k + 1, i >> 1) > 0.5}
        marker={markerA > 0 ? { k: path[step][0], i: path[step][1], a: markerA } : null} />
      <Box style={{ left: col.x, top: col.y, padding: P ? '22px 30px' : '26px 34px', display: 'flex', flexDirection: 'column', gap: 10 }}>
        <span style={{ fontFamily: SANS, fontSize: P ? 36 : 38, color: CLAUDE.CARD }}>{blockLabel}</span>
        <span style={{ fontFamily: SERIF, fontSize: P ? 56 : 60, color: CLAUDE.CARD, whiteSpace: 'pre' }}>
          {before.slice(0, -1)}<span style={{ display: 'inline-block', padding: '0 12px', borderRadius: 10, background: edit > 0.5 ? ACC_TEXT : 'transparent' }}>{(edit > 0.5 ? after : before).slice(-1)}</span>
        </span>
      </Box>
      <div style={{ position: 'absolute', left: P ? S.x + 500 : col.x, top: P ? col.y : col.y + 240, display: 'flex', flexDirection: 'column', gap: P ? 18 : 26, alignItems: 'flex-start' }}>
        <div style={{ ...rise(cpA) }}><Pill text={changedPill} size={P ? 36 : 40} accent /></div>
        <div style={{ ...rise(walkA) }}><Pill text={walkPill} size={P ? 38 : 40} /></div>
        <div style={{ ...rise(foundA) }}><Pill text={foundPill} size={P ? 46 : 50} /></div>
      </div>
      <Spark st={st} text={P ? sparkLine : ''} at={0.9} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// MerkleProof — B06
// ===========================================================================
export const merkleProofSchema = z.object({
  title: z.string().default('Proving one item is inside'),
  proofPill: z.string().default('proof: 3 sibling hashes'),
  okPill: z.string().default('rebuilds the root: verified'),
  okPill916: z.string().default('root rebuilt: verified'),
  items: z.string().default('items'),
  hashes: z.string().default('hashes'),
  bytes: z.string().default('bytes'),
  vs: z.string().default('vs 32,000,000 bytes'),
  run: z.string().default('our run: a real 1,000,000-item proof'),
  run916: z.string().default('our run: real proof, verified'),
  durationSeconds: z.number().optional(),
});
export const merkleProofMeta = durMeta(5.2);
export const MerkleProof: React.FC<z.infer<typeof merkleProofSchema>> = ({ title, proofPill, okPill, okPill916, items, hashes, bytes, vs, run, run916 }) => {
  const st = useStage(); const { t, P, S } = st;
  const g = P ? { x: S.x, y: 290, w: S.w, h: 560, cw: 108, ch: 56, fs: 30, tileW: 78, tileH: 86 } : treeBox(st, false);
  const Pf = MK.proof;
  const sibs = Pf.sib.map(([k, i]) => `${k}:${i}`);
  const path = new Set(['0:5', '1:2', '2:1', '3:0']);
  const sibA = (k: number, i: number) => { const j = sibs.indexOf(`${k}:${i}`); return j < 0 ? -1 : ease(ramp(t, 0.06 + j * 0.07, 0.1 + j * 0.07)); };
  const upP = ramp(t, 0.28, 0.42);
  const pathOn = (k: number) => upP * 3 >= k - 0.001;
  const pA = ease(ramp(t, 0.24, 0.3));
  const okA = ease(ramp(t, 0.42, 0.48));
  const tabA = (r: number) => ease(ramp(t, 0.5 + r * 0.06, 0.56 + r * 0.06));
  const vsA = ease(ramp(t, 0.72, 0.78));
  const runA = ease(ramp(t, 0.78, 0.84));
  const fill = (k: number, i: number) => {
    if (sibA(k, i) > 0.5) return SIB;
    if (path.has(`${k}:${i}`) && (k === 0 || pathOn(k))) return ACC_TEXT;
    return CLAUDE.INK;
  };
  const dim = (k: number, i: number) => (sibA(k, i) > 0.5 || path.has(`${k}:${i}`) || t < 0.06 ? 1 : 0.55);
  const tab = P ? { x: S.x, y: 1010, w: S.w } : { x: 1110, y: 400, w: 714 };
  const fsN = P ? 52 : 54;
  const cols = P ? '420px 220px 1fr' : '380px 140px 1fr';
  const Row: React.FC<{ r: number; n: number; k: number; b: number; hot?: boolean }> = ({ r, n, k, b, hot }) => (
    <div style={{ display: 'grid', gridTemplateColumns: cols, alignItems: 'baseline', padding: '8px 22px', borderRadius: 14,
      background: hot ? ACC_TEXT : 'transparent', ...rise(tabA(r)) }}>
      {[fmt(n), String(k), String(b)].map((v, j) => <span key={j} style={{ fontFamily: SERIF, fontSize: fsN, color: hot ? CLAUDE.CARD : CLAUDE.INK }}>{v}</span>)}
    </div>
  );
  const pills = (
    <div style={{ position: 'absolute', left: P ? S.x : tab.x, top: P ? g.y + g.h + 14 : 220, display: 'flex', flexDirection: P ? 'row' : 'column', gap: 16, alignItems: 'flex-start' }}>
      <div style={{ ...rise(pA) }}><Pill text={proofPill} size={P ? 34 : 40} fill={SIB} /></div>
      <div style={{ ...rise(okA) }}><Pill text={P ? okPill916 : okPill} size={P ? 34 : 40} /></div>
    </div>
  );
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Tree st={st} {...g} fill={fill} dim={dim} tileA={() => 1} tileFill={(i) => (i === Pf.block ? ACC_TEXT : TILE)}
        hot={(k, i) => path.has(`${k}:${i}`) && pathOn(k + 1)} />
      {pills}
      <div style={{ position: 'absolute', left: tab.x, top: tab.y, width: tab.w, display: 'flex', flexDirection: 'column', gap: 2 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 16, marginBottom: 8, ...rise(tabA(0)) }}>
          <EqCard a={1} size={P ? 44 : 46}>{[mi('hashes'), mo('='), mo('⌈'), h('msub', null, mi('log'), mn(2)), mi('n'), mo('⌉')]}</EqCard>
        </div>
        <div style={{ display: 'grid', gridTemplateColumns: cols, padding: '0 22px', ...rise(tabA(0)) }}>
          {[items, hashes, bytes].map((s) => <span key={s} style={{ fontFamily: SANS, fontSize: P ? 36 : 36, color: CLAUDE.INK_SOFT }}>{s}</span>)}
        </div>
        {MK.sizes.map((r, i) => <Row key={i} r={i} n={r.leaves} k={r.hashes} b={r.bytes} hot={i === 1} />)}
        <div style={{ marginTop: 12, display: 'flex', flexDirection: P ? 'column' : 'column', gap: 12, alignItems: 'flex-start' }}>
          <div style={{ ...rise(vsA) }}><Pill text={vs + (P ? '' : ' of leaf hashes')} size={P ? 34 : 36} fill={CLAUDE.INK_SOFT} /></div>
          <div style={{ ...rise(runA) }}><PyChip size={P ? 34 : 36} text={P ? run916 : run} /></div>
        </div>
      </div>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// MerkleUses — B07
// ===========================================================================
export const merkleUsesSchema = z.object({
  title: z.string().default('Where the trick lives'),
  git: z.string().default('Git'), git1: z.string().default('a commit ID covers'), git2: z.string().default('the whole history'), gitC: z.string().default('a Merkle DAG'),
  btc: z.string().default('Bitcoin'), btc1: z.string().default('every block header'), btc2: z.string().default('holds a Merkle root'), btcC: z.string().default('Nakamoto, 2008'),
  ct: z.string().default('Certificate logs'), ct1: z.string().default('browsers check a'), ct2: z.string().default('certificate was logged'), ctC: z.string().default('RFC 6962, 2013'),
  durationSeconds: z.number().optional(),
});
export const merkleUsesMeta = durMeta(6.0);
export const MerkleUses: React.FC<z.infer<typeof merkleUsesSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const at = [0.03, 0.36, 0.64];
  const items = [
    { name: p.git, l1: p.git1, l2: p.git2, c: p.gitC, logo: 'logos/git/git-01.svg' },
    { name: p.btc, l1: p.btc1, l2: p.btc2, c: p.btcC, logo: 'logos/bitcoin/bitcoin-01.svg' },
    { name: p.ct, l1: p.ct1, l2: p.ct2, c: p.ctC, logo: '' },
  ];
  const cw = P ? S.w : (S.w - 2 * 36) / 3;
  const chh = P ? 330 : 750;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      {items.map((it, i) => {
        const a = ease(ramp(t, at[i], at[i] + 0.1));
        const left = P ? S.x : S.x + i * (cw + 36);
        const top = P ? 290 + i * (chh + 26) : 200;
        const logoS = P ? 170 : 160;
        return (
          <Box key={i} dark={false} style={{
            left, top, width: cw, height: chh, padding: P ? '30px 30px' : '44px 36px', display: 'flex',
            flexDirection: P ? 'row' : 'column', gap: P ? 30 : 30, alignItems: P ? 'center' : 'flex-start', ...rise(a, 22),
          }}>
            <div style={{ width: logoS, height: logoS, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0 }}>
              {it.logo ? <Img src={staticFile(it.logo)} style={{ width: logoS, height: logoS }} /> : <Padlock size={logoS * 0.78} color={CLAUDE.INK} />}
            </div>
            <div style={{ display: 'flex', flexDirection: 'column', gap: P ? 12 : 24, alignItems: 'flex-start' }}>
              <span style={{ fontFamily: SERIF, fontSize: P ? 70 : 92, color: CLAUDE.INK, lineHeight: 1.05, marginBottom: P ? 0 : 10 }}>{it.name}</span>
              <Pill text={it.l1} size={P ? 38 : 42} />
              <Pill text={it.l2} size={P ? 38 : 42} />
              <Pill text={it.c} size={P ? 34 : 38} fill={CLAUDE.INK_SOFT} style={{ marginTop: P ? 0 : 10 }} />
            </div>
          </Box>
        );
      })}
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// MerkleCatch — B08
// ===========================================================================
export const merkleCatchSchema = z.object({
  title: z.string().default('Only as strong as its hash'),
  pdf1: z.string().default('PDF 1'), pdf2: z.string().default('PDF 2'),
  diff: z.string().default('different contents'),
  same: z.string().default('same SHA-1 hash'),
  sha1: z.string().default('38762cf7f55934b34d179ae6a4c80cadccbb7f0a'),
  who: z.string().default('SHAttered · Stevens et al., 2017'),
  y1: z.string().default('2017'), e1: z.string().default('Git 2.13: collision detection'),
  y2: z.string().default('2020'), e2: z.string().default('Git 2.29: SHA-256 support'),
  y3: z.string().default('next'), e3: z.string().default('Git 3.0: SHA-256 default'), e3b: z.string().default('planned'),
  durationSeconds: z.number().optional(),
});
export const merkleCatchMeta = durMeta(7.0);
export const MerkleCatch: React.FC<z.infer<typeof merkleCatchSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const dA = ease(ramp(t, 0.03, 0.12));
  const hA = ease(ramp(t, 0.16, 0.26));
  const wA = ease(ramp(t, 0.28, 0.36));
  const gA = ease(ramp(t, 0.42, 0.5));
  const sA = (i: number) => ease(ramp(t, 0.5 + i * 0.1, 0.58 + i * 0.1));
  const dw = 190, dh = 236;
  const Doc: React.FC<{ label: string; mark: string }> = ({ label, mark }) => (
    <div style={{ width: dw, height: dh, borderRadius: '10px 40px 10px 10px', background: TILE, boxSizing: 'border-box', padding: 24,
      display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
      <div style={{ width: 76, height: 76, borderRadius: mark === 'c' ? 38 : 8, background: CLAUDE.CARD }} />
      <span style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.CARD }}>{label}</span>
    </div>
  );
  const top = P ? 290 : 210;
  const sh1 = p.sha1.slice(0, 20), sh2 = p.sha1.slice(20);
  const hb = P ? { x: S.x, y: top + dh + 110 } : { x: S.x + 2 * dw + 26 + 190, y: top };
  const steps: [string, string, string?][] = [[p.y1, p.e1], [p.y2, p.e2], [p.y3, p.e3, p.e3b]];
  const tlY = P ? 760 : 660;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      <div style={{ position: 'absolute', left: S.x, top, display: 'flex', gap: 26, ...rise(dA) }}>
        <Doc label={p.pdf1} mark="c" />
        <Doc label={p.pdf2} mark="s" />
      </div>
      <div style={{ position: 'absolute', left: S.x, top: top + dh + 22, ...rise(dA) }}><Pill text={p.diff} size={38} fill={CLAUDE.INK_SOFT} /></div>
      {P
        ? <div style={{ position: 'absolute', left: S.x + 2 * dw + 60, top: top + 70, opacity: hA }}><Arrow size={120} /></div>
        : <div style={{ position: 'absolute', left: S.x + 2 * dw + 46, top: top + 70, opacity: hA }}><Arrow size={130} /></div>}
      <Box style={{ left: P ? S.x + 2 * dw + 200 : hb.x, top: P ? top - 10 : hb.y, padding: '24px 30px', display: 'flex', flexDirection: 'column', gap: 10, ...rise(hA),
        ...(P ? { width: S.w - (2 * dw + 200) } : {}) }}>
        <span style={{ fontFamily: SANS, fontSize: P ? 34 : 40, color: SOFT_ACC }}>{p.same}</span>
        {(P ? [p.sha1.slice(0, 10), p.sha1.slice(10, 20), p.sha1.slice(20, 30), p.sha1.slice(30)] : [sh1, sh2]).map((l, i) =>
          <span key={i} style={{ fontFamily: MONO, fontSize: P ? 34 : 44, color: CLAUDE.CARD, whiteSpace: 'pre', lineHeight: 1.15 }}>{l}</span>)}
      </Box>
      <div style={{ position: 'absolute', left: P ? S.x : hb.x, top: P ? top + dh + 100 : hb.y + 230, ...rise(wA) }}><Pill text={p.who} size={P ? 38 : 40} accent /></div>
      <div style={{ position: 'absolute', left: S.x, top: tlY - (P ? 0 : 70), display: 'flex', alignItems: 'center', gap: 22, ...rise(gA) }}>
        <Img src={staticFile('logos/git/git-01.svg')} style={{ width: 100, height: 100 }} />
        <span style={{ fontFamily: SERIF, fontSize: 70, color: CLAUDE.INK }}>Git</span>
      </div>
      {P ? (
        <>
          <div style={{ position: 'absolute', left: S.x + 24, top: tlY + 130, width: 10, height: 320 * gA, borderRadius: 5, background: CLAUDE.INK }} />
          {steps.map(([y, e, sub], i) => (
            <div key={i} style={{ position: 'absolute', left: S.x, top: tlY + 120 + i * 120, display: 'flex', alignItems: 'center', gap: 20, ...rise(sA(i)) }}>
              <div style={{ width: 58, height: 58, borderRadius: 29, background: i === 1 ? ACC_TEXT : CLAUDE.INK, flexShrink: 0 }} />
              <span style={{ fontFamily: SERIF, fontSize: 64, color: CLAUDE.INK, width: 160, lineHeight: 1 }}>{y}</span>
              <div style={{ display: 'flex', flexDirection: 'column', gap: 8, alignItems: 'flex-start' }}>
                <Pill text={e} size={36} accent={i === 1} fill={i === 2 ? CLAUDE.INK_SOFT : undefined} />
                {sub && <Pill text={sub} size={30} fill={CLAUDE.INK_SOFT} />}
              </div>
            </div>
          ))}
        </>
      ) : (
        <>
          <div style={{ position: 'absolute', left: S.x + 20, top: tlY + 168, width: (S.w - 200) * gA, height: 10, borderRadius: 5, background: CLAUDE.INK }} />
          {steps.map(([y, e, sub], i) => (
            <div key={i} style={{ position: 'absolute', left: S.x + i * 580, top: tlY + 60, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 16, ...rise(sA(i)) }}>
              <span style={{ fontFamily: SERIF, fontSize: 72, color: CLAUDE.INK, lineHeight: 1 }}>{y}</span>
              <div style={{ width: 50, height: 50, borderRadius: 25, background: i === 1 ? ACC_TEXT : CLAUDE.INK }} />
              <Pill text={e} size={38} accent={i === 1} fill={i === 2 ? CLAUDE.INK_SOFT : undefined} />
              {sub && <Pill text={sub} size={34} fill={CLAUDE.INK_SOFT} />}
            </div>
          ))}
        </>
      )}
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// MerkleTruth — B09
// ===========================================================================
export const merkleTruthSchema = z.object({
  title: z.string().default('Unchanged is not the same as true'),
  title916: z.string().default('Unchanged vs. true'),
  block: z.string().default('Hal pays Ana 9'),
  label: z.string().default('block 7'),
  ok: z.string().default('proof verified'),
  q: z.string().default('But did Hal really pay?'),
  cant: z.string().default('the tree can’t say'),
  a1: z.string().default('unchanged: the tree checks this'),
  a2: z.string().default('true: someone has to check that'),
  durationSeconds: z.number().optional(),
});
export const merkleTruthMeta = durMeta(3.2);
export const MerkleTruth: React.FC<z.infer<typeof merkleTruthSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const bA = ease(ramp(t, 0.02, 0.1));
  const okA = ease(ramp(t, 0.1, 0.18));
  const qA = ease(ramp(t, 0.36, 0.46));
  const sA = ease(ramp(t, 0.6, 0.7));
  const top = P ? 300 : 210;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={P ? p.title916 : p.title} />
      <Box style={{ left: S.x, top, padding: P ? '28px 40px' : '30px 44px', display: 'flex', flexDirection: 'column', gap: 10, ...rise(bA) }}>
        <span style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.CARD }}>{p.label}</span>
        <span style={{ fontFamily: SERIF, fontSize: P ? 96 : 110, color: CLAUDE.CARD, whiteSpace: 'pre', lineHeight: 1.05 }}>{p.block}</span>
      </Box>
      <div style={{ position: 'absolute', left: P ? S.x : S.x + 880, top: P ? top + 250 : top + 80, ...rise(okA) }}><Pill text={p.ok} size={P ? 50 : 60} fill={SIB} /></div>
      <div style={{ position: 'absolute', left: S.x, top: P ? top + 370 : top + 270, display: 'flex', flexDirection: P ? 'column' : 'row', gap: P ? 18 : 36, alignItems: P ? 'flex-start' : 'center', ...rise(qA) }}>
        <span style={{ fontFamily: SERIF, fontSize: P ? 80 : 92, color: CLAUDE.INK, lineHeight: 1.1 }}>{p.q}</span>
        <Pill text={p.cant} size={P ? 48 : 50} accent />
      </div>
      <div style={{ position: 'absolute', left: S.x, top: P ? 930 : 690, display: 'flex', flexDirection: P ? 'column' : 'row', gap: P ? 24 : 48, ...rise(sA) }}>
        {[p.a1, p.a2].map((a, i) => (
          <Box key={i} dark={false} style={{ position: 'relative', padding: P ? '30px 34px' : '40px 40px', width: P ? S.w : 840 }}>
            <span style={{ fontFamily: SERIF, fontSize: P ? 58 : 62, color: i ? ACC_TEXT : CLAUDE.INK, lineHeight: 1.15 }}>{a}</span>
          </Box>
        ))}
      </div>
      <Bug st={st} />
    </AbsoluteFill>
  );
};
