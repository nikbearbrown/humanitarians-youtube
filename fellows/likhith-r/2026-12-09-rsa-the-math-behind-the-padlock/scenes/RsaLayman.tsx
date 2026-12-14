/**
 * RsaLayman.tsx — the LAYMAN cut of claude-hai-rsa (Likhith, 2026-12-09: "everything goes like a blur").
 * One idea per beat, held long enough to read. Dual-aspect like Rsa.tsx (<Name> 16:9, <Name>916 9:16),
 * every motion a pure function of progress. Numbers from our run come only from ./rsaData.ts
 * (RSA.tiny from evidence/rsa_toy.py, RSA.lay from evidence/rsa_layman.py).
 *
 *   RsaHandout  — B03: open padlocks for everyone (public key), one key for you (private key)
 *   RsaClock    — B04: clock math: 10 + 5 on a 12-mark clock lands on 3; our clock has 5,561 marks
 *   RsaTurn     — B05 (mode lock): thirteen 82s around the clock → 4,647
 *                 B06 (mode unlock): 1,249 copies of 4,647 around the clock → 82 → R
 *   RsaSearch   — B07: 83 × 67 instant; 5,561 = ? × ? found after 19 tries; a real key's 617 digits
 *   RsaProof    — B08: RSA signs the certificate (it's really your bank); AES scrambles the data
 *   RsaDeadline — B09: Shor 1994 on a big quantum computer; NIST IR 8547: 2030 deprecated, 2035 disallowed
 */
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { z } from 'zod';
import { CLAUDE } from './tokens/claude';
import { SERIF, SANS, MONO, ACC_TEXT, ramp, ease, useStage, durMeta, Bug, Title, Spark } from './JevExplainer';
import { RSA } from './rsaData';
import { h, T, fmt, lerp, rise, mi, mn, mo, mod, sup, MathEq, Pill, Arrow, Padlock, Key, Laptop, Server, Box, EqCard, PyChip, Paper } from './Rsa';

const L = RSA.lay;
const PINK = '#E8B5A2';

// ---------------------------------------------------------------- the clock dial (viewBox 0..200, centre 100,100)
const pol = (deg: number, r: number) => [100 + r * Math.sin((deg * Math.PI) / 180), 100 - r * Math.cos((deg * Math.PI) / 180)];
const arc = (a0: number, a1: number, r: number) => {
  const [x0, y0] = pol(a0, r), [x1, y1] = pol(a1, r);
  return `M${x0} ${y0}A${r} ${r} 0 ${a1 - a0 > 180 ? 1 : 0} 1 ${x1} ${y1}`;
};
// hand tip and hub r 9.5: a flat hand reads as a GATE T text run, so its height must clear the 9:16 floor
const Dial: React.FC<{ D: number; numbers?: boolean; ticks: number; hand: number; trail?: [number, number]; mark?: number; dots?: number[]; label0?: boolean; center?: [string, string] }> =
  ({ D, numbers, ticks, hand, trail, mark, dots = [], label0, center }) => (
  <svg viewBox="0 0 200 200" width={D} height={D} style={{ flexShrink: 0, display: 'block' }}>
    <circle cx={100} cy={100} r={96} fill={CLAUDE.CARD} stroke={CLAUDE.INK} strokeWidth={4} />
    {Array.from({ length: ticks }).map((_, i) => {
      const [x0, y0] = pol((i / ticks) * 360, 93), [x1, y1] = pol((i / ticks) * 360, numbers ? 86 : 88);
      return <line key={i} x1={x0} y1={y0} x2={x1} y2={y1} stroke={CLAUDE.INK} strokeWidth={numbers ? 3 : 2} strokeLinecap="round" />;
    })}
    {trail && trail[1] > trail[0] + 0.5 && <path d={arc(trail[0], trail[1], 80)} fill="none" stroke={ACC_TEXT} strokeWidth={7} strokeLinecap="round" />}
    {numbers && Array.from({ length: 12 }).map((_, i) => {
      const n = i === 0 ? 12 : i;
      const [x, y] = pol(i * 30, 68);
      const hi = mark === n;
      return (
        <g key={i}>
          {hi && <circle cx={x} cy={y} r={15} fill={ACC_TEXT} />}
          <text x={x} y={y + 7} textAnchor="middle" fontFamily={SERIF} fontSize={21} fill={hi ? CLAUDE.CARD : CLAUDE.INK}>{n}</text>
        </g>
      );
    })}
    {label0 && <text x={100} y={36} textAnchor="middle" fontFamily={SERIF} fontSize={20} fill={CLAUDE.INK}>0</text>}
    {dots.map((deg, i) => { const [x, y] = pol(deg, 80); return <circle key={i} cx={x} cy={y} r={4.5} fill="#B9B3A3" />; })}
    {center && <>
    </>}
    {(() => { const [x, y] = pol(hand, center ? 66 : 60); return <line x1={100} y1={100} x2={x} y2={y} stroke={ACC_TEXT} strokeWidth={6} strokeLinecap="round" />; })()}
    {(() => { const [x, y] = pol(hand, 80); return <circle cx={x} cy={y} r={9.5} fill={ACC_TEXT} />; })()}
    <circle cx={100} cy={100} r={9.5} fill={CLAUDE.INK} />
    {center && <g style={{ paintOrder: 'stroke' }}>
      <text x={100} y={138} textAnchor="middle" fontFamily={SERIF} fontSize={30} fill={CLAUDE.INK} stroke={CLAUDE.CARD} strokeWidth={6} style={{ paintOrder: 'stroke' }}>{center[0]}</text>
      <text x={100} y={164} textAnchor="middle" fontFamily={SANS} fontSize={20} fill={CLAUDE.INK} stroke={CLAUDE.CARD} strokeWidth={5} style={{ paintOrder: 'stroke' }}>{center[1]}</text>
    </g>}
  </svg>
);

// ===========================================================================
// RsaHandout — B03
// ===========================================================================
export const rsaHandoutSchema = z.object({
  title: z.string().default('A lock anyone can close'),
  you: z.string().default('your key'),
  priv: z.string().default('private key: yours alone'),
  pub: z.string().default('public key: open padlocks for anyone'),
  pub916: z.string().default('public key: padlocks for anyone'),
  secret: z.string().default('a secret'),
  lockPill: z.string().default('anyone can snap it shut'),
  openPill: z.string().default('only your key opens it'),
  sparkLine: z.string().default('Anyone locks. Only you open.'),
  durationSeconds: z.number().optional(),
});
export const rsaHandoutMeta = durMeta(4.7);
export const RsaHandout: React.FC<z.infer<typeof rsaHandoutSchema>> = ({ title, you, priv, pub, pub916, secret, lockPill, openPill, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const youA = ease(ramp(t, 0.02, 0.1));
  const fly = (i: number) => ease(ramp(t, 0.08 + i * 0.06, 0.22 + i * 0.06));
  const pubA = ease(ramp(t, 0.3, 0.38));
  const card = ease(ramp(t, 0.38, 0.46));
  const drop = ease(ramp(t, 0.44, 0.54));
  const shut = ease(ramp(t, 0.54, 0.6));
  const kfly = ease(ramp(t, 0.64, 0.76));
  const open = ease(ramp(t, 0.76, 0.82));
  // geometry
  const yb = P ? { x: S.x, y: 290, w: 420, h: 250 } : { x: S.x, y: 210, w: 440, h: 300 };
  const ls = P ? 100 : 140;                      // padlock size (svg is ls × 1.2ls)
  const row = P ? { x: S.x + 20, y: 660, gap: 250 } : { x: 760, y: 210, gap: 270 };
  const n = 4;
  const src = { x: yb.x + yb.w / 2 - ls / 2, y: yb.y + yb.h / 2 - ls * 0.6 };
  const cd = P ? { x: S.x + 120, y: 940, w: 560, h: 210 } : { x: 760, y: 590, w: 680, h: 230 };
  const lockAt = { x: cd.x + cd.w - ls * 0.5, y: cd.y - ls * 0.55 };
  const from = { x: row.x + 1 * row.gap, y: row.y };
  const kx0 = yb.x + yb.w / 2 - 80, ky0 = yb.y + 70;
  const ks = P ? 60 : 66;
  const kx = lerp(kx0, lockAt.x - ks * 2.33 - 10, kfly), ky = lerp(ky0, lockAt.y + ls * 0.75, kfly);
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Box style={{ left: yb.x, top: yb.y, width: yb.w, height: yb.h, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'flex-end', paddingBottom: P ? 34 : 44, ...rise(youA) }}>
        <span style={{ fontFamily: SANS, fontSize: P ? 46 : 50, color: CLAUDE.CARD }}>{you}</span>
      </Box>
      <div style={{ position: 'absolute', left: yb.x, top: yb.y + yb.h + 22, ...rise(youA) }}><Pill text={priv} size={P ? 40 : 40} accent /></div>
      {Array.from({ length: n }).map((_, i) => {
        const a = fly(i);
        const tx = row.x + i * row.gap, ty = row.y;
        if (a <= 0) return null;
        return <div key={i} style={{ position: 'absolute', left: lerp(src.x, tx, a), top: lerp(src.y, ty, a), opacity: Math.min(1, a * 3) }}>
          <Padlock size={ls} color={CLAUDE.INK} open={1} /></div>;
      })}
      <div style={{ position: 'absolute', left: row.x, top: row.y + ls * 1.2 + 26, ...rise(pubA) }}><Pill text={P ? pub916 : pub} size={P ? 40 : 42} /></div>
      <Box dark={false} style={{ left: cd.x, top: cd.y, width: cd.w, height: cd.h, display: 'flex', alignItems: 'center', paddingLeft: 48, ...rise(card) }}>
        <span style={{ fontFamily: SERIF, fontSize: P ? 76 : 84, color: CLAUDE.INK }}>{secret}</span>
      </Box>
      {drop > 0 && <div style={{ position: 'absolute', left: lerp(from.x, lockAt.x, drop), top: lerp(from.y, lockAt.y, drop) }}>
        <Padlock size={ls} color={shut > 0.5 && open < 0.5 ? ACC_TEXT : CLAUDE.INK} open={1 - shut + open} /></div>}
      <div style={{ position: 'absolute', left: kx, top: ky }}><Key size={ks} color={kfly > 0 ? CLAUDE.INK : PINK} /></div>
      <div style={{ position: 'absolute', left: cd.x, top: cd.y + cd.h + 24, display: 'flex', flexDirection: 'column', gap: 14, alignItems: 'flex-start' }}>
        <div style={{ ...rise(shut) }}><Pill text={lockPill} size={P ? 40 : 42} /></div>
        <div style={{ ...rise(open) }}><Pill text={openPill} size={P ? 40 : 42} accent /></div>
      </div>
      <Spark st={st} text={sparkLine} at={0.88} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// RsaClock — B04
// ===========================================================================
export const rsaClockSchema = z.object({
  title: z.string().default('Clock math'),
  small: z.string().default('a 12-mark clock'),
  lands: z.string().default('lands on'),
  big: z.string().default('our clock'),
  marks: z.string().default('marks'),
  sparkLine: z.string().default('Past the top, start again.'),
  durationSeconds: z.number().optional(),
});
export const rsaClockMeta = durMeta(6.2);
export const RsaClock: React.FC<z.infer<typeof rsaClockSchema>> = ({ title, small, lands, big, marks, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const d1 = ease(ramp(t, 0.02, 0.1));
  const go = ease(ramp(t, 0.24, 0.52));
  const cap1 = ease(ramp(t, 0.5, 0.58));
  const d2 = ease(ramp(t, 0.6, 0.7));
  const cap2 = ease(ramp(t, 0.72, 0.8));
  const c = L.clock12;
  const pos = lerp(c.start, c.start + c.add, go);
  const D = P ? 440 : 520;
  const col2x = P ? S.x : S.x + 900;
  const top1 = P ? 300 : 200, top2 = P ? 820 : 200;
  const capX = P ? S.x + D + 40 : S.x;
  const capY1 = P ? top1 + 120 : top1 + D + 34;
  const capX2 = P ? S.x + D + 40 : col2x;
  const capY2 = P ? top2 + 120 : top2 + D + 34;
  const es = P ? 48 : 64;
  const handN = lerp(-40, 0, d2);
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: top1, ...rise(d1) }}>
        <Dial D={D} numbers ticks={12} hand={(pos % 12) * 30} trail={[c.start * 30, pos * 30]} mark={go > 0.98 ? (c.lands || 12) : undefined} />
      </div>
      <div style={{ position: 'absolute', left: capX, top: capY1, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 18 }}>
        <div style={{ ...rise(d1) }}><Pill text={small} size={P ? 40 : 42} fill={CLAUDE.INK_SOFT} /></div>
        <EqCard a={cap1} size={es}>{[mn(c.start), mo('+'), mn(c.add), h('mspace', { width: '0.5em' }), h('mtext', null, lands), h('mspace', { width: '0.5em' }), mn(c.lands)]}</EqCard>
      </div>
      <div style={{ position: 'absolute', left: col2x, top: top2, ...rise(d2) }}>
        <Dial D={D} ticks={60} hand={handN} label0 center={[fmt(T.n), marks]} />
      </div>
      <div style={{ position: 'absolute', left: capX2, top: capY2, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 18 }}>
        <div style={{ ...rise(d2) }}><Pill text={big} size={P ? 40 : 42} accent /></div>
        <EqCard a={cap2} size={es}>{[mn(T.n), mo('='), mn(T.p), mo('×'), mn(T.q)]}</EqCard>
      </div>
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// RsaTurn — B05 (lock) and B06 (unlock)
// ===========================================================================
export const rsaTurnSchema = z.object({
  mode: z.enum(['lock', 'unlock']).default('lock'),
  titleLock: z.string().default('Locking the letter R'),
  titleUnlock: z.string().default('Unlocking it'),
  coded: z.string().default('R is coded as 82'),
  seen: z.string().default('what listeners see'),
  pubKey: z.string().default('public key: clock 5,561 · 13 copies'),
  privKey: z.string().default('private key: 1,249 copies'),
  copy: z.string().default('copies'),
  landsOn: z.string().default('lands on'),
  sparkLock: z.string().default('Locked.'),
  sparkUnlock: z.string().default('Same letter, back.'),
  durationSeconds: z.number().optional(),
});
export const rsaTurnMeta = durMeta(6.0);
export const RsaTurn: React.FC<z.infer<typeof rsaTurnSchema>> = ({ mode, titleLock, titleUnlock, coded, seen, pubKey, privKey, copy, landsOn, sparkLock, sparkUnlock }) => {
  const st = useStage(); const { t, P, S } = st;
  const U = mode === 'unlock';
  const seq = U ? L.unlock : L.lock;
  const N = seq.length;
  const startVal = U ? T.c : T.m;
  const t1 = ease(ramp(t, 0.02, 0.1));
  const t2 = ease(ramp(t, 0.1, 0.18));
  const kA = ease(ramp(t, 0.2, 0.28));
  const dA = ease(ramp(t, 0.06, 0.14));
  const hop = ramp(t, 0.3, 0.72);
  const k = hop <= 0 ? 0 : Math.max(1, Math.min(N, Math.ceil(hop * N)));
  const val = k === 0 ? startVal : seq[k - 1];
  const done = k === N;
  const eqA = ease(ramp(t, 0.78, 0.86));
  const endA = ease(ramp(t, 0.74, 0.8));
  const ang = (v: number) => (v / T.n) * 360;
  const D = P ? 440 : 560;
  const dx = S.x, dy = P ? 530 : 200;
  const cx = P ? S.x : S.x + D + 80, cw = P ? S.w : S.w - D - 80;
  const tileH = P ? 130 : 160;
  const tile = (v: string, accent: boolean, a: number, serif?: boolean) => (
    <div style={{ height: tileH, minWidth: tileH, padding: '0 34px', boxSizing: 'border-box', borderRadius: 18, background: accent ? ACC_TEXT : CLAUDE.INK,
      display: 'flex', alignItems: 'center', justifyContent: 'center', ...rise(a) }}>
      <span style={{ fontFamily: serif ? SERIF : MONO, fontSize: serif ? (P ? 92 : 112) : (P ? 64 : 78), color: CLAUDE.CARD }}>{v}</span>
    </div>
  );
  const rowTop = P ? 290 : 200;
  const counterTop = P ? 530 : 470;
  const counterLeft = P ? S.x + D + 30 : cx, counterW = P ? S.w - D - 30 : cw;
  const eqTop = P ? 1010 : 730;
  const es = P ? 46 : 60;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={U ? titleUnlock : titleLock} />
      <div style={{ position: 'absolute', left: dx, top: dy, ...rise(dA) }}>
        <Dial D={D} ticks={60} label0 hand={ang(val)} dots={U ? [] : seq.slice(0, Math.max(0, k - 1)).map(ang)} center={[fmt(T.n), 'marks']} />
      </div>
      <div style={{ position: 'absolute', left: P ? S.x : cx, top: rowTop, display: 'flex', alignItems: 'center', gap: P ? 22 : 30 }}>
        {U ? (
          <>{tile(String(T.c), true, t1)}<div style={{ ...rise(t1) }}><Pill text={seen} size={P ? 40 : 42} fill={CLAUDE.INK_SOFT} /></div></>
        ) : (
          <>{tile(T.msg_char, false, t1, true)}<Arrow size={P ? 56 : 64} a={t2} />{tile(String(T.m), false, t2)}
            <div style={{ ...rise(t2) }}><Pill text={coded} size={P ? 38 : 42} fill={CLAUDE.INK_SOFT} /></div></>
        )}
      </div>
      <div style={{ position: 'absolute', left: P ? S.x : cx, top: P ? rowTop + tileH + 26 : rowTop + tileH + 30, ...rise(kA) }}>
        <Pill text={U ? privKey : pubKey} size={P ? 40 : 44} accent={U} />
      </div>
      <Box style={{ left: counterLeft, top: counterTop, width: counterW, height: P ? 400 : 230, display: 'flex', flexDirection: P ? 'column' : 'row',
        alignItems: P ? 'flex-start' : 'center', justifyContent: P ? 'center' : 'space-between', gap: P ? 20 : 30, padding: P ? '0 30px' : '0 44px', background: done ? ACC_TEXT : CLAUDE.INK, ...rise(kA) }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
          <span style={{ fontFamily: SANS, fontSize: P ? 38 : 44, color: CLAUDE.CARD }}>{copy}</span>
          <span style={{ fontFamily: MONO, fontSize: P ? 56 : 64, color: CLAUDE.CARD }}>{fmt(k)} / {fmt(N)}</span>
        </div>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 6, alignItems: P ? 'flex-start' : 'flex-end' }}>
          <span style={{ fontFamily: SANS, fontSize: P ? 38 : 44, color: CLAUDE.CARD }}>{landsOn}</span>
          <span style={{ fontFamily: MONO, fontSize: P ? 96 : 110, color: CLAUDE.CARD, lineHeight: 1 }}>{val}</span>
        </div>
      </Box>
      {U && <div style={{ position: 'absolute', left: S.r - (P ? 56 : 64) - 24 - tileH, top: rowTop, display: 'flex', alignItems: 'center', gap: 24, opacity: endA }}>
        <Arrow size={P ? 56 : 64} />{tile(T.msg_char, false, 1, true)}</div>}
      <div style={{ position: 'absolute', left: P ? S.x : cx, top: eqTop, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 16 }}>
        <EqCard a={eqA} size={es} accent={U}>
          {U ? [mi('m'), mo('='), sup(mn(T.c), mn(T.d)), mod(), mn(T.n), mo('='), mn(T.m_back)]
             : [mi('c'), mo('='), sup(mn(T.m), mn(T.e)), mod(), mn(T.n), mo('='), mn(T.c)]}
        </EqCard>
        <div style={{ opacity: eqA }}><PyChip size={P ? 32 : 34} text="our run · Python big integers" /></div>
      </div>
      <Spark st={st} text={U ? sparkUnlock : sparkLock} at={0.9} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// RsaSearch — B07
// ===========================================================================
export const rsaSearchSchema = z.object({
  title: z.string().default('Easy one way only'),
  secret: z.string().default('the secret 1,249 is worked out from 83 and 67'),
  secret916: z.string().default('1,249 is worked out from 83 and 67'),
  fast: z.string().default('instant'),
  slow: z.string().default('a search'),
  found: z.string().default('found after 19 tries'),
  keyLabel: z.string().default('a real 2,048-bit key: 617 digits'),
  record: z.string().default('record crack: RSA-250 (250 digits), about 2,700 core-years, 2020'),
  record916: z.string().default('record crack: 250 digits, ~2,700 core-years'),
  sparkLine: z.string().default('Easy one way, hard the other.'),
  durationSeconds: z.number().optional(),
});
export const rsaSearchMeta = durMeta(7.4);
export const RsaSearch: React.FC<z.infer<typeof rsaSearchSchema>> = ({ title, secret, secret916, fast, slow, found, keyLabel, record, record916, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const sA = ease(ramp(t, 0.02, 0.1));
  const fA = ease(ramp(t, 0.22, 0.3));
  const qA = ease(ramp(t, 0.4, 0.46));
  const tries = L.tried;
  const tk = Math.floor(ramp(t, 0.44, 0.64) * tries.length + 0.0001);
  const fnd = ease(ramp(t, 0.64, 0.7));
  const kA = ease(ramp(t, 0.7, 0.76));
  const digits = L.key2048.n;
  const shown = Math.round(digits.length * ease(ramp(t, 0.72, 0.86)));
  const rA = ease(ramp(t, 0.84, 0.9));
  const es = P ? 56 : 60;
  const chipS = P ? 34 : 38;
  const yRow2 = P ? 380 : 300;
  const yChips = P ? 640 : 430;
  const yKey = P ? 860 : 600;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 290 : 200, ...rise(sA) }}><Pill text={P ? secret916 : secret} size={P ? 38 : 42} accent /></div>
      <div style={{ position: 'absolute', left: S.x, top: yRow2, display: 'flex', flexDirection: P ? 'column' : 'row', alignItems: 'flex-start', gap: P ? 18 : 30 }}>
        <EqCard a={fA} size={es} label={fast} labelSize={P ? 32 : 34}>{[mn(T.p), mo('×'), mn(T.q), mo('='), mn(T.n)]}</EqCard>
        <EqCard a={qA} size={es} label={slow} labelSize={P ? 32 : 34} accent>{[mn(T.n), mo('='), mo('?'), mo('×'), mo('?')]}</EqCard>
      </div>
      <div style={{ position: 'absolute', left: S.x, top: yChips, width: S.w, display: 'flex', flexWrap: 'wrap', gap: 12, alignItems: 'center' }}>
        {tries.map((p, i) => {
          const last = i === tries.length - 1;
          return <Pill key={i} text={String(p)} size={chipS} mono a={i < tk ? 1 : 0} fill={last ? ACC_TEXT : CLAUDE.INK_SOFT} />;
        })}
        <div style={{ marginLeft: 10, ...rise(fnd) }}><Pill text={`${found}: ${T.q} × ${T.p}`} size={chipS} /></div>
      </div>
      <div style={{ position: 'absolute', left: S.x, top: yKey, width: S.w, display: 'flex', flexDirection: P ? 'column' : 'row', justifyContent: 'space-between', alignItems: 'flex-start', gap: 14 }}>
        <div style={{ opacity: kA }}><PyChip size={P ? 32 : 34} text={keyLabel} /></div>
      </div>
      <Box style={{ left: S.x, top: yKey + (P ? 66 : 62), width: S.w, height: P ? 330 : 280, padding: P ? '20px 24px' : '22px 30px', overflow: 'hidden', ...rise(kA) }}>
        <div style={{ fontFamily: MONO, fontSize: P ? 25 : 30, lineHeight: 1.22, color: CLAUDE.CARD, wordBreak: 'break-all' }}>{digits.slice(0, shown)}</div>
      </Box>
      <div style={{ position: 'absolute', left: S.x, top: P ? yKey + 66 + 330 + 18 : yKey + 62 + 280 + 16, ...rise(rA) }}><Pill text={P ? record916 : record} size={P ? 32 : 34} /></div>
      <Spark st={st} text={''} at={0.9} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// RsaProof — B08
// ===========================================================================
export const rsaProofSchema = z.object({
  title: z.string().default('What it protects online'),
  left: z.string().default('your browser'),
  right: z.string().default('your bank'),
  certTitle: z.string().default('certificate'),
  certLine: z.string().default('this really is your bank'),
  signed: z.string().default('signed with RSA'),
  stream: z.string().default('your data: scrambled by AES'),
  faster: z.string().default('AES: a faster cipher'),
  sparkLine: z.string().default('RSA proves who; AES hides what.'),
  durationSeconds: z.number().optional(),
});
export const rsaProofMeta = durMeta(4.7);
export const RsaProof: React.FC<z.infer<typeof rsaProofSchema>> = ({ title, left, right, certTitle, certLine, signed, stream, faster, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const dev = ease(ramp(t, 0.02, 0.1));
  const cert = ease(ramp(t, 0.1, 0.2));
  const stamp = ease(ramp(t, 0.24, 0.32));
  const lockA = ease(ramp(t, 0.36, 0.44));
  const flowA = ease(ramp(t, 0.54, 0.62));
  const flow = ramp(t, 0.54, 1);
  const dY = P ? 290 : 200, dH = P ? 260 : 270, dW = P ? 360 : 440;
  const sx0 = S.x + dW + 16, sx1 = S.r - dW - 16;
  const cd = P ? { x: S.x, y: 740, w: S.w, h: 360 } : { x: S.x + 380, y: 560, w: 960, h: 330 };
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      {[left, right].map((lab, i) => (
        <Box key={i} style={{ left: i === 0 ? S.x : S.r - dW, top: dY, width: dW, height: dH, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 20, ...rise(dev) }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
            {i === 0 ? <Laptop size={P ? 96 : 110} color={CLAUDE.CARD} /> : <Server size={P ? 104 : 118} color={CLAUDE.CARD} />}
            {i === 0 && lockA > 0 && <div style={{ opacity: lockA }}><Padlock size={P ? 54 : 60} color={PINK} open={1 - lockA} /></div>}
          </div>
          <span style={{ fontFamily: SANS, fontSize: P ? 44 : 48, color: CLAUDE.CARD }}>{lab}</span>
        </Box>
      ))}
      <div style={{ position: 'absolute', left: sx0, top: dY + dH / 2 - 6, width: (sx1 - sx0) * dev, height: 12, borderRadius: 6, background: CLAUDE.INK }} />
      {flowA > 0 && <div style={{ position: 'absolute', left: sx0, top: dY + dH / 2 - 30, width: sx1 - sx0, height: 60, overflow: 'hidden' }}>
        {Array.from({ length: 6 }).map((_, i) => {
          const x = (((i / 6 + flow * 1.2) % 1) * (sx1 - sx0 + 60)) - 60;
          return <div key={i} style={{ position: 'absolute', left: x, top: 8, width: 44, height: 44, borderRadius: 8, background: ACC_TEXT, opacity: flowA }} />;
        })}
      </div>}
      <div style={{ position: 'absolute', left: P ? S.x : sx0, width: P ? S.w : sx1 - sx0, top: P ? dY + dH + 30 : dY + dH / 2 + 48, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 12, ...rise(flowA) }}>
        <Pill text={stream} size={P ? 40 : 38} accent />
        <Pill text={faster} size={P ? 36 : 34} fill={CLAUDE.INK_SOFT} />
      </div>
      <Box dark={false} style={{ left: cd.x, top: cd.y, width: cd.w, height: cd.h, padding: P ? '34px 40px' : '34px 44px', display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 24, ...rise(cert) }}>
        <span style={{ fontFamily: SERIF, fontSize: P ? 76 : 80, color: CLAUDE.INK, lineHeight: 1 }}>{certTitle}</span>
        <Pill text={certLine} size={P ? 46 : 50} />
        <div style={{ opacity: stamp, transform: `scale(${lerp(1.3, 1, stamp)})`, transformOrigin: 'left center' }}><Pill text={signed} size={P ? 46 : 50} accent /></div>
      </Box>
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// RsaDeadline — B09
// ===========================================================================
export const rsaDeadlineSchema = z.object({
  title: z.string().default('The quantum catch'),
  shorTitle: z.string().default('Algorithms for quantum computation: discrete logarithms and factoring'),
  shorWho: z.string().default('Peter W. Shor'),
  shorVenue: z.string().default('FOCS'),
  shorYear: z.string().default('1994'),
  qc: z.string().default('on a big quantum computer'),
  fastText: z.string().default('found fast'),
  plan: z.string().default('NIST IR 8547 (2026): the plan'),
  steps: z.array(z.object({ year: z.string(), text: z.string() })).default([
    { year: '2024', text: 'new standards: FIPS 203–205' },
    { year: '2030', text: 'RSA deprecated' },
    { year: '2035', text: 'RSA disallowed' },
  ]),
  sparkLine: z.string().default('A deadline, not doom.'),
  durationSeconds: z.number().optional(),
});
export const rsaDeadlineMeta = durMeta(5.2);
export const RsaDeadline: React.FC<z.infer<typeof rsaDeadlineSchema>> = ({ title, shorTitle, shorWho, shorVenue, shorYear, qc, fastText, plan, steps, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const pA = ease(ramp(t, 0.02, 0.12));
  const qA = ease(ramp(t, 0.16, 0.26));
  const planA = ease(ramp(t, 0.46, 0.54));
  const sA = (i: number) => ease(ramp(t, 0.5 + i * 0.08, 0.58 + i * 0.08));
  const lineA = ramp(t, 0.5, 0.8);
  const es = P ? 56 : 64;
  const tlY = P ? 850 : 690;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Paper a={pA} title={shorTitle} who={shorWho} venue={shorVenue} year={shorYear} P={P} ts={P ? 44 : 50}
        style={{ position: 'absolute', left: S.x, top: P ? 290 : 200, width: P ? S.w : 820 }} />
      <div style={{ position: 'absolute', left: P ? S.x : S.x + 900, top: P ? 640 : 210, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 20 }}>
        <div style={{ ...rise(qA) }}><Pill text={qc} size={P ? 40 : 44} fill={CLAUDE.INK_SOFT} /></div>
        <EqCard a={qA} size={es} accent>{[mn(T.n), mo('='), mn(T.p), mo('×'), mn(T.q), h('mspace', { width: '0.5em' }), h('mtext', null, fastText)]}</EqCard>
      </div>
      <div style={{ position: 'absolute', left: S.x, top: tlY - (P ? 0 : 80), ...rise(planA) }}><Pill text={plan} size={P ? 40 : 42} /></div>
      {P ? (
        <>
          <div style={{ position: 'absolute', left: S.x + 22, top: tlY + 110, width: 10, height: 300 * lineA, borderRadius: 5, background: CLAUDE.INK }} />
          {steps.map((s, i) => (
            <div key={i} style={{ position: 'absolute', left: S.x, top: tlY + 90 + i * 150, display: 'flex', alignItems: 'center', gap: 24, ...rise(sA(i)) }}>
              <div style={{ width: 54, height: 54, borderRadius: 27, background: i === 2 ? ACC_TEXT : CLAUDE.INK }} />
              <span style={{ fontFamily: SERIF, fontSize: 78, color: CLAUDE.INK, lineHeight: 1, width: 190 }}>{s.year}</span>
              <Pill text={s.text} size={40} accent={i === 2} fill={i === 0 ? CLAUDE.INK_SOFT : undefined} />
            </div>
          ))}
        </>
      ) : (
        <>
          <div style={{ position: 'absolute', left: S.x + 20, top: tlY + 120, width: (S.w - 300) * lineA, height: 10, borderRadius: 5, background: CLAUDE.INK }} />
          {steps.map((s, i) => (
            <div key={i} style={{ position: 'absolute', left: S.x + i * 620, top: tlY, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 14, ...rise(sA(i)) }}>
              <span style={{ fontFamily: SERIF, fontSize: 80, color: CLAUDE.INK, lineHeight: 1 }}>{s.year}</span>
              <div style={{ width: 50, height: 50, borderRadius: 25, background: i === 2 ? ACC_TEXT : CLAUDE.INK }} />
              <Pill text={s.text} size={40} accent={i === 2} fill={i === 0 ? CLAUDE.INK_SOFT : undefined} />
            </div>
          ))}
        </>
      )}
      <Spark st={st} text={P ? sparkLine : ''} at={0.88} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};
