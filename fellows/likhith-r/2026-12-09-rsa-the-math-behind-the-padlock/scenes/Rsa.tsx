/**
 * Rsa.tsx — reel-local, DUAL-ASPECT Remotion components for
 * claude-hai-rsa ("RSA: The Math Behind the Padlock", @HumanitariansAI).
 *
 * Same contract as Cd.tsx (stage helpers from JevExplainer.tsx): each component lays out natively
 * for 16:9 (<Name>) and 9:16 (<Name>916) — never a crop — and every motion is a pure function of
 * progress, conformed via `durationSeconds`. Every number from OUR run comes from ./rsaData.ts, which
 * is GENERATED from the reel's evidence/rsa_toy.json (Python big integers + numpy, seed 1977).
 * Paper / standards numbers (RSA-250, NIST dates) are citations, listed in the reel's FACTCHECK.md.
 *
 * Math is typeset with MathML (Chrome's native MathML Core) — real superscripts, upright operators,
 * italic variables — never caret strings (docs/MATH-TYPESETTING.md). Equations sit in FILLED INK
 * cards (GATE T lesson: small glyphs inside filled chips, never bare ink on cream); wide accent fills
 * use ACC_TEXT (#A44A32), never SPARK; no mono "→" or "≈" glyphs (drawn SVG arrows instead).
 *
 *   RsaPadlock — B02: the browser padlock (1977 math); laptop ↔ server, anyone on the wire listens
 *   RsaShared  — B03: symmetric cipher: the shared key must travel, and the listener copies it
 *   RsaKeys    — B04: public key locks, private key unlocks; RSA 1977/78; Cocks 1973 → 1997
 *   RsaKeygen  — B05: our tiny key: p, q, n, φ, e, d (e·d ≡ 1 mod φ) with the check
 *   RsaCipher  — B06: R → 82 → c = mᵉ mod n = 4647 → m = cᵈ mod n = 82 → R
 *   RsaFactor  — B07: multiply instant, factor slow (our Pollard's rho timings); RSA-250 record
 *   RsaHttps   — B08: AES carries the data; RSA signs the certificate; TLS 1.3; OAEP padding
 *   RsaQuantum — B09: Shor 1994; NIST FIPS 203/204/205 (Aug 2024); IR 8547 2030 / 2035
 */
import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { z } from 'zod';
import { CLAUDE } from './tokens/claude';
import { SERIF, SANS, MONO, ACC_TEXT, ramp, ease, useStage, durMeta, Bug, Title, Spark } from './JevExplainer';
import { RSA } from './rsaData';

const h = React.createElement;
const T = RSA.tiny;
const fmt = (n: number) => n.toLocaleString('en-US');
const lerp = (a: number, b: number, p: number) => a + (b - a) * p;
const rise = (a: number, px = 16): React.CSSProperties => ({ opacity: a, transform: `translateY(${(1 - a) * px}px)` });

// ---------------------------------------------------------------- MathML helpers
const mi = (s: string) => h('mi', { mathvariant: 'normal', style: { fontStyle: 'italic' } }, s);
const mn = (s: string | number) => h('mn', null, typeof s === 'number' ? String(s) : s);
const mo = (s: string, sp?: string) => h('mo', sp ? { lspace: sp, rspace: sp } : null, s);
const mod = () => h('mo', { lspace: '0.35em', rspace: '0.35em' }, 'mod');
const sup = (b: React.ReactNode, e: React.ReactNode) => h('msup', null, b, e);
const MathEq: React.FC<{ size: number; color?: string; children?: React.ReactNode }> = ({ size, color, children }) =>
  h('math', { display: 'inline', style: { fontFamily: SERIF, fontSize: size, color: color ?? CLAUDE.CARD, lineHeight: 1.1 } },
    h('mrow', null, children));

// ---------------------------------------------------------------- small pieces
const Pill: React.FC<{ text: string; size: number; a?: number; accent?: boolean; fill?: string; mono?: boolean; serif?: boolean; style?: React.CSSProperties; children?: React.ReactNode }> =
  ({ text, size, a = 1, accent, fill, mono, serif, style, children }) => (
  <span style={{
    display: 'inline-flex', alignItems: 'center', gap: size * 0.35, padding: `${size * 0.18}px ${size * 0.45}px`, borderRadius: size, boxSizing: 'border-box',
    background: fill ?? (accent ? ACC_TEXT : CLAUDE.INK), fontFamily: mono ? MONO : serif ? SERIF : SANS, fontSize: size, lineHeight: 1.1,
    color: CLAUDE.CARD, opacity: a, whiteSpace: 'pre', flexShrink: 0, ...style,
  }}>{children}{text}</span>
);

const Arrow: React.FC<{ size: number; color?: string; dir?: 'r' | 'd' | 'l'; a?: number }> = ({ size, color, dir = 'r', a = 1 }) => (
  <svg viewBox="0 0 24 20" width={size} height={size * 0.83} style={{ flexShrink: 0, opacity: a, color: color ?? CLAUDE.INK, transform: dir === 'd' ? 'rotate(90deg)' : dir === 'l' ? 'rotate(180deg)' : undefined }}>
    <path d="M2 10H21M13 2.5L21 10L13 17.5" fill="none" stroke="currentColor" strokeWidth={3} strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

const Padlock: React.FC<{ size: number; color: string; open?: number }> = ({ size, color, open = 0 }) => (
  <svg viewBox="0 0 40 48" width={size} height={size * 1.2} style={{ flexShrink: 0 }}>
    <path d={`M11 22V${15 - open * 6}a9 9 0 0 1 18 0V${lerp(22, 15 - open * 6, open)}`} fill="none" stroke={color} strokeWidth={4.5} strokeLinecap="round"
      transform={`translate(${open * 9} 0)`} />
    <rect x={5} y={21} width={30} height={24} rx={5} fill={color} />
  </svg>
);

const Key: React.FC<{ size: number; color: string }> = ({ size, color }) => (
  <svg viewBox="0 0 56 24" width={size * 2.33} height={size} style={{ flexShrink: 0 }}>
    <circle cx={12} cy={12} r={8.5} fill="none" stroke={color} strokeWidth={5} />
    <path d="M20 12H52M42 12V20M49 12V18" fill="none" stroke={color} strokeWidth={5} strokeLinecap="round" />
  </svg>
);

const Laptop: React.FC<{ size: number; color: string }> = ({ size, color }) => (
  <svg viewBox="0 0 60 40" width={size * 1.5} height={size} style={{ flexShrink: 0 }}>
    <rect x={9} y={3} width={42} height={27} rx={3} fill="#C9C4B5" stroke={color} strokeWidth={4} />
    <path d="M3 36H57" stroke={color} strokeWidth={5} strokeLinecap="round" />
  </svg>
);

const Server: React.FC<{ size: number; color: string }> = ({ size, color }) => (
  <svg viewBox="0 0 44 48" width={size * 0.92} height={size} style={{ flexShrink: 0 }}>
    {[3, 18, 33].map((y) => (
      <g key={y}><rect x={3} y={y} width={38} height={12} rx={3} fill="#C9C4B5" stroke={color} strokeWidth={4} /><circle cx={33} cy={y + 6} r={2.6} fill="#888273" /></g>
    ))}
  </svg>
);

const Box: React.FC<{ style?: React.CSSProperties; dark?: boolean; children?: React.ReactNode }> = ({ style, dark = true, children }) => (
  <div style={{ position: 'absolute', boxSizing: 'border-box', borderRadius: 18, background: dark ? CLAUDE.INK : CLAUDE.CARD,
    border: dark ? undefined : `3px solid ${CLAUDE.BORDER}`, ...style }}>{children}</div>
);

const EqCard: React.FC<{ a: number; size: number; label?: string; labelSize?: number; accent?: boolean; style?: React.CSSProperties; children?: React.ReactNode }> =
  ({ a, size, label, labelSize, accent, style, children }) => (
  <div style={{ display: 'flex', alignItems: 'center', gap: size * 0.5, boxSizing: 'border-box', borderRadius: 16,
    background: accent ? ACC_TEXT : CLAUDE.INK, padding: `${size * 0.32}px ${size * 0.55}px`, ...rise(a, 14), ...style }}>
    {label && <Pill text={label} size={labelSize ?? size * 0.6} fill={accent ? '#7E3826' : CLAUDE.INK_SOFT} />}
    <MathEq size={size}>{children}</MathEq>
  </div>
);

const PyChip: React.FC<{ size: number; text?: string; a?: number }> = ({ size, text = 'our run · Python + numpy', a = 1 }) => (
  <Pill text={text} size={size} fill={CLAUDE.INK_SOFT} a={a}>
    <Img src={staticFile('logos/python/python-01.svg')} style={{ width: size * 1.15, height: size * 1.15 }} />
  </Pill>
);

const Paper: React.FC<{ a: number; title: string; who: string; venue: string; year: string; P: boolean; ts?: number; style?: React.CSSProperties }> = ({ a, title, who, venue, year, P, ts, style }) => (
  <div style={{ boxSizing: 'border-box', borderRadius: 16, background: CLAUDE.INK, padding: P ? '26px 34px' : '30px 38px',
    display: 'flex', flexDirection: 'column', gap: P ? 18 : 20, ...rise(a, 18), ...style }}>
    <div style={{ fontFamily: SERIF, fontSize: ts ?? (P ? 48 : 52), lineHeight: 1.12, color: CLAUDE.CARD }}>{title}</div>
    <div style={{ display: 'flex', alignItems: 'baseline', justifyContent: 'space-between', gap: 20 }}>
      <div style={{ fontFamily: SANS, fontSize: P ? 36 : 38, color: CLAUDE.CARD, lineHeight: 1.25 }}>{who}<br />{venue}</div>
      <div style={{ fontFamily: SERIF, fontSize: P ? 84 : 92, color: CLAUDE.CARD, lineHeight: 1 }}>{year}</div>
    </div>
  </div>
);

// two pills joined by an arrow, the second on its own line (never a dangling arrow)
const Pair: React.FC<{ a: number; first: string; second: string; size: number; accentFirst?: boolean; accentSecond?: boolean }> = ({ a, first, second, size, accentFirst, accentSecond }) => (
  <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: size * 0.3, ...rise(a) }}>
    <Pill text={first} size={size} accent={accentFirst} />
    <div style={{ display: 'flex', alignItems: 'center', gap: size * 0.4, paddingLeft: size * 0.6 }}>
      <Arrow size={size * 1.3} />
      <Pill text={second} size={size} accent={accentSecond} />
    </div>
  </div>
);

// ===========================================================================
// RsaPadlock — B02
// ===========================================================================
export const rsaPadlockSchema = z.object({
  title: z.string().default('Trust in a padlock'),
  url: z.string().default('https://your-bank.example'),
  year: z.string().default('math from 1977'),
  left: z.string().default('your laptop'),
  right: z.string().default('a server'),
  listener: z.string().default('anyone on the wire can listen'),
  question: z.string().default('How do strangers share a secret?'),
  question916: z.string().default('How do strangers\nshare a secret?'),
  sparkLine: z.string().default('A secret, in public?'),
  durationSeconds: z.number().optional(),
});
export const rsaPadlockMeta = durMeta(5.6);
export const RsaPadlock: React.FC<z.infer<typeof rsaPadlockSchema>> = ({ title, url, year, left, right, listener, question, question916, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const bar = ease(ramp(t, 0.02, 0.12));
  const yr = ease(ramp(t, 0.16, 0.26));
  const dev = ease(ramp(t, 0.38, 0.5));
  const lis = ease(ramp(t, 0.55, 0.65));
  const q = ease(ramp(t, 0.66, 0.76));
  const pkt = ramp(t, 0.5, 0.95);
  const barY = P ? 300 : 205, barH = P ? 124 : 132;
  const devY = P ? 570 : 450, devW = P ? 380 : 480, devH = P ? 300 : 290;
  const wireY = devY + devH / 2;
  const wx0 = S.x + devW + 20, wx1 = S.r - devW - 20;
  const midX = (wx0 + wx1) / 2;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Box style={{ left: S.x, top: barY, width: S.w, height: barH, display: 'flex', alignItems: 'center', gap: 28, padding: '0 36px', ...rise(bar) }}>
        <Padlock size={P ? 56 : 64} color={CLAUDE.CARD} />
        <span style={{ fontFamily: MONO, fontSize: P ? 46 : 60, color: CLAUDE.CARD, whiteSpace: 'pre' }}>{url}</span>
      </Box>
      <div style={{ position: 'absolute', left: S.x + 24, top: barY + barH + 24, ...rise(yr) }}>
        <Pill text={year} size={P ? 48 : 50} accent />
      </div>
      {[left, right].map((lab, i) => (
        <Box key={i} style={{ left: i === 0 ? S.x : S.r - devW, top: devY, width: devW, height: devH, display: 'flex', flexDirection: 'column',
          alignItems: 'center', justifyContent: 'center', gap: 24, ...rise(dev) }}>
          {i === 0 ? <Laptop size={P ? 120 : 130} color={CLAUDE.CARD} /> : <Server size={P ? 130 : 140} color={CLAUDE.CARD} />}
          <span style={{ fontFamily: SANS, fontSize: P ? 46 : 50, color: CLAUDE.CARD }}>{lab}</span>
        </Box>
      ))}
      <div style={{ position: 'absolute', left: wx0, top: wireY - 6, width: (wx1 - wx0) * dev, height: 12, borderRadius: 6, background: CLAUDE.INK }} />
      {pkt > 0 && <div style={{ position: 'absolute', left: lerp(wx0, wx1 - 36, pkt), top: wireY - 18, width: 36, height: 36, borderRadius: 8, background: '#888273' }} />}
      <div style={{ position: 'absolute', left: midX - 6, top: wireY + 20, width: 12, height: (P ? 150 : 80) * lis, borderRadius: 6, background: ACC_TEXT }} />
      <div style={{ position: 'absolute', left: P ? S.x : midX - 400, width: P ? S.w : 800, top: wireY + (P ? 180 : 112), display: 'flex', justifyContent: 'center', ...rise(lis) }}>
        <Pill text={listener} size={P ? 46 : 48} accent />
      </div>
      <div style={{ position: 'absolute', left: S.x, width: S.w, top: P ? 1060 : 838, display: 'flex', justifyContent: 'center', ...rise(q) }}>
        <span style={{ fontFamily: SERIF, fontSize: P ? 96 : 84, color: CLAUDE.INK, textAlign: 'center', lineHeight: 1.05, whiteSpace: 'pre' }}>{P ? question916 : question}</span>
      </div>
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// RsaShared — B03
// ===========================================================================
export const rsaSharedSchema = z.object({
  title: z.string().default('One key, two copies'),
  kind: z.string().default('normal (symmetric) cipher: the same key on both sides'),
  kind916: z.string().default('normal cipher: one shared key'),
  left: z.string().default('your laptop'),
  right: z.string().default('a server'),
  travel: z.string().default('the key must travel first'),
  copied: z.string().default('copied'),
  listener: z.string().default('the listener'),
  after: z.string().default('now the listener can unlock everything'),
  after916: z.string().default('now it can unlock everything'),
  sparkLine: z.string().default('The key is the problem.'),
  durationSeconds: z.number().optional(),
});
export const rsaSharedMeta = durMeta(4.1);
export const RsaShared: React.FC<z.infer<typeof rsaSharedSchema>> = ({ title, kind, kind916, left, right, travel, copied, listener, after, after916, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const kIn = ease(ramp(t, 0.02, 0.12));
  const dev = ease(ramp(t, 0.06, 0.16));
  const trv = ease(ramp(t, 0.2, 0.28));
  const mv = ease(ramp(t, 0.25, 0.5));
  const cp = ease(ramp(t, 0.45, 0.56));
  const af = ease(ramp(t, 0.66, 0.76));
  const devY = P ? 410 : 310, devW = P ? 380 : 480, devH = P ? 300 : 290;
  const wireY = devY + devH / 2;
  const wx0 = S.x + devW + 20, wx1 = S.r - devW - 20;
  const ks = P ? 36 : 44;
  const keyW = ks * 2.33;
  const keyX = lerp(wx0 + 6, wx1 - keyW - 6, mv);
  const midX = (wx0 + wx1) / 2;
  const travY = P ? devY + devH + 30 : wireY + 30;
  const lisY = P ? 860 : 650, lisW = P ? 560 : 600, lisH = P ? 180 : 170;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 296 : 205, width: S.w, ...rise(kIn) }}>
        <Pill text={P ? kind916 : kind} size={P ? 44 : 46} />
      </div>
      {[left, right].map((lab, i) => (
        <Box key={i} style={{ left: i === 0 ? S.x : S.r - devW, top: devY, width: devW, height: devH, display: 'flex', flexDirection: 'column',
          alignItems: 'center', justifyContent: 'center', gap: 22, ...rise(dev) }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 20 }}>
            <Padlock size={P ? 70 : 80} color={CLAUDE.CARD} />
            {(i === 0 || mv > 0.98) && <Key size={ks} color={CLAUDE.CARD} />}
          </div>
          <span style={{ fontFamily: SANS, fontSize: P ? 46 : 50, color: CLAUDE.CARD }}>{lab}</span>
        </Box>
      ))}
      <div style={{ position: 'absolute', left: wx0, top: wireY - 6, width: (wx1 - wx0) * dev, height: 12, borderRadius: 6, background: CLAUDE.INK }} />
      {mv > 0 && mv < 0.98 && <div style={{ position: 'absolute', left: keyX, top: wireY - ks - 24 }}><Key size={ks} color={CLAUDE.INK} /></div>}
      <div style={{ position: 'absolute', left: P ? S.x : wx0, width: P ? S.w : wx1 - wx0, top: travY, display: 'flex', justifyContent: 'center', ...rise(trv) }}>
        <Pill text={travel} size={P ? 42 : 40} fill={CLAUDE.INK_SOFT} />
      </div>
      <Box style={{ left: S.x + (S.w - lisW) / 2, top: lisY, width: lisW, height: lisH, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 24, ...rise(cp) }}>
        <Key size={ks} color="#E8B5A2" />
        <span style={{ fontFamily: SANS, fontSize: P ? 48 : 50, color: CLAUDE.CARD }}>{listener}</span>
      </Box>
      <div style={{ position: 'absolute', left: S.x + (S.w + lisW) / 2 - (P ? 110 : 120), top: lisY - 38, ...rise(cp) }}><Pill text={copied} size={P ? 42 : 44} accent /></div>
      <div style={{ position: 'absolute', left: S.x, width: S.w, top: lisY + lisH + (P ? 60 : 34), display: 'flex', justifyContent: 'center', ...rise(af) }}>
        <Pill text={P ? after916 : after} size={P ? 46 : 46} />
      </div>
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// RsaKeys — B04
// ===========================================================================
export const rsaKeysSchema = z.object({
  title: z.string().default('Two keys, not one'),
  pub: z.string().default('public key · anyone can lock'),
  priv: z.string().default('private key · only you unlock'),
  msg: z.string().default('message'),
  locked: z.string().default('locked'),
  paperTitle: z.string().default('A Method for Obtaining Digital Signatures and Public-Key Cryptosystems'),
  paperWho: z.string().default('Rivest, Shamir & Adleman'),
  paperVenue: z.string().default('Communications of the ACM'),
  paperYear: z.string().default('1978'),
  timeline: z.array(z.string()).default(['1973 · Cocks at GCHQ, kept secret', '1976 · Diffie & Hellman: the idea', '1977 · RSA written up at MIT', '1997 · GCHQ declassifies Cocks']),
  timeline916: z.array(z.string()).default(['1973 Cocks · GCHQ', '1976 Diffie–Hellman', '1977 RSA · MIT', '1997 declassified']),
  sparkLine: z.string().default('Lock and key, split.'),
  durationSeconds: z.number().optional(),
});
export const rsaKeysMeta = durMeta(6.8);
export const RsaKeys: React.FC<z.infer<typeof rsaKeysSchema>> = ({ title, pub, priv, msg, locked, paperTitle, paperWho, paperVenue, paperYear, timeline, timeline916, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const pIn = ease(ramp(t, 0.02, 0.1));
  const lock = ease(ramp(t, 0.12, 0.2));
  const vIn = ease(ramp(t, 0.22, 0.3));
  const open = ease(ramp(t, 0.3, 0.38));
  const paper = ease(ramp(t, 0.46, 0.56));
  const tl = (i: number) => ease(ramp(t, 0.6 + i * 0.06, 0.66 + i * 0.06));
  const colW = P ? S.w : 800;
  const ps = P ? 44 : 48;
  const items = P ? timeline916 : timeline;
  const isLocked = lock > 0.5 && open < 0.5;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 296 : 215, width: colW, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: P ? 24 : 40 }}>
        <div style={{ ...rise(pIn) }}><Pill text={pub} size={ps}><Key size={ps * 0.8} color={CLAUDE.CARD} /></Pill></div>
        <Box style={{ position: 'relative', width: P ? 620 : 640, height: P ? 230 : 340, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 30 }}>
          <Padlock size={P ? 84 : 110} color={isLocked ? '#E8B5A2' : CLAUDE.CARD} open={1 - lock + open} />
          <span style={{ fontFamily: SERIF, fontSize: P ? 84 : 100, color: CLAUDE.CARD }}>{isLocked ? locked : msg}</span>
        </Box>
        <div style={{ ...rise(vIn) }}><Pill text={priv} size={ps} accent><Key size={ps * 0.8} color={CLAUDE.CARD} /></Pill></div>
      </div>
      <div style={{ position: 'absolute', left: P ? S.x : S.x + colW + 70, top: P ? 790 : 215, width: P ? S.w : S.w - colW - 70, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: P ? 22 : 30 }}>
        <Paper a={paper} title={paperTitle} who={paperWho} venue={paperVenue} year={paperYear} P={P} style={{ width: '100%' }} />
        <div style={{ display: 'flex', flexDirection: P ? 'row' : 'column', flexWrap: 'wrap', alignItems: 'flex-start', gap: P ? 16 : 16 }}>
          {items.map((s, i) => <Pill key={i} text={s} size={P ? 40 : 42} a={tl(i)} accent={i === 0} />)}
        </div>
      </div>
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// RsaKeygen — B05
// ===========================================================================
export const rsaKeygenSchema = z.object({
  title: z.string().default('A tiny key, step by step'),
  primesLabel: z.string().default('two primes'),
  eLabel: z.string().default('shares no factor with φ'),
  checkLabel: z.string().default('check'),
  pubLabel: z.string().default('public key'),
  privLabel: z.string().default('private key'),
  sparkLine: z.string().default('Easy to build.'),
  durationSeconds: z.number().optional(),
});
export const rsaKeygenMeta = durMeta(5.4);
export const RsaKeygen: React.FC<z.infer<typeof rsaKeygenSchema>> = ({ title, primesLabel, eLabel, checkLabel, pubLabel, privLabel, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const r = (i: number) => ease(ramp(t, [0.02, 0.16, 0.32, 0.48, 0.58, 0.68][i], [0.1, 0.24, 0.4, 0.56, 0.66, 0.76][i]));
  const keys = ease(ramp(t, 0.78, 0.86));
  const es = P ? 56 : 60;
  const ls = P ? 32 : 34;
  const sp = (w: string) => h('mspace', { width: w });
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 296 : 196, width: P ? S.w : 1200, display: 'flex', flexDirection: 'column', gap: P ? 24 : 20, alignItems: 'flex-start' }}>
        <EqCard a={r(0)} size={es} label={primesLabel} labelSize={ls}>{[mi('p'), mo('='), mn(T.p), mo(',', '0em'), sp('0.8em'), mi('q'), mo('='), mn(T.q)]}</EqCard>
        <EqCard a={r(1)} size={es}>{[mi('n'), mo('='), mi('p'), mo('×'), mi('q'), mo('='), mn(T.n)]}</EqCard>
        <EqCard a={r(2)} size={es}>{[mi('φ'), mo('='), mo('('), mi('p'), mo('−'), mn(1), mo(')'), mo('('), mi('q'), mo('−'), mn(1), mo(')'), mo('='), mn(T.phi)]}</EqCard>
        <EqCard a={r(3)} size={es} label={eLabel} labelSize={ls}>{[mi('e'), mo('='), mn(T.e)]}</EqCard>
        <EqCard a={r(4)} size={es}>{[mi('e'), mo('×'), mi('d'), mo('≡'), mn(1), sp('0.4em'), mo('('), h('mi', { mathvariant: 'normal' }, 'mod'), sp('0.3em'), mi('φ'), mo(')'),
          sp('0.7em'), mi('d'), mo('='), mn(T.d)]}</EqCard>
        <EqCard a={r(5)} size={P ? 48 : 56} label={checkLabel} labelSize={ls}>{[mn(T.e), mo('×'), mn(T.d), mo('='), mn(T.ed), mo('='), mn(T.k), mo('×'), mn(T.phi), mo('+'), mn(1)]}</EqCard>
      </div>
      <div style={{ position: 'absolute', left: P ? S.x : S.x + 1290, top: P ? 1090 : 300, width: P ? S.w : S.r - S.x - 1290, display: 'flex', flexDirection: P ? 'row' : 'column', alignItems: 'flex-start', gap: P ? 20 : 30, flexWrap: 'wrap' }}>
        <EqCard a={keys} size={P ? 52 : 62} label={pubLabel} labelSize={ls}>{[mo('('), mi('n'), mo(',', '0em'), sp('0.3em'), mi('e'), mo(')')]}</EqCard>
        <EqCard a={keys} size={P ? 52 : 62} label={privLabel} labelSize={ls} accent>{[mi('d')]}</EqCard>
        <div style={{ opacity: keys }}><PyChip size={P ? 32 : 32} /></div>
      </div>
      <Spark st={st} text={sparkLine} at={0.88} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// RsaCipher — B06
// ===========================================================================
export const rsaCipherSchema = z.object({
  title: z.string().default('Lock, send, unlock'),
  lockLabel: z.string().default('lock with (n, e)'),
  openLabel: z.string().default('unlock with d'),
  wireLabel: z.string().default('sent in the open'),
  sparkLine: z.string().default('Same letter, back.'),
  durationSeconds: z.number().optional(),
});
export const rsaCipherMeta = durMeta(3.7);
export const RsaCipher: React.FC<z.infer<typeof rsaCipherSchema>> = ({ title, lockLabel, openLabel, wireLabel, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const tile = (i: number) => ease(ramp(t, [0.02, 0.08, 0.3, 0.62, 0.7][i], [0.08, 0.14, 0.38, 0.68, 0.76][i]));
  const e1 = ease(ramp(t, 0.12, 0.22));
  const e2 = ease(ramp(t, 0.46, 0.56));
  const vals = [T.msg_char, String(T.m), String(T.c), String(T.m_back), T.msg_char];
  const tw = P ? 160 : 260, th = P ? 150 : 190, gap = P ? 38 : 80;
  const rowW = 5 * tw + 4 * gap;
  const rx = S.x + (S.w - rowW) / 2, ry = P ? 330 : 205;
  const es = P ? 52 : 70;
  const aw = P ? 32 : 56;
  const col = P ? { flexDirection: 'column' as const, alignItems: 'flex-start' as const, gap: 14 } : undefined;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      {vals.map((v, i) => (
        <React.Fragment key={i}>
          <Box style={{ left: rx + i * (tw + gap), top: ry, width: tw, height: th, display: 'flex', alignItems: 'center', justifyContent: 'center',
            background: i === 2 ? ACC_TEXT : CLAUDE.INK, ...rise(tile(i)) }}>
            <span style={{ fontFamily: i === 0 || i === 4 ? SERIF : MONO, fontSize: i === 0 || i === 4 ? (P ? 92 : 118) : (P ? 46 : 70), color: CLAUDE.CARD }}>{v}</span>
          </Box>
          {i < 4 && <div style={{ position: 'absolute', left: rx + i * (tw + gap) + tw + (gap - aw) / 2, top: ry + th / 2 - aw * 0.42 }}>
            <Arrow size={aw} a={tile(i + 1)} /></div>}
        </React.Fragment>
      ))}
      <div style={{ position: 'absolute', left: rx + 2 * (tw + gap) - 100, width: tw + 200, top: ry + th + 20, display: 'flex', justifyContent: 'center', ...rise(tile(2)) }}>
        <Pill text={wireLabel} size={P ? 34 : 40} fill={CLAUDE.INK_SOFT} />
      </div>
      <div style={{ position: 'absolute', left: S.x, top: P ? 640 : 530, width: S.w, display: 'flex', flexDirection: 'column', gap: P ? 34 : 36, alignItems: P ? 'flex-start' : 'center' }}>
        <EqCard a={e1} size={es} label={lockLabel} labelSize={P ? 32 : 38} style={col}>
          {[mi('c'), mo('='), sup(mi('m'), mi('e')), mod(), mi('n'), mo('='), sup(mn(T.m), mn(T.e)), mod(), mn(T.n), mo('='), mn(T.c)]}
        </EqCard>
        <EqCard a={e2} size={es} label={openLabel} labelSize={P ? 32 : 38} accent style={col}>
          {[mi('m'), mo('='), sup(mi('c'), mi('d')), mod(), mi('n'), mo('='), sup(mn(T.c), mn(T.d)), mod(), mn(T.n), mo('='), mn(T.m_back)]}
        </EqCard>
        <div style={{ opacity: e2 }}><PyChip size={P ? 32 : 34} text="our run · Python big integers" /></div>
      </div>
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// RsaFactor — B07
// ===========================================================================
export const rsaFactorSchema = z.object({
  title: z.string().default('Easy one way only'),
  fast: z.string().default('instant'),
  slow: z.string().default('a search'),
  chartLabel: z.string().default("our run: time to factor n (Pollard's rho, log scale)"),
  chartLabel916: z.string().default('factoring time, our run (log scale)'),
  keygenLabel: z.string().default('making a 2,048-bit key: '),
  recordTitle: z.string().default('RSA-250 · 829 bits'),
  recordLines: z.array(z.string()).default(['factored February 2020', 'roughly 2,700 core-years']),
  realKeys: z.string().default('real keys: 2,048 bits or more'),
  sparkLine: z.string().default('Hard the other way.'),
  durationSeconds: z.number().optional(),
});
export const rsaFactorMeta = durMeta(6.7);
export const RsaFactor: React.FC<z.infer<typeof rsaFactorSchema>> = ({ title, fast, slow, chartLabel, chartLabel916, keygenLabel, recordTitle, recordLines, realKeys, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const eqA = ease(ramp(t, 0.02, 0.1));
  const eqB = ease(ramp(t, 0.08, 0.16));
  const bars = ramp(t, 0.2, 0.5);
  const rat = ease(ramp(t, 0.46, 0.54));
  const rec = ease(ramp(t, 0.58, 0.68));
  const real = ease(ramp(t, 0.72, 0.8));
  const F = RSA.factor;
  const lmin = Math.log10(F[0].rho), lmax = Math.log10(F[F.length - 1].rho);
  const chX = S.x, chY = P ? 500 : 340, chW = P ? S.w : 1060, chH = P ? 290 : 400;
  const barTop = chY + (P ? 70 : 76);
  const bw = chW / F.length;
  const kg = RSA.timing[RSA.timing.length - 1].keygen;
  const es = P ? 44 : 60;
  const us = (s: number) => (s < 1e-3 ? `${(s * 1e6).toFixed(0)} µs` : `${(s * 1e3).toFixed(1)} ms`);
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 290 : 196, width: S.w, display: 'flex', flexDirection: P ? 'column' : 'row', alignItems: 'flex-start', gap: P ? 14 : 30 }}>
        <EqCard a={eqA} size={es} label={fast} labelSize={P ? 30 : 34}>{[mn(T.p), mo('×'), mn(T.q), mo('='), mn(T.n)]}</EqCard>
        <EqCard a={eqB} size={es} label={slow} labelSize={P ? 30 : 34} accent>{[mn(T.n), mo('='), mo('?'), mo('×'), mo('?')]}</EqCard>
      </div>
      <div style={{ position: 'absolute', left: chX, top: chY, opacity: ease(ramp(t, 0.18, 0.24)) }}>
        <Pill text={P ? chartLabel916 : chartLabel} size={P ? 32 : 34} fill={CLAUDE.INK_SOFT} />
      </div>
      {F.map((f, i) => {
        const v = 0.2 + 0.8 * (Math.log10(f.rho) - lmin) / (lmax - lmin);  // floor keeps the shortest bar above GATE T's 9:16 run floor
        const grow = ease(ramp(bars, i / F.length * 0.7, i / F.length * 0.7 + 0.3));
        const hh = chH * v * grow;
        const last = i === F.length - 1;
        return <div key={i} style={{ position: 'absolute', left: chX + i * bw + bw * 0.14, top: barTop + chH - hh, width: bw * 0.72, height: hh, borderRadius: 6, background: last ? ACC_TEXT : CLAUDE.INK }} />;
      })}
      <div style={{ position: 'absolute', left: chX, top: barTop + chH + 16, width: chW, display: 'flex', justifyContent: 'space-between', opacity: ease(ramp(bars, 0.1, 0.3)) }}>
        <Pill text={`20 bits · ${us(F[0].rho)}`} size={P ? 32 : 34} />
        <Pill text={`60 bits · ${us(F[F.length - 1].rho)}`} size={P ? 32 : 34} accent />
      </div>
      <div style={{ position: 'absolute', left: chX, top: barTop + 6, opacity: rat }}>
        <Pill text={`×${fmt(Math.round(RSA.rhoRatio))} slower`} size={P ? 42 : 46} accent />
      </div>
      <div style={{ position: 'absolute', left: P ? S.x : S.x + chW + 60, top: P ? 975 : 340, width: P ? S.w : S.w - chW - 60, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: P ? 18 : 26 }}>
        <div style={{ opacity: rat }}><PyChip size={P ? 32 : 32} text={`${keygenLabel}${kg.toFixed(2)} s`} /></div>
        <div style={{ boxSizing: 'border-box', borderRadius: 16, background: CLAUDE.INK, padding: P ? '20px 30px' : '28px 34px', display: 'flex', flexDirection: P ? 'row' : 'column', flexWrap: 'wrap',
          gap: P ? '6px 24px' : 12, alignItems: P ? 'baseline' : 'flex-start', width: P ? '100%' : undefined, ...rise(rec) }}>
          <span style={{ fontFamily: SERIF, fontSize: P ? 58 : 66, color: CLAUDE.CARD }}>{recordTitle}</span>
          {recordLines.map((l, i) => <span key={i} style={{ fontFamily: SANS, fontSize: P ? 38 : 44, color: CLAUDE.CARD }}>{l}</span>)}
        </div>
        <div style={{ ...rise(real) }}><Pill text={realKeys} size={P ? 40 : 42} accent /></div>
      </div>
      <Spark st={st} text={sparkLine} at={0.88} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// RsaHttps — B08
// ===========================================================================
export const rsaHttpsSchema = z.object({
  title: z.string().default('What RSA actually protects'),
  title916: z.string().default('What RSA protects'),
  left: z.string().default('your browser'),
  right: z.string().default('the site'),
  stream: z.string().default('your data: AES'),
  certTitle: z.string().default('certificate'),
  certLine: z.string().default('this is the real site'),
  signed: z.string().default('signed with RSA'),
  slowLabel: z.string().default('2,048-bit RSA decrypt:'),
  tls: z.array(z.string()).default(['TLS 1.3 (2018): RSA key exchange removed', 'ephemeral Diffie-Hellman instead']),
  pad: z.array(z.string()).default(['textbook RSA: unsafe', 'padded: RSA-OAEP (RFC 8017)']),
  sparkLine: z.string().default('It signs, mostly.'),
  durationSeconds: z.number().optional(),
});
export const rsaHttpsMeta = durMeta(5.5);
export const RsaHttps: React.FC<z.infer<typeof rsaHttpsSchema>> = ({ title, title916, left, right, stream, certTitle, certLine, signed, slowLabel, tls, pad, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const dia = ease(ramp(t, 0.02, 0.1));
  const flow = ramp(t, 0.05, 1);
  const slow = ease(ramp(t, 0.14, 0.22));
  const cert = ease(ramp(t, 0.34, 0.42));
  const stamp = ease(ramp(t, 0.42, 0.48));
  const tl = ease(ramp(t, 0.55, 0.63));
  const pd = ease(ramp(t, 0.68, 0.76));
  const dY = P ? 296 : 200, dH = P ? 220 : 240, dW = P ? 290 : 400;
  const sx0 = S.x + dW + 16, sx1 = S.r - dW - 16;
  const dec = RSA.timing[RSA.timing.length - 1].decrypt;
  const ps = P ? 34 : 40;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={P ? title916 : title} />
      {[left, right].map((lab, i) => (
        <Box key={i} style={{ left: i === 0 ? S.x : S.r - dW, top: dY, width: dW, height: dH, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 18, ...rise(dia) }}>
          {i === 0 ? <Laptop size={P ? 84 : 100} color={CLAUDE.CARD} /> : <Server size={P ? 94 : 108} color={CLAUDE.CARD} />}
          <span style={{ fontFamily: SANS, fontSize: P ? 40 : 46, color: CLAUDE.CARD }}>{lab}</span>
        </Box>
      ))}
      <div style={{ position: 'absolute', left: sx0, top: dY + dH / 2 - 60, width: sx1 - sx0, height: 52, overflow: 'hidden', opacity: dia }}>
        {Array.from({ length: 9 }).map((_, i) => {
          const x = (((i / 9 + flow * 1.5) % 1) * (sx1 - sx0 + 60)) - 60;
          return <div key={i} style={{ position: 'absolute', left: x, top: 8, width: 46, height: 36, borderRadius: 7, background: CLAUDE.INK }} />;
        })}
      </div>
      <div style={{ position: 'absolute', left: sx0, width: sx1 - sx0, top: dY + dH / 2 + 8, display: 'flex', justifyContent: 'center', opacity: dia }}>
        <Pill text={stream} size={P ? 34 : 42} />
      </div>
      <div style={{ position: 'absolute', left: S.x, top: P ? dY + dH + 60 : dY + dH + 60, width: P ? S.w : 1100, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: P ? 30 : 30 }}>
        <div style={{ ...rise(slow) }}><PyChip size={ps} text={`${slowLabel} ${(dec * 1e3).toFixed(1)} ms / 256 bytes`} /></div>
        {P && (
          <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 12, ...rise(cert) }}>
            <Pill text={`${certTitle}: ${certLine}`} size={ps} />
            <div style={{ paddingLeft: ps * 0.6, opacity: stamp }}><Pill text={signed} size={ps} accent /></div>
          </div>
        )}
        <Pair a={tl} first={tls[0]} second={tls[1]} size={ps} />
        <Pair a={pd} first={pad[0]} second={pad[1]} size={ps} accentFirst />
      </div>
      {!P && (
        <Box dark={false} style={{ left: S.x + 1170, top: dY + dH + 60, width: S.r - S.x - 1170, height: 360, padding: '30px 34px', display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 22, ...rise(cert) }}>
          <span style={{ fontFamily: SERIF, fontSize: 72, color: CLAUDE.INK, lineHeight: 1 }}>{certTitle}</span>
          <Pill text={certLine} size={40} />
          <div style={{ opacity: stamp, transform: `scale(${lerp(1.3, 1, stamp)})`, transformOrigin: 'left center' }}><Pill text={signed} size={44} accent /></div>
        </Box>
      )}
      <Spark st={st} text={sparkLine} at={0.86} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// RsaQuantum — B09
// ===========================================================================
export const rsaQuantumSchema = z.object({
  title: z.string().default('The quantum catch'),
  shorTitle: z.string().default('Algorithms for quantum computation: discrete logarithms and factoring'),
  shorWho: z.string().default('Peter W. Shor'),
  shorVenue: z.string().default('FOCS'),
  shorYear: z.string().default('1994'),
  splitLabel: z.string().default('on a large quantum computer'),
  found: z.string().default('found fast'),
  nistHead: z.string().default('NIST post-quantum standards · 2024'),
  nistHead916: z.string().default('NIST standards · August 2024'),
  fipsDate: z.string().default('published August 2024'),
  fips: z.array(z.string()).default(['FIPS 203 · ML-KEM', 'FIPS 204 · ML-DSA', 'FIPS 205 · SLH-DSA']),
  irLabel: z.string().default('NIST IR 8547 (2026): RSA is'),
  dep: z.string().default('deprecated after 2030'),
  dis: z.string().default('disallowed after 2035'),
  sparkLine: z.string().default('A deadline, not doom.'),
  durationSeconds: z.number().optional(),
});
export const rsaQuantumMeta = durMeta(6.3);
export const RsaQuantum: React.FC<z.infer<typeof rsaQuantumSchema>> = ({ title, shorTitle, shorWho, shorVenue, shorYear, splitLabel, found, nistHead, nistHead916, fipsDate, fips, irLabel, dep, dis, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const sh = ease(ramp(t, 0.02, 0.12));
  const sp = ease(ramp(t, 0.22, 0.32));
  const ni = ease(ramp(t, 0.44, 0.52));
  const fp = (i: number) => ease(ramp(t, 0.5 + i * 0.04, 0.56 + i * 0.04));
  const ir = ease(ramp(t, 0.66, 0.72));
  const d1 = ease(ramp(t, 0.7, 0.76));
  const d2 = ease(ramp(t, 0.76, 0.82));
  const colW = P ? S.w : 820;
  const ps = P ? 38 : 44;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 296 : 205, width: colW, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: P ? 20 : 30 }}>
        <Paper a={sh} title={shorTitle} who={shorWho} venue={shorVenue} year={shorYear} P={P} ts={P ? 46 : 54} style={{ width: '100%' }} />
        <div style={{ ...rise(sp) }}><Pill text={splitLabel} size={ps} fill={CLAUDE.INK_SOFT} /></div>
        <EqCard a={sp} size={P ? 54 : 70}>{[mi('n'), mo('='), mi('p'), mo('×'), mi('q'), h('mspace', { width: '0.5em' }), h('mtext', null, found)]}</EqCard>
      </div>
      <div style={{ position: 'absolute', left: P ? S.x : S.x + colW + 70, top: P ? 870 : 205, width: P ? S.w : S.w - colW - 70, display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: P ? 14 : 20 }}>
        <div style={{ ...rise(ni) }}><Pill text={P ? nistHead916 : nistHead} size={P ? 40 : 42} /></div>
        {!P && <div style={{ ...rise(ni), marginLeft: 24 }}><Pill text={fipsDate} size={36} fill={CLAUDE.INK_SOFT} /></div>}
        {fips.map((f, i) => <Pill key={i} text={f} size={P ? 36 : 46} fill={CLAUDE.INK_SOFT} a={fp(i)} style={{ marginLeft: P ? 0 : 24 }} />)}
        <div style={{ marginTop: P ? 12 : 30, ...rise(ir) }}><Pill text={irLabel} size={ps} /></div>
        <div style={{ display: 'flex', flexDirection: P ? 'row' : 'column', alignItems: P ? 'center' : 'flex-start', gap: ps * 0.3 }}>
          <Pill text={dep} size={ps} a={d1} />
          <div style={{ display: 'flex', alignItems: 'center', gap: ps * 0.4, paddingLeft: P ? 0 : ps * 0.6 }}>
            <Arrow size={ps * 1.3} a={d2} />
            <Pill text={dis} size={ps} accent a={d2} />
          </div>
        </div>
      </div>
      <Spark st={st} text={sparkLine} at={0.88} />
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// shared with RsaLayman.tsx (the 2026-12-09 layman rebuild)
export { h, T, fmt, lerp, rise, mi, mn, mo, mod, sup, MathEq, Pill, Arrow, Padlock, Key, Laptop, Server, Box, EqCard, PyChip, Paper };
