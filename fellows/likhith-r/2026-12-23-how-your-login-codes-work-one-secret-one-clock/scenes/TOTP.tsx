/**
 * TOTP.tsx — reel-local, DUAL-ASPECT Remotion components for claude-hai-totp
 * ("How Your Login Codes Work: One Secret, One Clock", @HumanitariansAI). Layman cut: one idea per beat.
 *
 * Same contract as Merkle.tsx / Rsa.tsx (stage helpers from JevExplainer.tsx): one component per pattern,
 * registered twice (<Name> 1920×1080, <Name>916 1080×1920), laid out natively for each aspect, every motion
 * a pure function of progress, conformed via `durationSeconds`. Every byte, code and number from OUR run comes
 * from ./totpData.ts, GENERATED from the reel's evidence/totp.json (Python stdlib hmac/hashlib/struct; the
 * from-scratch TOTP reproduces RFC 6238 Appendix B 18/18). The demo secret is FAKE ("DEMO-SECRET-NOT-REAL")
 * and labelled so on screen. RFC / NIST / CISA references are citations (FACTCHECK.md).
 *
 * GATE T lessons baked in: small text sits in FILLED chips (white on INK / ACC_TEXT / INK_SOFT / SIB); drawn
 * shapes (phone body, QR modules, server, wires) use #888273 / #B9B3A3 / #C9C4B5, never INK or MUTE; accent
 * fills use ACC_TEXT, never SPARK; arrows are drawn SVG, never a mono "→".
 *
 *   TotpHook     — B02: phone in airplane mode, code ticks every 30 s; the link to the server is cut. How?
 *   TotpSetup    — B03: the QR carries the secret once; phone and server each keep a copy
 *   TotpClock    — B04: 09:00:12 UTC → Unix seconds → ⌊ / 30⌋ = window 58,908,600
 *   TotpHmac     — B05: HMAC(secret, window) → 20 bytes; same inputs → same bytes; 1 bit of secret → new bytes
 *   TotpTruncate — B06: last byte → offset 5 → bytes 5–8 → 2,115,927,341 → last six digits 927341
 *   TotpMatch    — B07: phone and server both get 927341; neighbouring windows may also be accepted
 *   TotpSafe     — B08: 1 in 1,000,000; unlimited guessing vs a 100-miss lockout; password alone not enough
 *   TotpPhish    — B09: a fake page relays the code in time; a passkey is bound to the real site
 */
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { z } from 'zod';
import { CLAUDE } from './tokens/claude';
import { SERIF, SANS, MONO, ACC_TEXT, ramp, ease, useStage, durMeta, Bug, Title } from './JevExplainer';
import { h, rise, mi, mn, mo, Pill, Arrow, Padlock, Key, Box, EqCard, PyChip } from './Rsa';
import { TP } from './totpData';

const TILE = '#888273';   // drawn shapes: mid neutral, not "text" to GATE T
const WIRE = '#B9B3A3';   // connectors
const PALE = '#C9C4B5';   // light drawn fills
const SIB = '#2F6690';    // a second highlight colour (cool blue), far from INK, MUTE and the accent
const split3 = (c: string) => `${c.slice(0, 3)} ${c.slice(3)}`;

// ===========================================================================
// shared drawn pieces
// ===========================================================================
const Phone: React.FC<{ x: number; y: number; w: number; hgt: number; a?: number; children?: React.ReactNode }> = ({ x, y, w, hgt, a = 1, children }) => (
  <div style={{ position: 'absolute', left: x, top: y, width: w, height: hgt, borderRadius: w * 0.14, background: TILE, boxSizing: 'border-box',
    padding: `${w * 0.1}px ${w * 0.06}px`, ...rise(a, 18) }}>
    <div style={{ width: '100%', height: '100%', borderRadius: w * 0.08, background: CLAUDE.CARD, display: 'flex', flexDirection: 'column',
      alignItems: 'center', justifyContent: 'center', gap: w * 0.06, boxSizing: 'border-box', position: 'relative' }}>{children}</div>
  </div>
);

const ServerIcon: React.FC<{ size: number }> = ({ size }) => (
  <svg viewBox="0 0 44 48" width={size * 0.92} height={size} style={{ flexShrink: 0 }}>
    {[3, 18, 33].map((y) => (
      <g key={y}><rect x={3} y={y} width={38} height={12} rx={3} fill={PALE} stroke={TILE} strokeWidth={3.5} /><circle cx={33} cy={y + 6} r={2.6} fill={TILE} /></g>
    ))}
  </svg>
);

const Plane: React.FC<{ size: number; color?: string }> = ({ size, color = TILE }) => (
  <svg viewBox="0 0 24 24" width={size} height={size} style={{ flexShrink: 0 }}>
    <path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z" fill={color} />
  </svg>
);

// countdown ring: frac = share of the 30-second window still left
const Ring: React.FC<{ size: number; frac: number }> = ({ size, frac }) => {
  const r = 40, c = 2 * Math.PI * r;
  return (
    <svg viewBox="0 0 100 100" width={size} height={size} style={{ flexShrink: 0 }}>
      <circle cx={50} cy={50} r={r} fill="none" stroke={PALE} strokeWidth={12} />
      <circle cx={50} cy={50} r={r} fill="none" stroke={ACC_TEXT} strokeWidth={12} strokeLinecap="round"
        strokeDasharray={`${c * Math.max(0.001, frac)} ${c}`} transform="rotate(-90 50 50)" />
    </svg>
  );
};

// a drawn QR-style icon (an illustration, not a scannable code): 21×21 modules, three finder squares,
// the rest filled from the worked example's HMAC bytes so it is deterministic.
const QR_BITS = (() => {
  const bytes = (TP.hmac as readonly string[]).concat(TP.flipHmac as readonly string[]).map((x) => parseInt(x, 16));
  const out: boolean[] = [];
  for (let i = 0; i < 441; i++) out.push(((bytes[i % bytes.length] >> (i % 8)) & 1) === 1);
  return out;
})();
const QR: React.FC<{ size: number; a?: number }> = ({ size, a = 1 }) => {
  const n = 21, m = size / n, gap = m * 0.14;
  const finder = (r: number, c: number) => {
    const inF = (r0: number, c0: number) => r >= r0 && r < r0 + 7 && c >= c0 && c < c0 + 7;
    const f = inF(0, 0) ? [0, 0] : inF(0, 14) ? [0, 14] : inF(14, 0) ? [14, 0] : null;
    if (!f) return null;
    const rr = r - f[0], cc = c - f[1];
    const ring = rr === 0 || rr === 6 || cc === 0 || cc === 6;
    const core = rr >= 2 && rr <= 4 && cc >= 2 && cc <= 4;
    return ring || core;
  };
  const cells: React.ReactNode[] = [];
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) {
    const f = finder(r, c);
    const sep = (r === 7 && (c < 8 || c > 12)) || (c === 7 && (r < 8 || r > 12)) || (r === 13 && c < 8) || (c === 13 && r < 8);
    const on = f !== null ? f : !sep && QR_BITS[r * n + c];
    if (on) cells.push(<rect key={`${r}-${c}`} x={c * m + gap / 2} y={r * m + gap / 2} width={m - gap} height={m - gap} rx={m * 0.12} fill={TILE} />);
  }
  return (
    <svg width={size} height={size} style={{ flexShrink: 0, opacity: a, background: CLAUDE.CARD, borderRadius: 12 }}>{cells}</svg>
  );
};

// one hex byte in a filled chip
const Byte: React.FC<{ v: string; s: number; fill?: string; a?: number; lift?: number }> = ({ v, s, fill, a = 1, lift = 0 }) => (
  <div style={{ width: s, height: s * 0.92, borderRadius: s * 0.16, background: fill ?? CLAUDE.INK, display: 'flex', alignItems: 'center',
    justifyContent: 'center', fontFamily: MONO, fontSize: s * 0.46, color: CLAUDE.CARD, opacity: a, transform: `translateY(${-lift}px)`, flexShrink: 0 }}>{v}</div>
);

// a browser window with a URL chip and a body
const Browser: React.FC<{ x: number; y: number; w: number; hgt: number; url: string; fake?: boolean; a?: number; fs: number; children?: React.ReactNode }> =
  ({ x, y, w, hgt, url, fake, a = 1, fs, children }) => (
  <Box dark={false} style={{ left: x, top: y, width: w, height: hgt, padding: 0, overflow: 'hidden', ...rise(a, 16) }}>
    <div style={{ height: fs * 2.1, background: PALE, display: 'flex', alignItems: 'center', gap: fs * 0.4, padding: `0 ${fs * 0.5}px` }}>
      <Pill text={url} size={fs} fill={fake ? ACC_TEXT : CLAUDE.INK} />
    </div>
    <div style={{ padding: fs * 0.6, display: 'flex', flexDirection: 'column', gap: fs * 0.4, alignItems: 'flex-start' }}>{children}</div>
  </Box>
);

// ===========================================================================
// TotpHook — B02
// ===========================================================================
export const totpHookSchema = z.object({
  title: z.string().default('A new code every 30 seconds'),
  title916: z.string().default('Every 30 seconds'),
  airplane: z.string().default('airplane mode'),
  server: z.string().default('server'),
  noMsg: z.string().default('no messages'),
  question: z.string().default('How does it know?'),
  durationSeconds: z.number().optional(),
});
export const totpHookMeta = durMeta(5.7);
export const TotpHook: React.FC<z.infer<typeof totpHookSchema>> = ({ title, title916, airplane, server, noMsg, question }) => {
  const st = useStage(); const { t, P, S } = st;
  const flip = 0.4;
  // the phone shows the last 9 s of window 600, then window 601 starts (illustrative timing)
  const frac = t < flip ? 0.3 * (1 - t / flip) : 1 - ((t - flip) / (1 - flip)) * 0.18;
  const code = t < flip ? TP.seq[0] : TP.seq[1];
  const pA = ease(ramp(t, 0.0, 0.1));
  const sA = ease(ramp(t, 0.44, 0.52));
  const xA = ease(ramp(t, 0.52, 0.6));
  const qA = ease(ramp(t, 0.72, 0.8));
  const pop = t >= flip ? 1 + 0.08 * (1 - ease(ramp(t, flip, flip + 0.06))) : 1;
  const ph = P ? { x: S.x + 20, y: 300, w: 400, hgt: 720 } : { x: S.x + 70, y: 190, w: 430, hgt: 800 };
  const sv = P ? { x: 690, y: 430, s: 250 } : { x: 1450, y: 330, s: 330 };
  const link = P ? { x1: ph.x + ph.w + 20, x2: sv.x - 20, y: 560 } : { x1: ph.x + ph.w + 40, x2: sv.x - 40, y: 500 };
  const mid = (link.x1 + link.x2) / 2;
  const W = P ? 1080 : 1920, H = P ? 1920 : 1080;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={P ? title916 : title} />
      <Phone x={ph.x} y={ph.y} w={ph.w} hgt={ph.hgt} a={pA}>
        <div style={{ position: 'absolute', top: P ? 34 : 40, display: 'flex', alignItems: 'center' }}>
          <Pill text={airplane} size={P ? 34 : 36} fill={CLAUDE.INK_SOFT}><Plane size={P ? 40 : 42} color={CLAUDE.CARD} /></Pill>
        </div>
        <div style={{ fontFamily: SERIF, fontSize: P ? 92 : 100, color: CLAUDE.INK, lineHeight: 1, whiteSpace: 'pre', transform: `scale(${pop})`, marginTop: 40 }}>{split3(code)}</div>
        <Ring size={P ? 150 : 170} frac={frac} />
      </Phone>
      <svg width={W} height={H} style={{ position: 'absolute', left: 0, top: 0 }}>
        <line x1={link.x1} y1={link.y} x2={link.x2} y2={link.y} stroke={WIRE} strokeWidth={9} strokeDasharray="26 22" strokeLinecap="round" opacity={sA} />
        <g opacity={xA} transform={`translate(${mid} ${link.y})`}>
          <path d="M-46 -46L46 46M46 -46L-46 46" stroke={ACC_TEXT} strokeWidth={18} strokeLinecap="round" />
        </g>
      </svg>
      <div style={{ position: 'absolute', left: sv.x, top: sv.y, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 24, ...rise(sA) }}>
        <ServerIcon size={sv.s} />
        <Pill text={server} size={P ? 38 : 44} />
      </div>
      <div style={{ position: 'absolute', left: P ? 520 : mid - 130, top: P ? 820 : link.y + 90, ...rise(xA) }}><Pill text={noMsg} size={P ? 36 : 44} accent /></div>
      <div style={{ position: 'absolute', left: P ? S.x : link.x1 + 10, top: P ? 1120 : 760, fontFamily: SERIF, fontSize: P ? 110 : 120, lineHeight: 1.05,
        color: CLAUDE.INK, ...rise(qA, 22) }}>{question}</div>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// TotpSetup — B03
// ===========================================================================
export const totpSetupSchema = z.object({
  title: z.string().default('Set up once: one shared secret'),
  title916: z.string().default('Set up once'),
  qr: z.string().default('QR code'),
  carries: z.string().default('the QR code carries the secret'),
  fake: z.string().default('fake demo secret'),
  phone: z.string().default('phone'),
  server: z.string().default('server'),
  copy: z.string().default('same secret'),
  once: z.string().default('it travels once, at setup'),
  keep: z.string().default('keep it secret'),
  backup: z.string().default('save your backup codes'),
  durationSeconds: z.number().optional(),
});
export const totpSetupMeta = durMeta(5.4);
export const TotpSetup: React.FC<z.infer<typeof totpSetupSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const qA = ease(ramp(t, 0.02, 0.12));
  const uA = ease(ramp(t, 0.1, 0.2));
  const aL = ease(ramp(t, 0.24, 0.32));
  const aR = ease(ramp(t, 0.3, 0.38));
  const oA = ease(ramp(t, 0.55, 0.63));
  const kA = ease(ramp(t, 0.72, 0.8));
  const bA = ease(ramp(t, 0.8, 0.88));
  const b32 = TP.b32;
  const uriLines = P
    ? ['otpauth://totp/Demo', `?secret=${b32.slice(0, 16)}`, b32.slice(16)]
    : ['otpauth://totp/Demo:demo@example.com', `?secret=${b32}`];
  const SecretChip: React.FC<{ a: number }> = ({ a }) => (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10, ...rise(a) }}>
      <Pill text={P ? p.copy : p.copy} size={P ? 30 : 34} accent><Key size={P ? 26 : 30} color={CLAUDE.CARD} /></Pill>
    </div>
  );
  if (P) {
    const qrS = 330;
    return (
      <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
        <Title st={st} text={p.title916} />
        <div style={{ position: 'absolute', left: S.x, top: 300, display: 'flex', gap: 30, alignItems: 'flex-start' }}>
          <QR size={qrS} a={qA} />
          <div style={{ display: 'flex', flexDirection: 'column', gap: 16, alignItems: 'flex-start', ...rise(qA) }}>
            <Pill text={p.carries} size={34} fill={CLAUDE.INK_SOFT} />
            <div style={{ ...rise(oA) }}><Pill text={p.once} size={38} /></div>
          </div>
        </div>
        <Box style={{ left: S.x, top: 660, width: S.w, padding: '20px 28px', display: 'flex', flexDirection: 'column', gap: 4, ...rise(uA) }}>
          {uriLines.map((l, i) => <span key={i} style={{ fontFamily: MONO, fontSize: 40, color: CLAUDE.CARD, whiteSpace: 'pre', lineHeight: 1.2 }}>{l}</span>)}
          <div style={{ marginTop: 8 }}><Pill text={`${p.fake}: ${TP.secret}`} size={30} fill={CLAUDE.INK_SOFT} /></div>
        </Box>
        <div style={{ position: 'absolute', left: S.x + 90, top: 920, opacity: aL }}><Arrow size={70} dir="d" /></div>
        <div style={{ position: 'absolute', left: S.x + 650, top: 920, opacity: aR }}><Arrow size={70} dir="d" /></div>
        <Phone x={S.x + 20} y={990} w={210} hgt={330} a={aL}><Pill text={p.phone} size={30} /></Phone>
        <div style={{ position: 'absolute', left: S.x + 250, top: 1110 }}><SecretChip a={aL} /></div>
        <div style={{ position: 'absolute', left: S.x + 600, top: 990, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14, ...rise(aR) }}>
          <ServerIcon size={210} />
          <Pill text={p.server} size={30} />
        </div>
        <div style={{ position: 'absolute', left: S.x + 575, top: 1290 }}><SecretChip a={aR} /></div>
        <div style={{ position: 'absolute', left: S.x, top: 1370, display: 'flex', gap: 16 }}>
          <div style={{ ...rise(kA) }}><Pill text={p.keep} size={36} /></div>
          <div style={{ ...rise(bA) }}><Pill text={p.backup} size={36} /></div>
        </div>
        <Bug st={st} />
      </AbsoluteFill>
    );
  }
  const qrS = 360, qx = 780, qy = 200;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      <div style={{ position: 'absolute', left: qx, top: qy }}><QR size={qrS} a={qA} /></div>
      <Box style={{ left: 450, top: 600, width: 1020, padding: '22px 30px', display: 'flex', flexDirection: 'column', gap: 6, ...rise(uA) }}>
        <Pill text={p.carries} size={36} fill={CLAUDE.INK_SOFT} style={{ alignSelf: 'flex-start' }} />
        {uriLines.map((l, i) => <span key={i} style={{ fontFamily: MONO, fontSize: 38, color: CLAUDE.CARD, whiteSpace: 'pre', lineHeight: 1.25 }}>{l}</span>)}
        <Pill text={`${p.fake}: ${TP.secret}`} size={34} fill={CLAUDE.INK_SOFT} style={{ alignSelf: 'flex-start' }} />
      </Box>
      <div style={{ position: 'absolute', left: 540, top: 320, opacity: aL }}><Arrow size={150} dir="l" /></div>
      <Phone x={S.x + 30} y={210} w={290} hgt={480} a={aL}><Pill text={p.phone} size={38} /></Phone>
      <div style={{ position: 'absolute', left: S.x + 30, width: 290, top: 715, display: 'flex', justifyContent: 'center' }}><SecretChip a={aL} /></div>
      <div style={{ position: 'absolute', left: 1230, top: 320, opacity: aR }}><Arrow size={150} /></div>
      <div style={{ position: 'absolute', left: 1510, width: 300, top: 230, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 22, ...rise(aR) }}>
        <ServerIcon size={370} />
        <Pill text={p.server} size={38} />
      </div>
      <div style={{ position: 'absolute', left: 1510, width: 300, top: 715, display: 'flex', justifyContent: 'center' }}><SecretChip a={aR} /></div>
      <div style={{ position: 'absolute', left: S.x + 30, top: 905, display: 'flex', gap: 28 }}>
        <div style={{ ...rise(oA) }}><Pill text={p.once} size={46} /></div>
        <div style={{ ...rise(kA) }}><Pill text={p.keep} size={46} /></div>
        <div style={{ ...rise(bA) }}><Pill text={p.backup} size={46} /></div>
      </div>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// TotpClock — B04
// ===========================================================================
export const totpClockSchema = z.object({
  title: z.string().default('Counting 30-second windows'),
  title916: z.string().default('30-second windows'),
  since: z.string().default('seconds since 1 Jan 1970 (UTC)'),
  since916: z.string().default('seconds since 1 Jan 1970'),
  phone: z.string().default('phone'),
  server: z.string().default('server'),
  durationSeconds: z.number().optional(),
});
export const totpClockMeta = durMeta(3.7);
export const TotpClock: React.FC<z.infer<typeof totpClockSchema>> = ({ title, title916, since, since916, phone, server }) => {
  const st = useStage(); const { t, P, S } = st;
  const cA = ease(ramp(t, 0.02, 0.1));
  const uA = ease(ramp(t, 0.12, 0.2));
  const eA = ease(ramp(t, 0.26, 0.34));
  const wA = ease(ramp(t, 0.42, 0.5));
  const nP = ramp(t, 0.46, 0.7);
  const bA = ease(ramp(t, 0.68, 0.76));
  const eq = (sz: number, twoLine: boolean) => {
    const frac = h('mfrac', null, mn(TP.unix), mn(30));
    const lhs = [mi('T'), mo('='), mo('⌊'), frac, mo('⌋')];
    return twoLine
      ? (<div style={{ display: 'flex', flexDirection: 'column', gap: 14, alignItems: 'flex-start', ...rise(eA) }}>
          <EqCard a={1} size={sz}>{lhs}</EqCard>
          <EqCard a={1} size={sz} accent>{[mo('='), mn(TP.T)]}</EqCard>
        </div>)
      : <EqCard a={eA} size={sz}>{[...lhs, mo('='), mn(TP.T)]}</EqCard>;
  };
  const cells = [TP.Tm1, TP.T, TP.Tp1];
  const times = ['08:59:30', '09:00:00', '09:00:30'];
  const strip = (x: number, y: number, cw: number, ch: number, fs: number) => (
    <div style={{ position: 'absolute', left: x, top: y, display: 'flex', gap: 12, ...rise(wA) }}>
      {cells.map((c, i) => (
        <div key={i} style={{ display: 'flex', flexDirection: 'column', gap: 10, alignItems: 'flex-start' }}>
          <div style={{ width: cw, height: ch, borderRadius: 14, background: i === 1 ? ACC_TEXT : TILE, position: 'relative', display: 'flex',
            alignItems: 'center', justifyContent: 'center', fontFamily: MONO, fontSize: fs, color: CLAUDE.CARD }}>
            {c}
            {i === 1 && <div style={{ position: 'absolute', left: cw * (TP.into / 30) * nP - 26, top: -58 }}><Arrow size={52} dir="d" /></div>}
          </div>
          <Pill text={times[i]} size={fs * 0.78} fill={CLAUDE.INK_SOFT} />
        </div>
      ))}
    </div>
  );
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={P ? title916 : title} />
      {P ? (
        <>
          <Box style={{ left: S.x, top: 300, padding: '20px 30px', ...rise(cA) }}>
            <span style={{ fontFamily: SERIF, fontSize: 62, color: CLAUDE.CARD }}>{TP.time}</span>
          </Box>
          <div style={{ position: 'absolute', left: S.x, top: 430, display: 'flex', flexDirection: 'column', gap: 12, alignItems: 'flex-start', ...rise(uA) }}>
            <Pill text={TP.unix} size={60} mono />
            <Pill text={since916} size={36} fill={CLAUDE.INK_SOFT} />
          </div>
          <div style={{ position: 'absolute', left: S.x, top: 640 }}>{eq(60, true)}</div>
          {strip(S.x, 960, 316, 110, 44)}
          <div style={{ position: 'absolute', left: S.x, top: 1180, display: 'flex', flexDirection: 'column', gap: 16, alignItems: 'flex-start', ...rise(bA) }}>
            <Pill text={`${phone}: window ${TP.T}`} size={40} />
            <Pill text={`${server}: window ${TP.T}`} size={40} />
          </div>
        </>
      ) : (
        <>
          <div style={{ position: 'absolute', left: S.x, top: 210, display: 'flex', alignItems: 'center', gap: 28 }}>
            <Box style={{ position: 'relative', padding: '20px 32px', ...rise(cA) }}>
              <span style={{ fontFamily: SERIF, fontSize: 64, color: CLAUDE.CARD }}>{TP.time}</span>
            </Box>
            <div style={{ opacity: uA }}><Arrow size={80} /></div>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 10, alignItems: 'flex-start', ...rise(uA) }}>
              <Pill text={TP.unix} size={60} mono />
              <Pill text={since} size={36} fill={CLAUDE.INK_SOFT} />
            </div>
          </div>
          <div style={{ position: 'absolute', left: S.x, top: 420 }}>{eq(76, false)}</div>
          {strip(S.x, 640, 560, 130, 58)}
          <div style={{ position: 'absolute', left: S.x, top: 905, display: 'flex', gap: 28, ...rise(bA) }}>
            <Pill text={`${phone}: window ${TP.T}`} size={46} />
            <Pill text={`${server}: window ${TP.T}`} size={46} />
          </div>
        </>
      )}
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// TotpHmac — B05
// ===========================================================================
export const totpHmacSchema = z.object({
  title: z.string().default('The mix: HMAC, a keyed hash'),
  title916: z.string().default('HMAC: a keyed hash'),
  secret: z.string().default('secret'),
  window: z.string().default('window'),
  fn: z.string().default('HMAC-SHA1'),
  same: z.string().default('same inputs, 1,000 runs: 1 result'),
  oneBit: z.string().default('secret with 1 bit changed'),
  differ: z.string().default('of 160 bits differ'),
  durationSeconds: z.number().optional(),
});
export const totpHmacMeta = durMeta(6.3);
export const TotpHmac: React.FC<z.infer<typeof totpHmacSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const iA = ease(ramp(t, 0.02, 0.1));
  const fA = ease(ramp(t, 0.12, 0.2));
  const oP = ramp(t, 0.2, 0.36);
  const sA = ease(ramp(t, 0.42, 0.5));
  const xA = ease(ramp(t, 0.56, 0.64));
  const xP = ramp(t, 0.64, 0.76);
  const dA = ease(ramp(t, 0.78, 0.86));
  const per = 10;
  const grid = (bytes: readonly string[], prog: number, s: number, fill: string, x: number, y: number) => (
    <div style={{ position: 'absolute', left: x, top: y, display: 'grid', gridTemplateColumns: `repeat(${per}, ${s}px)`, gap: s * 0.12 }}>
      {bytes.map((b, i) => <Byte key={i} v={b} s={s} fill={fill} a={prog <= 0 ? 0 : ease(ramp(prog, i / 20 * 0.94, i / 20 * 0.94 + 0.06))} />)}
    </div>
  );
  const flipped = TP.flipSecret;
  const inputs = (fs: number, a: number) => (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 14, alignItems: 'flex-start', ...rise(a) }}>
      <Pill text={`${p.secret}: ${TP.secret}`} size={fs} mono><Key size={fs * 0.8} color={CLAUDE.CARD} /></Pill>
      <Pill text={`${p.window}: ${TP.T}`} size={fs} mono />
    </div>
  );
  const fnBox = (fs: number) => (
    <div style={{ borderRadius: 18, background: CLAUDE.INK_SOFT, padding: `${fs * 0.5}px ${fs * 0.7}px`, fontFamily: SERIF, fontSize: fs, color: CLAUDE.CARD, ...rise(fA) }}>{p.fn}</div>
  );
  const flipIn = (fs: number) => (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 12, alignItems: 'flex-start', ...rise(xA) }}>
      <Pill text={p.oneBit} size={fs * 0.85} fill={CLAUDE.INK_SOFT} />
      <Pill text="" size={fs} mono><Key size={fs * 0.8} color={CLAUDE.CARD} /><span>{flipped.slice(0, -1)}<span style={{ background: ACC_TEXT, borderRadius: 8, padding: '0 6px' }}>{flipped.slice(-1)}</span></span></Pill>
    </div>
  );
  if (P) {
    const s = 86;
    return (
      <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
        <Title st={st} text={p.title916} />
        <div style={{ position: 'absolute', left: S.x, top: 290 }}>{inputs(36, iA)}</div>
        <div style={{ position: 'absolute', left: S.x, top: 440, display: 'flex', alignItems: 'center', gap: 20 }}>
          <div style={{ opacity: fA }}><Arrow size={60} dir="d" /></div>
          {fnBox(48)}
          <div style={{ opacity: oP > 0 ? 1 : 0 }}><Arrow size={60} dir="d" /></div>
        </div>
        {grid(TP.hmac, oP, s, CLAUDE.INK, S.x, 580)}
        <div style={{ position: 'absolute', left: S.x, top: 790, ...rise(sA) }}><PyChip size={34} text={p.same} /></div>
        <div style={{ position: 'absolute', left: S.x, top: 880 }}>{flipIn(38)}</div>
        {grid(TP.flipHmac, xP, s, ACC_TEXT, S.x, 1030)}
        <div style={{ position: 'absolute', left: S.x, top: 1240, display: 'flex', alignItems: 'center', gap: 18, ...rise(dA) }}>
          <span style={{ fontFamily: SERIF, fontSize: 110, color: ACC_TEXT, lineHeight: 1 }}>{TP.flipBits}</span>
          <Pill text={p.differ} size={38} />
        </div>
        <Bug st={st} />
      </AbsoluteFill>
    );
  }
  const s = 74, X2 = 1000;
  const col = (x: number, a: number, f: number, o: number, sec: React.ReactNode) => (
    <div style={{ position: 'absolute', left: x, top: 220, display: 'flex', flexDirection: 'column', gap: 16, alignItems: 'flex-start' }}>
      <div style={{ ...rise(a) }}>{sec}</div>
      <div style={{ ...rise(a) }}><Pill text={`${p.window}: ${TP.T}`} size={38} mono /></div>
      <div style={{ display: 'flex', alignItems: 'center', gap: 22, marginTop: 8, opacity: f }}>
        <Arrow size={64} dir="d" />
        <div style={{ borderRadius: 18, background: CLAUDE.INK_SOFT, padding: '18px 34px', fontFamily: SERIF, fontSize: 58, lineHeight: 1.1, color: CLAUDE.CARD }}>{p.fn}</div>
        <div style={{ opacity: o > 0 ? 1 : 0 }}><Arrow size={64} dir="d" /></div>
      </div>
    </div>
  );
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      {col(S.x, iA, fA, oP, <Pill text={`${p.secret}: ${TP.secret}`} size={38} mono />)}
      {grid(TP.hmac, oP, s, CLAUDE.INK, S.x, 560)}
      <div style={{ position: 'absolute', left: S.x, top: 780, ...rise(sA) }}><PyChip size={42} text={p.same} /></div>
      {col(X2, xA, xA, xP, (
        <Pill text="" size={38} mono>{`${p.secret}: ${flipped.slice(0, -1)}`}<span style={{ background: ACC_TEXT, borderRadius: 8, padding: '0 6px', marginLeft: -12 }}>{flipped.slice(-1)}</span></Pill>
      ))}
      {grid(TP.flipHmac, xP, s, ACC_TEXT, X2, 560)}
      <div style={{ position: 'absolute', left: X2, top: 760, display: 'flex', alignItems: 'center', gap: 22, ...rise(dA) }}>
        <span style={{ fontFamily: SERIF, fontSize: 130, color: ACC_TEXT, lineHeight: 1 }}>{TP.flipBits}</span>
        <Pill text={p.differ} size={44} />
      </div>
      <div style={{ position: 'absolute', left: X2, top: 910, ...rise(xA) }}><Pill text={p.oneBit} size={42} fill={CLAUDE.INK_SOFT} /></div>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// TotpTruncate — B06 (the worked example)
// ===========================================================================
export const totpTruncateSchema = z.object({
  title: z.string().default('Four bytes become six digits'),
  title916: z.string().default('Four bytes, six digits'),
  lastByte: z.string().default('last byte'),
  startAt: z.string().default('its last digit, 5: start at byte 5'),
  startAt916: z.string().default('last digit 5: start at byte 5'),
  asNumber: z.string().default('as a number'),
  keep: z.string().default('keep the last six digits'),
  rfc: z.string().default('RFC 4226 · dynamic truncation'),
  durationSeconds: z.number().optional(),
});
export const totpTruncateMeta = durMeta(4.5);
export const TotpTruncate: React.FC<z.infer<typeof totpTruncateSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const bA = ease(ramp(t, 0.02, 0.08));
  const lA = ease(ramp(t, 0.1, 0.17));
  const oA = ease(ramp(t, 0.2, 0.27));
  const fA = ease(ramp(t, 0.3, 0.37));
  const nA = ease(ramp(t, 0.44, 0.51));
  const kA = ease(ramp(t, 0.6, 0.67));
  const cA = ease(ramp(t, 0.7, 0.78));
  const rA = ease(ramp(t, 0.82, 0.88));
  const off = TP.offset;
  const fill = (i: number) => (i === 19 && lA > 0.5 ? SIB : i >= off && i < off + 4 && fA > 0.5 ? ACC_TEXT : CLAUDE.INK);
  const lift = (i: number) => (i >= off && i < off + 4 ? fA * 14 : 0);
  const head = TP.num.slice(0, TP.num.length - 7);           // "2,115,"
  const tail = TP.num.slice(TP.num.length - 7);              // "927,341"
  const row = (s: number, per: number, x: number, y: number) => (
    <div style={{ position: 'absolute', left: x, top: y, display: 'grid', gridTemplateColumns: `repeat(${per}, ${s}px)`, gap: s * 0.12, rowGap: s * 0.3, ...rise(bA) }}>
      {TP.hmac.map((b, i) => (
        <div key={i} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 16 }}>
          <span style={{ fontFamily: SANS, fontSize: 30, lineHeight: 1, color: TILE }}>{i}</span>
          <Byte v={b} s={s} fill={fill(i)} lift={lift(i) * 0.5} />
        </div>
      ))}
    </div>
  );
  const fourCard = (fs: number) => (
    <Box style={{ position: 'relative', padding: `${fs * 0.3}px ${fs * 0.5}px`, background: ACC_TEXT, display: 'flex', gap: fs * 0.4, ...rise(fA) }}>
      {TP.four.map((b, i) => <span key={i} style={{ fontFamily: MONO, fontSize: fs, color: CLAUDE.CARD }}>{b}</span>)}
    </Box>
  );
  const number = (fs: number) => (
    <div style={{ fontFamily: SERIF, fontSize: fs, lineHeight: 1, color: CLAUDE.INK, whiteSpace: 'pre', ...rise(nA) }}>
      <span>{head}</span>
      <span style={{ background: kA > 0.5 ? ACC_TEXT : 'transparent', color: kA > 0.5 ? CLAUDE.CARD : CLAUDE.INK, borderRadius: 14, padding: '0 10px' }}>{tail}</span>
    </div>
  );
  const final = (fs: number) => (
    <Box style={{ position: 'relative', padding: `${fs * 0.16}px ${fs * 0.32}px`, ...rise(cA, 20) }}>
      <span style={{ fontFamily: SERIF, fontSize: fs, color: CLAUDE.CARD, lineHeight: 1, whiteSpace: 'pre' }}>{split3(TP.code)}</span>
    </Box>
  );
  if (P) {
    const s = 86;
    return (
      <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
        <Title st={st} text={p.title916} />
        {row(s, 10, S.x, 290)}
        <div style={{ position: 'absolute', right: 1080 - S.x - 953, top: 585, display: 'flex', flexDirection: 'column', gap: 14, alignItems: 'flex-end' }}>
          <div style={{ ...rise(lA) }}><Pill text={`${p.lastByte}: ${TP.last}`} size={38} fill={SIB} /></div>
          <div style={{ ...rise(oA) }}><Pill text={p.startAt916} size={38} fill={SIB} /></div>
        </div>
        <div style={{ position: 'absolute', left: S.x, top: 740, display: 'flex', alignItems: 'center', gap: 20 }}>
          {fourCard(70)}
        </div>
        <div style={{ position: 'absolute', left: S.x, top: 880, display: 'flex', alignItems: 'center', gap: 16, ...rise(nA) }}>
          <Arrow size={56} dir="d" /><Pill text={p.asNumber} size={34} fill={CLAUDE.INK_SOFT} />
        </div>
        <div style={{ position: 'absolute', left: S.x, top: 960 }}>{number(108)}</div>
        <div style={{ position: 'absolute', left: S.x, top: 1110, display: 'flex', alignItems: 'center', gap: 16, ...rise(kA) }}>
          <Arrow size={56} dir="d" /><Pill text={p.keep} size={34} fill={CLAUDE.INK_SOFT} />
        </div>
        <div style={{ position: 'absolute', left: S.x, top: 1190 }}>{final(150)}</div>
        <div style={{ position: 'absolute', left: S.x, top: 1425, ...rise(rA) }}><Pill text={p.rfc} size={36} fill={CLAUDE.INK_SOFT} /></div>
        <Bug st={st} />
      </AbsoluteFill>
    );
  }
  const s = 76;
  const pitch = s * 1.12;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      {row(s, 20, S.x + 2, 220)}
      <div style={{ position: 'absolute', left: S.x + 2 + 19 * pitch + s - 330, top: 366 }}>
        <div style={{ ...rise(lA) }}><Pill text={`${p.lastByte}: ${TP.last}`} size={38} fill={SIB} /></div>
      </div>
      <div style={{ position: 'absolute', left: S.x + 2 + 19 * pitch + s - 600, top: 446, ...rise(oA) }}><Pill text={p.startAt} size={38} fill={SIB} /></div>
      <div style={{ position: 'absolute', left: S.x + 2 + off * pitch - 6, top: 380 }}>
        <div style={{ opacity: fA, marginLeft: 120 }}><Arrow size={60} dir="d" /></div>
      </div>
      <div style={{ position: 'absolute', left: S.x, top: 560, display: 'flex', alignItems: 'center', gap: 30 }}>
        {fourCard(76)}
        <div style={{ opacity: nA, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 6 }}>
          <Arrow size={80} />
        </div>
        {number(110)}
      </div>
      <div style={{ position: 'absolute', left: S.x + 510, top: 715, ...rise(nA) }}><Pill text={p.asNumber} size={34} fill={CLAUDE.INK_SOFT} /></div>
      <div style={{ position: 'absolute', left: S.x + 1000, top: 722, display: 'flex', alignItems: 'center', gap: 18, ...rise(kA) }}>
        <Arrow size={56} dir="d" /><Pill text={p.keep} size={38} fill={CLAUDE.INK_SOFT} />
      </div>
      <div style={{ position: 'absolute', left: S.x + 1000, top: 812 }}>{final(140)}</div>
      <div style={{ position: 'absolute', left: S.x, top: 900, ...rise(rA) }}><Pill text={p.rfc} size={34} fill={CLAUDE.INK_SOFT} /></div>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// TotpMatch — B07
// ===========================================================================
export const totpMatchSchema = z.object({
  title: z.string().default('Same inputs, same code'),
  phone: z.string().default('phone'),
  server: z.string().default('server'),
  inputs: z.string().default('secret + window'),
  match: z.string().default('match'),
  may: z.string().default('may also accept'),
  rfc: z.string().default('RFC 6238 · clock drift'),
  durationSeconds: z.number().optional(),
});
export const totpMatchMeta = durMeta(5.9);
export const TotpMatch: React.FC<z.infer<typeof totpMatchSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const lA = ease(ramp(t, 0.02, 0.1));
  const rA = ease(ramp(t, 0.1, 0.18));
  const mA = ease(ramp(t, 0.24, 0.32));
  const wA = ease(ramp(t, 0.46, 0.54));
  const nA = ease(ramp(t, 0.6, 0.68));
  const cA = ease(ramp(t, 0.76, 0.84));
  const side = (who: string, icon: React.ReactNode, a: number, fs: number, codeFs: number) => (
    <div style={{ display: 'flex', alignItems: 'center', gap: fs * 0.7, ...rise(a) }}>
      {icon}
      <div style={{ display: 'flex', flexDirection: 'column', gap: fs * 0.35, alignItems: 'flex-start' }}>
        <Pill text={who} size={fs} />
        <Pill text={`${p.inputs}: ${TP.T}`} size={fs * 0.82} fill={CLAUDE.INK_SOFT} />
        <span style={{ fontFamily: SERIF, fontSize: codeFs, color: CLAUDE.INK, lineHeight: 1, whiteSpace: 'pre' }}>{split3(TP.code)}</span>
      </div>
    </div>
  );
  const keys = ['-1', '0', '1'] as const;
  const times = ['08:59:30', '09:00:00', '09:00:30'];
  const cells = (cw: number, ch: number, fs: number) => (
    <div style={{ display: 'flex', gap: 16, ...rise(wA) }}>
      {keys.map((k, i) => (
        <div key={k} style={{ display: 'flex', flexDirection: 'column', gap: 12, alignItems: 'flex-start' }}>
          <Pill text={times[i]} size={fs * 0.6} fill={CLAUDE.INK_SOFT} />
          <div style={{ width: cw, height: ch, borderRadius: 16, background: i === 1 ? CLAUDE.INK : TILE, display: 'flex', alignItems: 'center',
            justifyContent: 'center', fontFamily: SERIF, fontSize: fs, color: CLAUDE.CARD, whiteSpace: 'pre' }}>{split3(TP.neigh[k])}</div>
          {i !== 1 && <div style={{ ...rise(nA) }}><Pill text={p.may} size={fs * 0.5} accent /></div>}
        </div>
      ))}
    </div>
  );
  if (P) {
    return (
      <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
        <Title st={st} text={p.title} />
        <div style={{ position: 'absolute', left: S.x, top: 300 }}>{side(p.phone, <div style={{ width: 170, height: 250 }} />, lA, 40, 104)}</div>
        <div style={{ position: 'absolute', left: S.x + 20, top: 300, width: 150, height: 250 }}><Phone x={0} y={0} w={150} hgt={250} a={lA} /></div>
        <div style={{ position: 'absolute', left: S.x, top: 600 }}>{side(p.server, <ServerIcon size={185} />, rA, 40, 104)}</div>
        <div style={{ position: 'absolute', left: S.x + 700, top: 520, ...rise(mA) }}><Pill text={p.match} size={48} accent /></div>
        <div style={{ position: 'absolute', left: S.x, top: 900 }}>{cells(305, 140, 70)}</div>
        <div style={{ position: 'absolute', left: S.x, top: 1280, ...rise(cA) }}><Pill text={p.rfc} size={34} fill={CLAUDE.INK_SOFT} /></div>
        <Bug st={st} />
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      <div style={{ position: 'absolute', left: S.x, top: 210 }}>{side(p.phone, <div style={{ width: 170, height: 280 }} />, lA, 40, 110)}</div>
      <Phone x={S.x} y={210} w={170} hgt={280} a={lA} />
      <div style={{ position: 'absolute', left: 1000, top: 210 }}>{side(p.server, <ServerIcon size={250} />, rA, 40, 110)}</div>
      <div style={{ position: 'absolute', left: 790, top: 330, ...rise(mA) }}><Pill text={p.match} size={50} accent /></div>
      <div style={{ position: 'absolute', left: S.x, top: 580 }}>{cells(560, 170, 104)}</div>
      <div style={{ position: 'absolute', left: S.x + 576, top: 900, ...rise(cA) }}><Pill text={p.rfc} size={34} fill={CLAUDE.INK_SOFT} /></div>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// TotpSafe — B08
// ===========================================================================
export const totpSafeSchema = z.object({
  title: z.string().default('Why it is safe'),
  oneGuess: z.string().default('one guess'),
  newEvery: z.string().default('a new code every 30 s'),
  chance: z.string().default('Chance of guessing a code'),
  chance916: z.string().default('Chance of guessing it'),
  noLimit: z.string().default('no limit: 100 guesses a second, for a day'),
  noLimit916: z.string().default('no limit: 100 guesses/s, one day'),
  lockout: z.string().default('locked after 100 wrong tries in a row (NIST limit)'),
  lockout916: z.string().default('locked after 100 wrong tries (NIST)'),
  password: z.string().default('stolen password'),
  needCode: z.string().default('still needs the code'),
  ourRun: z.string().default('our run'),
  durationSeconds: z.number().optional(),
});
export const totpSafeMeta = durMeta(5.4);
export const TotpSafe: React.FC<z.infer<typeof totpSafeSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const gA = ease(ramp(t, 0.02, 0.1));
  const eA = ease(ramp(t, 0.12, 0.2));
  const b1A = ease(ramp(t, 0.26, 0.32));
  const b1P = ease(ramp(t, 0.3, 0.44));
  const b2A = ease(ramp(t, 0.44, 0.5));
  const b2P = ease(ramp(t, 0.48, 0.56));
  const pA = ease(ramp(t, 0.66, 0.74));
  const cA = ease(ramp(t, 0.76, 0.84));
  const bar = (label: string, val: string, x01: number, prog: number, a: number, w: number, fs: number, accent: boolean) => (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 12, alignItems: 'flex-start', ...rise(a) }}>
      <Pill text={label} size={fs} fill={CLAUDE.INK_SOFT} />
      <div style={{ display: 'flex', alignItems: 'center', gap: 24 }}>
        <div style={{ width: w, height: fs * 1.5, borderRadius: 12, background: WIRE, position: 'relative', overflow: 'hidden' }}>
          <div style={{ position: 'absolute', left: 0, top: 0, height: '100%', width: Math.max(10, w * x01 * prog), borderRadius: 12, background: accent ? ACC_TEXT : CLAUDE.INK }} />
        </div>
        <span style={{ fontFamily: SERIF, fontSize: fs * 1.7, color: accent ? ACC_TEXT : CLAUDE.INK, lineHeight: 1, opacity: prog > 0.05 ? 1 : 0 }}>{val}</span>
      </div>
    </div>
  );
  const pw = (fs: number) => (
    <div style={{ display: 'flex', alignItems: 'center', gap: fs * 0.6, ...rise(pA) }}>
      <Padlock size={fs * 2} color={TILE} />
      <Pill text={p.password} size={fs} />
      <Arrow size={fs * 1.4} />
      <div style={{ ...rise(cA) }}><Pill text={p.needCode} size={fs} accent /></div>
    </div>
  );
  if (P) {
    return (
      <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
        <Title st={st} text={p.title} />
        <div style={{ position: 'absolute', left: S.x, top: 290, display: 'flex', flexDirection: 'column', gap: 12, alignItems: 'flex-start', ...rise(gA) }}>
          <Pill text={p.oneGuess} size={40} />
          <span style={{ fontFamily: SERIF, fontSize: 120, color: CLAUDE.INK, lineHeight: 1.05 }}>{TP.odds.one}</span>
          <div style={{ ...rise(eA) }}><Pill text={p.newEvery} size={36} fill={CLAUDE.INK_SOFT} /></div>
        </div>
        <div style={{ position: 'absolute', left: S.x, top: 600, display: 'flex', alignItems: 'center', gap: 22, ...rise(b1A) }}>
          <span style={{ fontFamily: SERIF, fontSize: 76, color: CLAUDE.INK, lineHeight: 1 }}>{p.chance916}</span>
        </div>
        <div style={{ position: 'absolute', left: S.x, top: 710 }}>{bar(p.noLimit916, TP.odds.unlimitedDay, TP.odds.unlimitedDayX, b1P, b1A, 640, 40, false)}</div>
        <div style={{ position: 'absolute', left: S.x, top: 880 }}>{bar(p.lockout916, TP.odds.lockout, TP.odds.lockoutX, b2P, b2A, 640, 40, true)}</div>
        <div style={{ position: 'absolute', left: S.x, top: 1040, ...rise(b2A) }}><PyChip size={36} text={p.ourRun} /></div>
        <div style={{ position: 'absolute', left: S.x, top: 1160, display: 'flex', flexDirection: 'column', gap: 18, alignItems: 'flex-start', ...rise(pA) }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 20 }}><Padlock size={70} color={TILE} /><Pill text={p.password} size={40} /></div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 16, paddingLeft: 20, ...rise(cA) }}><Arrow size={56} /><Pill text={p.needCode} size={40} accent /></div>
        </div>
        <Bug st={st} />
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      <div style={{ position: 'absolute', left: S.x, top: 220, display: 'flex', alignItems: 'center', gap: 30, ...rise(gA) }}>
        <Pill text={p.oneGuess} size={44} />
        <span style={{ fontFamily: SERIF, fontSize: 120, color: CLAUDE.INK, lineHeight: 1 }}>{TP.odds.one}</span>
        <div style={{ ...rise(eA) }}><Pill text={p.newEvery} size={40} fill={CLAUDE.INK_SOFT} /></div>
      </div>
      <div style={{ position: 'absolute', left: S.x, top: 385, display: 'flex', alignItems: 'center', gap: 28, ...rise(b1A) }}>
        <span style={{ fontFamily: SERIF, fontSize: 68, color: CLAUDE.INK, lineHeight: 1 }}>{p.chance}</span>
        <PyChip size={36} text={p.ourRun} />
      </div>
      <div style={{ position: 'absolute', left: S.x, top: 485 }}>{bar(p.noLimit, TP.odds.unlimitedDay, TP.odds.unlimitedDayX, b1P, b1A, 1380, 42, false)}</div>
      <div style={{ position: 'absolute', left: S.x, top: 660 }}>{bar(p.lockout, TP.odds.lockout, TP.odds.lockoutX, b2P, b2A, 1380, 42, true)}</div>
      <div style={{ position: 'absolute', left: S.x, top: 870 }}>{pw(54)}</div>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

// ===========================================================================
// TotpPhish — B09
// ===========================================================================
export const totpPhishSchema = z.object({
  title: z.string().default('The catch: fake login pages'),
  title916: z.string().default('The catch'),
  fakeUrl: z.string().default('mybank-login.example'),
  realUrl: z.string().default('mybank.example'),
  typed: z.string().default('you type'),
  relayed: z.string().default('relayed in time'),
  accepted: z.string().default('accepted'),
  passkey: z.string().default('passkey: mybank.example only'),
  nothing: z.string().default('wrong site: nothing sent'),
  nist: z.string().default('NIST SP 800-63B-4: codes are not phishing-resistant'),
  nist916: z.string().default('NIST: codes not phishing-resistant'),
  advice: z.string().default('passkeys where offered · codes elsewhere'),
  durationSeconds: z.number().optional(),
});
export const totpPhishMeta = durMeta(6.5);
export const TotpPhish: React.FC<z.infer<typeof totpPhishSchema>> = (p) => {
  const st = useStage(); const { t, P, S } = st;
  const fA = ease(ramp(t, 0.02, 0.1));
  const tA = ease(ramp(t, 0.1, 0.18));
  const rA = ease(ramp(t, 0.2, 0.28));
  const okA = ease(ramp(t, 0.32, 0.4));
  const kA = ease(ramp(t, 0.52, 0.6));
  const nA = ease(ramp(t, 0.62, 0.7));
  const aA = ease(ramp(t, 0.78, 0.86));
  const codeChip = (fs: number, a: number) => (
    <div style={{ ...rise(a) }}><Pill text={split3(TP.code)} size={fs} serif /></div>
  );
  if (P) {
    const bw = S.w;
    return (
      <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
        <Title st={st} text={p.title916} />
        <Browser x={S.x} y={290} w={bw} hgt={230} url={p.fakeUrl} fake a={fA} fs={34}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
            <div style={{ ...rise(tA) }}><Pill text={p.typed} size={34} fill={CLAUDE.INK_SOFT} /></div>
            {codeChip(52, tA)}
          </div>
        </Browser>
        <div style={{ position: 'absolute', left: S.x + 40, top: 540, display: 'flex', alignItems: 'center', gap: 18, ...rise(rA) }}>
          <Arrow size={64} dir="d" /><Pill text={p.relayed} size={36} accent />
        </div>
        <Browser x={S.x} y={640} w={bw} hgt={230} url={p.realUrl} a={rA} fs={34}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
            {codeChip(52, rA)}
            <div style={{ ...rise(okA) }}><Pill text={p.accepted} size={38} fill={SIB} /></div>
          </div>
        </Browser>
        <div style={{ position: 'absolute', left: S.x, top: 910, ...rise(okA) }}><Pill text={p.nist916} size={36} fill={CLAUDE.INK_SOFT} /></div>
        <div style={{ position: 'absolute', left: S.x, top: 1010, display: 'flex', flexDirection: 'column', gap: 18, alignItems: 'flex-start' }}>
          <div style={{ ...rise(kA) }}><Pill text={p.passkey} size={38}><Key size={34} color={CLAUDE.CARD} /></Pill></div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 16, paddingLeft: 20, ...rise(nA) }}><Arrow size={56} /><Pill text={p.nothing} size={36} accent /></div>
        </div>
        <div style={{ position: 'absolute', left: S.x, top: 1260, ...rise(aA) }}><Pill text={p.advice} size={36} /></div>
        <Bug st={st} />
      </AbsoluteFill>
    );
  }
  const bw = 700, bh = 260;
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={p.title} />
      <Browser x={S.x} y={210} w={bw} hgt={bh} url={p.fakeUrl} fake a={fA} fs={36}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
          <div style={{ ...rise(tA) }}><Pill text={p.typed} size={36} fill={CLAUDE.INK_SOFT} /></div>
          {codeChip(60, tA)}
        </div>
      </Browser>
      <div style={{ position: 'absolute', left: S.x + bw + 30, top: 290, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 12, ...rise(rA) }}>
        <Arrow size={120} />
        <Pill text={p.relayed} size={34} accent />
      </div>
      <Browser x={S.w + S.x - bw} y={210} w={bw} hgt={bh} url={p.realUrl} a={rA} fs={36}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
          {codeChip(60, rA)}
          <div style={{ ...rise(okA) }}><Pill text={p.accepted} size={40} fill={SIB} /></div>
        </div>
      </Browser>
      <div style={{ position: 'absolute', left: S.x, top: 500, ...rise(okA) }}><Pill text={p.nist} size={32} fill={CLAUDE.INK_SOFT} /></div>
      <div style={{ position: 'absolute', left: S.x, top: 640, display: 'flex', alignItems: 'center', gap: 24 }}>
        <div style={{ ...rise(kA) }}><Pill text={p.passkey} size={44}><Key size={40} color={CLAUDE.CARD} /></Pill></div>
        <div style={{ opacity: nA }}><Arrow size={70} /></div>
        <div style={{ ...rise(nA) }}><Pill text={p.nothing} size={44} accent /></div>
      </div>
      <div style={{ position: 'absolute', left: S.x, top: 820, ...rise(aA) }}><Pill text={p.advice} size={48} /></div>
      <Bug st={st} />
    </AbsoluteFill>
  );
};

