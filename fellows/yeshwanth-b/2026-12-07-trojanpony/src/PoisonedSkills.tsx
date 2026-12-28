import React from 'react';
import { AbsoluteFill, Img, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';
import { z } from 'zod';
import { CLAUDE, CLAUDE_FONT } from '../tokens/claude';
import { CC_FONT } from '../tokens/claudecode';

/**
 * PoisonedSkills — concept beats for "Poisoned AI Skills: The TrojanPony Attack on Claude Code" (ai-explainer,
 * claude-hai). Every component lays itself out for 16:9 (1920x1080) or 9:16 (1080x1920) from useVideoConfig, so
 * one component backs the landscape id and its *916 id.
 *
 *   PoisonHook       a friendly skill box; the lid lifts and a hand pulls out a key; "works" / "steals" / a count
 *   PoisonApps       the agent as a phone; skill tiles snap in; "apps for your AI"; the skill folders
 *   PoisonTwins      an original skill beside its near-identical "improved" twin; the hidden payload row appears
 *   PoisonProof      a star counter ticking up (trending), then a directory listing whose three PASS badges crack
 *   PoisonChain      three steps (signed updater → side-loaded DLL → stealer) and what the stealer then does
 *   PoisonBars       one total and four bars (a single series: one hue, value labels, no legend)
 *   PoisonSandbox    the sandbox covers the agent's tool calls; a skill or plugin runs outside it, with your power
 *   PoisonChecklist  checked rows, warning rows and an optional recorded-terminal row
 *
 * Reveals are driven by `cues` (seconds from the beat start), placed on the spoken phrases by make_sheet.py.
 * Palette: the Claude fidelity palette; terracotta is the one accent, WARN for the harm, a muted green only for the
 * PASS badges (status colour, always with an icon and a label). Brand: the channel handle as ink serif TEXT (the
 * same byline as the writer and the recap), never a logo image. Icons come from icons/svg (inner markup in `icons`),
 * company marks from icons/logos (data URIs in `logos`).
 *
 * Type floor (GATE T, 1.9% of frame height): landscape sans >= 40, serif >= 50, caps labels >= 30, mono >= 38;
 * portrait sans 72, serif 92, caps labels 52, mono 68. Portrait content stays inside y 440-1640.
 */

const SERIF = CLAUDE_FONT.serif;
const SANS = CLAUDE_FONT.ui;
const MONO = CC_FONT.mono;
const WARN = '#A44A32';
const WARN_BG = '#F6E4DD';
const OK = '#3F7D4E';
const OK_BG = '#E4EFE3';

const base = {
  handle: z.string().default('@HumanitariansAI'),
  icons: z.record(z.string(), z.string()).default({}),
  logos: z.record(z.string(), z.string()).default({}),
  title: z.string().default(''),
  titleP: z.string().default(''),
  cues: z.array(z.number()).default([]),
  durationSeconds: z.number().optional(),
};
type Base = { handle: string; icons: Record<string, string>; logos: Record<string, string>; title: string; titleP: string; cues: number[] };

const Ctx = React.createContext<{ handle: string; icons: Record<string, string>; logos: Record<string, string> }>({ handle: '@HumanitariansAI', icons: {}, logos: {} });

function useClock() {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const portrait = height > width;
  const t = frame / fps;
  const reveal = (at: number | undefined, soft = false) =>
    at === undefined ? 1 : Math.min(1, spring({ frame: frame - Math.round(at * fps), fps,
      config: soft ? { damping: 30, stiffness: 80, mass: 1 } : { damping: 22, stiffness: 140, mass: 0.7 } }));
  const ramp = (a: number, b: number) => interpolate(t, [a, b], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return { frame, fps, width, height, portrait, t, reveal, ramp };
}

const Ico: React.FC<{ n: string; size: number; color?: string; sw?: number; style?: React.CSSProperties }> = ({ n, size, color = CLAUDE.INK, sw = 2, style }) => {
  const { icons } = React.useContext(Ctx);
  return <svg viewBox="0 0 24 24" width={size} height={size} fill="none" stroke={color} strokeWidth={sw} strokeLinecap="round"
    strokeLinejoin="round" style={{ flexShrink: 0, ...style }} dangerouslySetInnerHTML={{ __html: icons[n] ?? '' }} />;
};

const Logo: React.FC<{ n: string; size: number; style?: React.CSSProperties }> = ({ n, size, style }) => {
  const { logos } = React.useContext(Ctx);
  return logos[n] ? <Img src={logos[n]} style={{ width: size, height: size, objectFit: 'contain', flexShrink: 0, ...style }} /> : null;
};

const Card: React.FC<{ style?: React.CSSProperties; children?: React.ReactNode }> = ({ style, children }) => (
  <div style={{ position: 'absolute', background: CLAUDE.CARD, border: `2px solid ${CLAUDE.BORDER}`, borderRadius: 22,
    boxShadow: '0 8px 24px rgba(61,57,41,0.08)', boxSizing: 'border-box', ...style }}>{children}</div>
);

// The channel handle in the Claude serif, ink: lower right on 16:9, the top row on 9:16 (as on WalkerBoard).
const Handle: React.FC = () => {
  const { handle } = React.useContext(Ctx);
  const { portrait } = useClock();
  return <div style={{ position: 'absolute', fontFamily: SERIF, color: CLAUDE.INK, lineHeight: 1, whiteSpace: 'nowrap',
    ...(portrait ? { left: 54, top: 100, fontSize: 86 } : { right: 96, bottom: 62, fontSize: 36 }) }}>{handle}</div>;
};

const Stage: React.FC<{ title: string; titleP?: string; children?: React.ReactNode }> = ({ title, titleP, children }) => {
  const { portrait, reveal } = useClock();
  const o = reveal(0);
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      {portrait
        ? <div style={{ position: 'absolute', left: 54, right: 54, top: 236, opacity: o, fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK,
            lineHeight: 1.04, textAlign: 'center' }}>{titleP || title}</div>
        : <div style={{ position: 'absolute', left: 96, right: 96, top: 66, opacity: o, fontFamily: SERIF, fontSize: 64, color: CLAUDE.INK,
            lineHeight: 1.1 }}>{title}</div>}
      {children}
      <Handle />
    </AbsoluteFill>
  );
};

const withCtx = <T extends Base>(Inner: React.FC<T>): React.FC<T> => (props) => (
  <Ctx.Provider value={{ handle: props.handle ?? '@HumanitariansAI', icons: props.icons ?? {}, logos: props.logos ?? {} }}>
    <Inner {...props} />
  </Ctx.Provider>
);

const rise = (o: number, dy = 24): React.CSSProperties => ({ opacity: o, transform: `translateY(${(1 - o) * dy}px)` });
const fmt = (n: number) => Math.round(n).toLocaleString('en-US');

// ─────────────────────────────────────────────────────────────────────────────
// 1. PoisonHook — cues: [box, works, hand, steals, count]

export const poisonHookSchema = z.object({
  ...base,
  skill: z.string().default('a popular skill, “improved”'),
  works: z.string().default('Works as promised.'),
  steals: z.string().default('It also steals your secrets.'),
  count: z.number().default(487),
  countLabel: z.string().default('public GitHub repos carry the kit'),
  countLabelP: z.string().default('public GitHub repos'),
});

const HookInner: React.FC<z.infer<typeof poisonHookSchema>> = ({ title, titleP, skill, works, steals, count, countLabel, countLabelP, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const boxIn = reveal(cues[0]), worksIn = reveal(cues[1]), open = reveal(cues[2], true), stealsIn = reveal(cues[3]), countIn = reveal(cues[4]);
  const n = count * ramp(cues[4] ?? 0, (cues[4] ?? 0) + 1.4);
  const countPhase = pv ? countIn : 0;           // portrait: the count replaces the box
  const B = pv ? { x: 240, w: 600, lid: 830, top: 900, h: 380, handTo: 500, handFrom: 920, hand: 240, key: 130 }
               : { x: 150, w: 620, lid: 500, top: 570, h: 390, handTo: 250, handFrom: 600, hand: 230, key: 130 };
  const handY = B.handFrom + (B.handTo - B.handFrom) * open;
  return (
    <Stage title={title} titleP={titleP}>
      <div style={{ position: 'absolute', inset: 0, opacity: Math.max(0, 1 - 2 * countPhase) * boxIn }}>
        <div style={{ position: 'absolute', left: B.x - 10, top: B.lid, width: B.w + 20, height: 70, background: CLAUDE.SPARK, borderRadius: 18,
          opacity: 1 - open, transform: `translate(${-90 * open}px, ${-160 * open}px) rotate(${-10 * open}deg)` }} />
        {/* the hand and the key it holds: after the lid, before the box front, so the front hides them until the lid opens */}
        <div style={{ position: 'absolute', left: B.x + B.w / 2 - B.hand / 2, top: handY, width: B.hand, opacity: open,
          display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
          <Ico n="hand-grab" size={B.hand} color={WARN} sw={1.6} />
          <Ico n="key" size={B.key} color={CLAUDE.SPARK} sw={2.2} style={{ marginTop: -40, transform: 'rotate(-30deg)' }} />
        </div>
        <div style={{ position: 'absolute', left: B.x, top: B.top, width: B.w, height: B.h, background: CLAUDE.CARD, border: `4px solid ${CLAUDE.INK}`,
          borderRadius: 24, boxSizing: 'border-box', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 18 }}>
          <Logo n="claude" size={pv ? 140 : 110} />
          <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: pv ? 56 : 34, letterSpacing: 4, color: CLAUDE.INK, textAlign: 'center', lineHeight: 1.15 }}>{pv ? <>CLAUDE CODE<br />SKILL</> : 'CLAUDE CODE SKILL'}</div>
          {!pv && <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT }}>{skill}</div>}
        </div>
      </div>
      {pv ? (
        <>
          <div style={{ position: 'absolute', left: 54, right: 54, top: 1330, opacity: Math.max(0, 1 - 2 * countPhase) }}>
            <div style={{ ...rise(worksIn), display: 'flex', alignItems: 'center', gap: 22, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK }}>
              <Ico n="circle-check" size={84} color={OK} />{works}</div>
            <div style={{ ...rise(stealsIn), display: 'flex', alignItems: 'flex-start', gap: 22, marginTop: 28, fontFamily: SANS, fontSize: 72,
              color: WARN, lineHeight: 1.1 }}><Ico n="alert-triangle" size={84} color={WARN} />{steals}</div>
          </div>
          <div style={{ position: 'absolute', left: 54, right: 54, top: 720, ...rise(countIn), textAlign: 'center' }}>
            <div style={{ fontFamily: SERIF, fontSize: 340, color: CLAUDE.INK, lineHeight: 1 }}>{fmt(n)}</div>
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 24, marginTop: 30 }}>
              <Logo n="github" size={110} />
              <span style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK }}>{countLabelP}</span></div>
          </div>
        </>
      ) : (
        <div style={{ position: 'absolute', left: 900, right: 96, top: 250 }}>
          <div style={{ ...rise(worksIn), display: 'flex', alignItems: 'center', gap: 22, fontFamily: SANS, fontSize: 50, color: CLAUDE.INK }}>
            <Ico n="circle-check" size={64} color={OK} />{works}</div>
          <div style={{ ...rise(stealsIn), display: 'flex', alignItems: 'center', gap: 22, marginTop: 34, fontFamily: SANS, fontSize: 50, color: WARN }}>
            <Ico n="alert-triangle" size={64} color={WARN} />{steals}</div>
          <div style={{ ...rise(countIn), marginTop: 60 }}>
            <div style={{ fontFamily: SERIF, fontSize: 230, color: CLAUDE.INK, lineHeight: 1 }}>{fmt(n)}</div>
            <div style={{ display: 'flex', alignItems: 'center', gap: 18, marginTop: 14 }}>
              <Logo n="github" size={70} />
              <span style={{ fontFamily: SANS, fontSize: 42, color: CLAUDE.INK }}>{countLabel}</span></div>
          </div>
        </div>
      )}
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 2. PoisonApps — cues: [phone, app 0..n-1, analogy, paths]

export const poisonAppsSchema = z.object({
  ...base,
  agent: z.string().default('Claude Code'),
  apps: z.array(z.object({ icon: z.string(), label: z.string() })).default([]),
  analogy: z.string().default('Apps for your AI.'),
  detail: z.string().default('Third-party skills and plugins add abilities to coding agents.'),
  paths: z.array(z.string()).default(['~/.claude/skills/', '~/.claude/plugins/']),
});

const AppsInner: React.FC<z.infer<typeof poisonAppsSchema>> = ({ title, titleP, agent, apps, analogy, detail, paths, cues }) => {
  const { portrait: pv, reveal } = useClock();
  const n = apps.length;
  const phoneIn = reveal(cues[0]), anIn = reveal(cues[n + 1]), pathIn = reveal(cues[n + 2]);
  const F = pv ? { x: 240, y: 440, w: 600, h: 880, tile: 220, gap: 34, gx: 63, gy: 128, icon: 110, lab: 52, logo: 70, agentFs: 52 }
               : { x: 250, y: 180, w: 520, h: 790, tile: 180, gap: 40, gx: 60, gy: 140, icon: 84, lab: 32, logo: 64, agentFs: 40 };
  return (
    <Stage title={title} titleP={titleP}>
      <div style={{ position: 'absolute', left: F.x, top: F.y, width: F.w, height: F.h, borderRadius: 64, border: `6px solid ${CLAUDE.INK}`,
        background: CLAUDE.CARD, boxSizing: 'border-box', ...rise(phoneIn, 40) }}>
        <div style={{ position: 'absolute', left: 0, right: 0, top: 40, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 16 }}>
          <Logo n="claude" size={F.logo} />
          <span style={{ fontFamily: SANS, fontWeight: 600, fontSize: F.agentFs, color: CLAUDE.INK }}>{agent}</span>
        </div>
        {apps.map((a, i) => {
          const o = reveal(cues[1 + i]);
          const col = i % 2, row = Math.floor(i / 2);
          return (
            <div key={i} style={{ position: 'absolute', left: F.gx + col * (F.tile + F.gap), top: F.gy + row * (F.tile + F.gap),
              width: F.tile, height: F.tile, borderRadius: 36, background: i === 0 ? '#FBEDE6' : CLAUDE.PILL,
              border: `3px solid ${i === 0 ? CLAUDE.SPARK : CLAUDE.BORDER}`, boxSizing: 'border-box', opacity: o,
              transform: `translateY(${(1 - o) * -60}px) scale(${1.35 - 0.35 * o})`, display: 'flex', flexDirection: 'column',
              alignItems: 'center', justifyContent: 'center', gap: 10 }}>
              <Ico n={a.icon} size={F.icon} color={CLAUDE.INK} />
              <span style={{ fontFamily: SANS, fontWeight: 700, fontSize: F.lab, letterSpacing: 2, color: CLAUDE.INK }}>{a.label}</span>
            </div>
          );
        })}
      </div>
      {pv ? (
        <div style={{ position: 'absolute', left: 54, right: 54, top: 1370, ...rise(pathIn) }}>
          {paths.map((p) => (
            <div key={p} style={{ display: 'flex', alignItems: 'center', gap: 20, marginBottom: 18 }}>
              <Ico n="folder" size={76} color={CLAUDE.SPARK} />
              <span style={{ fontFamily: MONO, fontSize: 68, color: CLAUDE.INK }}>{p}</span></div>
          ))}
        </div>
      ) : (
        <div style={{ position: 'absolute', left: 900, right: 96, top: 300 }}>
          <div style={{ ...rise(anIn), fontFamily: SERIF, fontSize: 96, color: CLAUDE.INK, lineHeight: 1.05 }}>
            <span style={{ color: CLAUDE.SPARK }}>✻ </span>{analogy}</div>
          <div style={{ ...rise(anIn), fontFamily: SANS, fontSize: 42, color: CLAUDE.INK_SOFT, lineHeight: 1.25, marginTop: 26 }}>{detail}</div>
          <div style={{ ...rise(pathIn), marginTop: 56 }}>
            {paths.map((p) => (
              <div key={p} style={{ display: 'flex', alignItems: 'center', gap: 18, marginBottom: 20 }}>
                <Ico n="folder" size={56} color={CLAUDE.SPARK} />
                <span style={{ fontFamily: MONO, fontSize: 42, color: CLAUDE.INK }}>{p}</span></div>
            ))}
          </div>
        </div>
      )}
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 3. PoisonTwins — cues: [credit, original, twin, "improved", payload, dates]

const twin = z.object({ heading: z.string(), author: z.string().default(''), files: z.array(z.string()).default([]) });
export const poisonTwinsSchema = z.object({
  ...base,
  credit: z.string().default('TrojanPony · found and named by AIR Research'),
  creditP: z.string().default('found by AIR'),
  original: twin.default({ heading: 'Original', author: 'by the original author', files: ['SKILL.md', 'scripts/', 'README.md'] }),
  copy: twin.default({ heading: '“Improved” copy', author: 'by a look-alike account', files: ['SKILL.md', 'scripts/', 'README.md'] }),
  copyP: z.string().default('“Improved”'),
  payload: z.string().default('+ a bundled .exe'),
  dates: z.string().default('Look-alikes published 26 July – 1 August 2026'),
  datesP: z.string().default('Since July 2026'),
  tag: z.string().default('ILLUSTRATION · NOT REAL REPOS'),
  tagP: z.string().default('ILLUSTRATION'),
});

const TwinsInner: React.FC<z.infer<typeof poisonTwinsSchema>> = (p) => {
  const { title, titleP, credit, creditP, original, copy, copyP, payload, dates, datesP, tag, tagP, cues } = p;
  const { portrait: pv, reveal } = useClock();
  const crIn = reveal(cues[0]), oIn = reveal(cues[1]), cIn = reveal(cues[2]), impIn = reveal(cues[3]), payIn = reveal(cues[4]), dIn = reveal(cues[5]);
  const fileFs = pv ? 68 : 40, headFs = pv ? 92 : 58;
  const files = (list: string[], nP: number) => (pv ? list.slice(0, nP) : list).map((f) => (
    <div key={f} style={{ display: 'flex', alignItems: 'center', gap: 16, marginTop: pv ? 14 : 12 }}>
      <Ico n={f.endsWith('/') ? 'folder' : 'file-text'} size={pv ? 64 : 44} color={CLAUDE.INK_SOFT} />
      <span style={{ fontFamily: MONO, fontSize: fileFs, color: CLAUDE.INK }}>{f}</span></div>
  ));
  const pay = (
    <div style={{ display: 'flex', alignItems: 'center', gap: 16, marginTop: pv ? 18 : 16, opacity: payIn, background: WARN_BG,
      border: `3px solid ${WARN}`, borderRadius: 14, padding: pv ? '8px 18px' : '6px 16px', transform: `scale(${1.15 - 0.15 * payIn})`,
      transformOrigin: '0% 50%' }}>
      <Ico n="bug" size={pv ? 68 : 46} color={WARN} />
      <span style={{ fontFamily: MONO, fontSize: fileFs, color: WARN, fontWeight: 700 }}>{payload}</span></div>
  );
  const heading = (txt: string, hot: boolean) => (
    <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
      <Ico n="package" size={pv ? 84 : 60} color={hot ? CLAUDE.SPARK : CLAUDE.INK} />
      <span style={{ fontFamily: SERIF, fontSize: headFs, color: hot ? CLAUDE.SPARK : CLAUDE.INK, lineHeight: 1 }}>{txt}</span></div>
  );
  if (pv) {
    return (
      <Stage title={title} titleP={titleP}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 356, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 20, opacity: crIn }}>
          <Logo n="air-security" size={190} style={{ margin: '-60px -20px' }} />
          <span style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK }}>{creditP}</span></div>
        <Card style={{ left: 54, width: 972, top: 490, height: 400, padding: '34px 40px', ...rise(oIn) }}>
          {heading(original.heading, false)}{files(original.files, 2)}</Card>
        <Card style={{ left: 54, width: 972, top: 930, height: 540, padding: '34px 40px', border: `3px solid ${impIn > 0.5 ? CLAUDE.SPARK : CLAUDE.BORDER}`, ...rise(cIn) }}>
          {heading(copyP, impIn > 0.5)}{files(copy.files, 2)}{pay}</Card>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 1500, display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', opacity: dIn }}>
          <span style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK }}>{datesP}</span>
          <span style={{ fontFamily: SANS, fontWeight: 700, fontSize: 52, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>{tagP}</span></div>
      </Stage>
    );
  }
  return (
    <Stage title={title} titleP={titleP}>
      <div style={{ position: 'absolute', left: 96, top: 160, display: 'flex', alignItems: 'center', gap: 10, opacity: crIn }}>
        <Logo n="air-security" size={150} style={{ margin: '-50px -14px' }} />
        <span style={{ fontFamily: SANS, fontSize: 42, color: CLAUDE.INK }}>{credit}</span></div>
      <Card style={{ left: 96, width: 790, top: 280, height: 560, padding: '36px 40px', ...rise(oIn) }}>
        {heading(original.heading, false)}
        <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, marginTop: 14 }}>{original.author}</div>
        {files(original.files, 3)}</Card>
      <div style={{ position: 'absolute', left: 886, width: 148, top: 500, textAlign: 'center', fontFamily: SERIF, fontSize: 110, color: CLAUDE.INK_SOFT, opacity: cIn }}>≈</div>
      <Card style={{ left: 1034, width: 790, top: 280, height: 560, padding: '36px 40px', border: `3px solid ${impIn > 0.5 ? CLAUDE.SPARK : CLAUDE.BORDER}`, ...rise(cIn) }}>
        {heading(copy.heading, impIn > 0.5)}
        <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, marginTop: 14 }}>{copy.author}</div>
        {files(copy.files, 3)}{pay}</Card>
      <div style={{ position: 'absolute', left: 96, top: 884, opacity: dIn, fontFamily: SANS, fontSize: 42, color: CLAUDE.INK }}>{dates}</div>
      <div style={{ position: 'absolute', left: 96, top: 950, opacity: dIn, fontFamily: SANS, fontWeight: 700, fontSize: 32, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>{tag}</div>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 4. PoisonProof — cues: [stars, trending, bought, listing, badges, crack]

export const poisonProofSchema = z.object({
  ...base,
  stars: z.number().default(2482),
  starsLabel: z.string().default('stars across 5 repos in GitHub trending digests'),
  starsLabelP: z.string().default('stars · 5 trending repos'),
  bought: z.string().default('“most likely bought” — AIR'),
  site: z.string().default('skills.sh'),
  listing: z.string().default('one fake, still listed on 26 November 2026'),
  listingP: z.string().default('still listed · 26 Nov'),
  badges: z.array(z.string()).default(['AUDIT 1', 'AUDIT 2', 'AUDIT 3']),
  verdict: z.string().default('PASS is not proof.'),
});

const Badge: React.FC<{ label: string; o: number; crack: number; pv: boolean }> = ({ label, o, crack, pv }) => {
  const w = pv ? 860 : 700, h = pv ? 130 : 92;
  const col = crack > 0.5 ? CLAUDE.INK_SOFT : OK;
  return (
    <div style={{ position: 'relative', width: w, height: h, marginTop: pv ? 30 : 22, opacity: o * (1 - 0.35 * crack), transform: `scale(${1.2 - 0.2 * o})`,
      transformOrigin: '0% 50%', borderRadius: h / 2, background: crack > 0.5 ? CLAUDE.PILL : OK_BG, border: `3px solid ${col}`, boxSizing: 'border-box',
      display: 'flex', alignItems: 'center', gap: 18, padding: '0 34px' }}>
      <Ico n={crack > 0.5 ? 'shield-off' : 'shield-check'} size={pv ? 80 : 58} color={col} />
      <span style={{ fontFamily: SANS, fontWeight: 700, fontSize: pv ? 56 : 36, letterSpacing: 2, color: col }}>{label} · PASS</span>
      <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }}>
        <polyline points={`${w * 0.8},-6 ${w * 0.84},${h * 0.3} ${w * 0.78},${h * 0.5} ${w * 0.86},${h * 0.72} ${w * 0.82},${h + 6}`}
          fill="none" stroke={WARN} strokeWidth={pv ? 7 : 5} strokeLinejoin="round" strokeDasharray={h * 2} strokeDashoffset={h * 2 * (1 - crack)} />
      </svg>
    </div>
  );
};

const ProofInner: React.FC<z.infer<typeof poisonProofSchema>> = (p) => {
  const { title, titleP, stars, starsLabel, starsLabelP, bought, site, listing, listingP, badges, verdict, cues } = p;
  const { portrait: pv, reveal, ramp, t } = useClock();
  const sIn = reveal(cues[0]), trIn = reveal(cues[1]), bIn = reveal(cues[2]), lIn = reveal(cues[3]);
  const n = stars * ramp(cues[0] ?? 0, (cues[0] ?? 0) + 2.4);
  const crack = ramp(cues[5] ?? 1e9, (cues[5] ?? 1e9) + 0.6);
  const vIn = reveal(cues[5] === undefined ? undefined : cues[5] + 0.7);
  const badgeAt = (i: number) => reveal((cues[4] ?? 0) + i * 0.35);
  if (pv) {
    const phaseB = lIn;
    return (
      <Stage title={title} titleP={titleP}>
        <Card style={{ left: 54, width: 972, top: 470, height: 860, padding: '50px 40px', opacity: sIn * (1 - phaseB), textAlign: 'center' }}>
          <Logo n="github" size={150} style={{ margin: '0 auto', display: 'block' }} />
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 20, marginTop: 40 }}>
            <Ico n="star" size={150} color={CLAUDE.SPARK} sw={2.2} />
            <span style={{ fontFamily: SERIF, fontSize: 240, color: CLAUDE.INK, lineHeight: 1 }}>{fmt(n)}</span></div>
          <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, marginTop: 40, opacity: trIn, lineHeight: 1.1 }}>{starsLabelP}</div>
          <div style={{ fontFamily: SERIF, fontSize: 92, color: WARN, marginTop: 50, opacity: bIn, lineHeight: 1.05 }}>{bought}</div>
        </Card>
        <Card style={{ left: 54, width: 972, top: 470, height: 1000, padding: '46px 56px', opacity: phaseB }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 24 }}>
            <Logo n="vercel" size={100} />
            <span style={{ fontFamily: SANS, fontWeight: 700, fontSize: 92, color: CLAUDE.INK }}>{site}</span></div>
          <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, marginTop: 20 }}>{listingP}</div>
          <div style={{ marginTop: 30 }}>{badges.map((b, i) => <Badge key={b} label={b} o={badgeAt(i)} crack={crack} pv />)}</div>
          <div style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK, marginTop: 50, opacity: vIn }}>{verdict}</div>
        </Card>
      </Stage>
    );
  }
  void t;
  return (
    <Stage title={title} titleP={titleP}>
      <Card style={{ left: 96, width: 820, top: 200, height: 760, padding: '44px 48px', ...rise(sIn) }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 20 }}>
          <Logo n="github" size={84} />
          <span style={{ fontFamily: SANS, fontWeight: 600, fontSize: 46, color: CLAUDE.INK }}>GitHub trending</span></div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 22, marginTop: 50 }}>
          <Ico n="star" size={130} color={CLAUDE.SPARK} sw={2.2} />
          <span style={{ fontFamily: SERIF, fontSize: 190, color: CLAUDE.INK, lineHeight: 1 }}>{fmt(n)}</span></div>
        <div style={{ fontFamily: SANS, fontSize: 42, color: CLAUDE.INK, marginTop: 34, opacity: trIn, lineHeight: 1.2 }}>{starsLabel}</div>
        <div style={{ fontFamily: SERIF, fontSize: 60, color: WARN, marginTop: 40, opacity: bIn }}>{bought}</div>
      </Card>
      <Card style={{ left: 1004, width: 820, top: 200, height: 760, padding: '44px 48px', ...rise(lIn) }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 20 }}>
          <Logo n="vercel" size={70} />
          <span style={{ fontFamily: SANS, fontWeight: 700, fontSize: 52, color: CLAUDE.INK }}>{site}</span></div>
        <div style={{ fontFamily: SANS, fontSize: 42, color: CLAUDE.INK_SOFT, marginTop: 14 }}>{listing}</div>
        <div style={{ marginTop: 20 }}>{badges.map((b, i) => <Badge key={b} label={b} o={badgeAt(i)} crack={crack} pv={false} />)}</div>
        <div style={{ fontFamily: SERIF, fontSize: 64, color: CLAUDE.INK, marginTop: 36, opacity: vIn }}>{verdict}</div>
      </Card>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 5. PoisonChain — cues: [step 0, step 1, step 2, detail 0..k-1]

const step = z.object({ icon: z.string().default(''), logo: z.string().default(''), head: z.string(), sub: z.string(), subP: z.string().default('') });
export const poisonChainSchema = z.object({
  ...base,
  steps: z.array(step).default([]),
  detailsLabel: z.string().default('THEN, ON WINDOWS'),
  details: z.array(z.object({ icon: z.string(), t: z.string(), tP: z.string().default('') })).default([]),
});

const ChainInner: React.FC<z.infer<typeof poisonChainSchema>> = ({ title, titleP, steps, detailsLabel, details, cues }) => {
  const { portrait: pv, reveal } = useClock();
  const ns = steps.length;
  const dAt = (i: number) => cues[ns + i];
  const mark = (s: z.infer<typeof step>, size: number, hot: boolean) => s.logo
    ? <Logo n={s.logo} size={size} />
    : <Ico n={s.icon} size={size} color={hot ? WARN : CLAUDE.INK} />;
  if (pv) {
    const phaseB = reveal(dAt(0));
    return (
      <Stage title={title} titleP={titleP}>
        <div style={{ position: 'absolute', inset: 0, opacity: 1 - phaseB }}>
          {steps.map((s, i) => {
            const o = reveal(cues[i]);
            const top = 450 + i * 400;
            return (
              <React.Fragment key={i}>
                <Card style={{ left: 54, width: 972, top, height: 320, padding: '0 36px', display: 'flex', alignItems: 'center', gap: 30,
                  border: `3px solid ${i === ns - 1 ? WARN : CLAUDE.BORDER}`, ...rise(o) }}>
                  {mark(s, 160, i === ns - 1)}
                  <div>
                    <div style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK, lineHeight: 1 }}>{s.head}</div>
                    <div style={{ fontFamily: MONO, fontSize: 68, color: CLAUDE.INK_SOFT, marginTop: 14 }}>{s.subP || s.sub}</div>
                  </div>
                </Card>
                {i < ns - 1 && <div style={{ position: 'absolute', left: 0, right: 0, top: top + 322, textAlign: 'center', fontFamily: SANS,
                  fontSize: 72, lineHeight: 1, color: CLAUDE.INK_SOFT, opacity: reveal(cues[i + 1]) }}>↓</div>}
              </React.Fragment>
            );
          })}
        </div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 460, height: 1180, opacity: phaseB, display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 20, marginBottom: 70 }}>
            <Logo n="windows" size={96} />
            <span style={{ fontFamily: SANS, fontWeight: 700, fontSize: 52, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>{detailsLabel}</span></div>
          {details.map((d, i) => (
            <div key={i} style={{ display: 'flex', alignItems: 'flex-start', gap: 30, marginBottom: 80, ...rise(reveal(dAt(i))) }}>
              <Ico n={d.icon} size={110} color={WARN} />
              <span style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.1 }}>{d.tP || d.t}</span></div>
          ))}
        </div>
      </Stage>
    );
  }
  const w = 520, gap = (1728 - ns * w) / Math.max(1, ns - 1);
  return (
    <Stage title={title} titleP={titleP}>
      {steps.map((s, i) => {
        const o = reveal(cues[i]);
        const left = 96 + i * (w + gap);
        return (
          <React.Fragment key={i}>
            <Card style={{ left, width: w, top: 190, height: 400, padding: '34px 34px', border: `3px solid ${i === ns - 1 ? WARN : CLAUDE.BORDER}`, ...rise(o) }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
                <span style={{ fontFamily: SANS, fontWeight: 700, fontSize: 40, color: CLAUDE.INK_SOFT }}>{i + 1}</span>
                {mark(s, 120, i === ns - 1)}</div>
              <div style={{ fontFamily: SERIF, fontSize: 58, color: CLAUDE.INK, lineHeight: 1.05, marginTop: 22 }}>{s.head}</div>
              <div style={{ fontFamily: MONO, fontSize: 38, color: CLAUDE.INK_SOFT, lineHeight: 1.25, marginTop: 14 }}>{s.sub}</div>
            </Card>
            {i < ns - 1 && <div style={{ position: 'absolute', left: left + w, width: gap, top: 340, textAlign: 'center', fontFamily: SANS,
              fontSize: 64, lineHeight: 1, color: CLAUDE.INK_SOFT, opacity: reveal(cues[i + 1]) }}>→</div>}
          </React.Fragment>
        );
      })}
      <Card style={{ left: 96, width: 1728, top: 630, height: 320, padding: '26px 40px', opacity: reveal(dAt(0)) }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
          <Logo n="windows" size={50} />
          <span style={{ fontFamily: SANS, fontWeight: 700, fontSize: 32, letterSpacing: 2, color: CLAUDE.INK_SOFT }}>{detailsLabel}</span></div>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', columnGap: 40, rowGap: 26, marginTop: 24 }}>
          {details.map((d, i) => (
            <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 18, ...rise(reveal(dAt(i))) }}>
              <Ico n={d.icon} size={56} color={WARN} />
              <span style={{ fontFamily: SANS, fontSize: 42, color: CLAUDE.INK, lineHeight: 1.15 }}>{d.t}</span></div>
          ))}
        </div>
      </Card>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 6. PoisonBars — cues: [total, bar 0..n-1]

export const poisonBarsSchema = z.object({
  ...base,
  total: z.number().default(487),
  totalLabel: z.string().default('public repos carry the kit'),
  source: z.string().default('AIR Research · checked 26 November 2026'),
  bars: z.array(z.object({ n: z.number(), label: z.string(), sub: z.string().default(''), labelP: z.string().default('') })).default([]),
});

const BarsInner: React.FC<z.infer<typeof poisonBarsSchema>> = ({ title, titleP, total, totalLabel, source, bars, cues }) => {
  const { portrait: pv, reveal, ramp } = useClock();
  const tIn = reveal(cues[0]);
  const tot = total * ramp(cues[0] ?? 0, (cues[0] ?? 0) + 1.2);
  const max = Math.max(1, ...bars.map((b) => b.n));
  const barW = (b: { n: number }, i: number, full: number) => Math.max(10, full * (b.n / max) * ramp(cues[1 + i] ?? 0, (cues[1 + i] ?? 0) + 0.8));
  const val = (b: { n: number }, i: number) => fmt(b.n * ramp(cues[1 + i] ?? 0, (cues[1 + i] ?? 0) + 0.8));
  if (pv) {
    const full = 700;
    return (
      <Stage title={title} titleP={titleP}>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 420, textAlign: 'center', ...rise(tIn) }}>
          <div style={{ fontFamily: SERIF, fontSize: 250, color: CLAUDE.INK, lineHeight: 1 }}>{fmt(tot)}</div>
          <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, marginTop: 10 }}>{totalLabel}</div></div>
        {bars.map((b, i) => {
          const o = reveal(cues[1 + i]);
          return (
            <div key={i} style={{ position: 'absolute', left: 54, right: 54, top: 830 + i * 200, opacity: o }}>
              <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1 }}>{b.labelP || b.label}</div>
              <div style={{ display: 'flex', alignItems: 'center', gap: 24, marginTop: 18 }}>
                <div style={{ width: barW(b, i, full), height: 42, background: i === 0 ? CLAUDE.SPARK : CLAUDE.INK_SOFT, borderRadius: '0 8px 8px 0' }} />
                <span style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK, lineHeight: 0.8 }}>{val(b, i)}</span></div>
            </div>
          );
        })}
      </Stage>
    );
  }
  const full = 900;
  return (
    <Stage title={title} titleP={titleP}>
      <div style={{ position: 'absolute', left: 96, width: 520, top: 230, ...rise(tIn) }}>
        <div style={{ fontFamily: SERIF, fontSize: 240, color: CLAUDE.INK, lineHeight: 1 }}>{fmt(tot)}</div>
        <div style={{ fontFamily: SANS, fontSize: 44, color: CLAUDE.INK, marginTop: 10, lineHeight: 1.2 }}>{totalLabel}</div>
        <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, marginTop: 30, lineHeight: 1.25 }}>{source}</div></div>
      <div style={{ position: 'absolute', left: 680, top: 200, width: 2, height: 740, background: CLAUDE.BORDER, opacity: tIn }} />
      {bars.map((b, i) => {
        const o = reveal(cues[1 + i]);
        return (
          <div key={i} style={{ position: 'absolute', left: 682, right: 96, top: 205 + i * 185, opacity: o }}>
            <div style={{ display: 'flex', alignItems: 'baseline', gap: 16, paddingLeft: 24 }}>
              <span style={{ fontFamily: SANS, fontWeight: 600, fontSize: 42, color: CLAUDE.INK }}>{b.label}</span>
              {b.sub && <span style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT }}>{b.sub}</span>}</div>
            <div style={{ display: 'flex', alignItems: 'center', gap: 22, marginTop: 14 }}>
              <div style={{ width: barW(b, i, full), height: 50, background: i === 0 ? CLAUDE.SPARK : CLAUDE.INK_SOFT, borderRadius: '0 6px 6px 0' }} />
              <span style={{ fontFamily: SERIF, fontSize: 72, color: CLAUDE.INK, lineHeight: 0.8 }}>{val(b, i)}</span></div>
          </div>
        );
      })}
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 7. PoisonSandbox — cues: [sandbox, outside, power, quote, notProof]

export const poisonSandboxSchema = z.object({
  ...base,
  sandbox: z.string().default('Claude Code sandbox'),
  sandboxSub: z.string().default('covers the tool calls Claude makes'),
  tools: z.array(z.string()).default(['Bash', 'Edit', 'Read']),
  outside: z.string().default('A skill or plugin'),
  outsideP: z.string().default('A plugin'),
  outsideSub: z.string().default('its hooks, MCP servers and processes run outside'),
  outsideSubP: z.string().default('runs outside the box'),
  power: z.string().default('with your user privileges: your files, your shell, your tokens'),
  powerP: z.string().default('with your user privileges'),
  quote: z.string().default('A Claude Code plugin you install can execute arbitrary code on your machine with your user privileges.'),
  quoteSource: z.string().default('Claude Code docs · Plugin security and trust'),
  quoteSourceP: z.string().default('Claude Code docs'),
  notProof: z.string().default('Stars, trending lists and PASS badges are not proof of safety.'),
  notProofP: z.string().default('Stars and badges are not proof.'),
});

const SandboxInner: React.FC<z.infer<typeof poisonSandboxSchema>> = (p) => {
  const { title, titleP, sandbox, sandboxSub, tools, outside, outsideP, outsideSub, outsideSubP, power, powerP, quote, quoteSource, quoteSourceP, notProof, notProofP, cues } = p;
  const { portrait: pv, reveal } = useClock();
  const sbIn = reveal(cues[0]), outIn = reveal(cues[1]), pwIn = reveal(cues[2]), qIn = reveal(cues[3]), npIn = reveal(cues[4]);
  const chips = (fs: number) => tools.map((tl) => (
    <span key={tl} style={{ fontFamily: MONO, fontSize: fs, color: CLAUDE.INK, background: CLAUDE.PILL, borderRadius: 14, padding: '6px 20px' }}>{tl}</span>
  ));
  if (pv) {
    return (
      <Stage title={title} titleP={titleP}>
        <div style={{ position: 'absolute', inset: 0, opacity: 1 - qIn }}>
          <div style={{ position: 'absolute', left: 54, width: 972, top: 450, height: 400, border: `5px dashed ${CLAUDE.INK_SOFT}`, borderRadius: 30,
            boxSizing: 'border-box', padding: '36px 40px', ...rise(sbIn) }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 20 }}>
              <Logo n="claude" size={90} />
              <span style={{ fontFamily: SANS, fontWeight: 600, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.05 }}>{sandbox}</span></div>
            <div style={{ display: 'flex', gap: 22, marginTop: 40, flexWrap: 'wrap' }}>{chips(68)}</div>
          </div>
          <Card style={{ left: 54, width: 972, top: 900, height: 420, padding: '36px 40px', border: `4px solid ${WARN}`, ...rise(outIn) }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 22 }}>
              <Ico n="puzzle" size={110} color={WARN} />
              <span style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK }}>{outsideP}</span></div>
            <div style={{ fontFamily: SANS, fontSize: 72, color: WARN, marginTop: 26, lineHeight: 1.1 }}>{outsideSubP}</div>
          </Card>
          <div style={{ position: 'absolute', left: 54, right: 54, top: 1370, display: 'flex', alignItems: 'center', gap: 24, ...rise(pwIn) }}>
            <Ico n="key" size={96} color={CLAUDE.SPARK} />
            <span style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK, lineHeight: 1.1 }}>{powerP}</span></div>
        </div>
        <Card style={{ left: 54, width: 972, top: 450, height: 870, padding: '40px 44px', borderLeft: `14px solid ${CLAUDE.SPARK}`, opacity: qIn }}>
          <Logo n="anthropic" size={90} />
          <div style={{ fontFamily: SERIF, fontSize: 92, color: CLAUDE.INK, lineHeight: 1.06, marginTop: 20 }}>“{quote}”</div>
        </Card>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 1350, opacity: qIn, fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT }}>{quoteSourceP}</div>
        <div style={{ position: 'absolute', left: 54, right: 54, top: 1460, ...rise(npIn), fontFamily: SERIF, fontSize: 92, color: WARN, lineHeight: 1.04 }}>{notProofP}</div>
      </Stage>
    );
  }
  return (
    <Stage title={title} titleP={titleP}>
      <div style={{ position: 'absolute', left: 96, width: 760, top: 180, height: 400, border: `4px dashed ${CLAUDE.INK_SOFT}`, borderRadius: 26,
        boxSizing: 'border-box', padding: '30px 36px', ...rise(sbIn) }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
          <Logo n="claude" size={70} />
          <span style={{ fontFamily: SANS, fontWeight: 600, fontSize: 46, color: CLAUDE.INK }}>{sandbox}</span></div>
        <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, marginTop: 14 }}>{sandboxSub}</div>
        <div style={{ display: 'flex', gap: 18, marginTop: 40 }}>{chips(40)}</div>
      </div>
      <Card style={{ left: 980, width: 844, top: 180, height: 400, padding: '30px 36px', border: `4px solid ${WARN}`, ...rise(outIn) }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 20 }}>
          <Ico n="puzzle" size={84} color={WARN} />
          <span style={{ fontFamily: SERIF, fontSize: 62, color: CLAUDE.INK }}>{outside}</span></div>
        <div style={{ fontFamily: SANS, fontSize: 42, color: WARN, marginTop: 24, lineHeight: 1.2 }}>{outsideSub}</div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 16, marginTop: 30, opacity: pwIn }}>
          <Ico n="key" size={56} color={CLAUDE.SPARK} />
          <span style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK, lineHeight: 1.2 }}>{power}</span></div>
      </Card>
      <Card style={{ left: 96, width: 1728, top: 620, height: 210, padding: '24px 36px', borderLeft: `12px solid ${CLAUDE.SPARK}`,
        display: 'flex', alignItems: 'center', gap: 30, ...rise(qIn) }}>
        <Logo n="anthropic" size={90} />
        <div>
          <div style={{ fontFamily: SERIF, fontSize: 50, color: CLAUDE.INK, lineHeight: 1.12 }}>“{quote}”</div>
          <div style={{ fontFamily: SANS, fontSize: 40, color: CLAUDE.INK_SOFT, marginTop: 8 }}>{quoteSource}</div></div>
      </Card>
      <div style={{ position: 'absolute', left: 96, right: 560, top: 868, ...rise(npIn), fontFamily: SERIF, fontSize: 56, color: WARN, lineHeight: 1.1 }}>{notProof}</div>
    </Stage>
  );
};

// ─────────────────────────────────────────────────────────────────────────────
// 8. PoisonChecklist — rows land on cues[i]; a row may be a recorded terminal. Portrait shows `pagesP` groups
//    of row indices, each replacing the last when its first row's cue passes.

const row = z.object({
  t: z.string().default(''),
  tP: z.string().default(''),
  sub: z.string().default(''),
  subP: z.string().default(''),   // portrait: plain words in place of the mono sub line
  tone: z.enum(['ok', 'warn', 'num']).default('ok'),
  icon: z.string().default(''),
  term: z.object({ title: z.string(), lines: z.array(z.object({ t: z.string(), kind: z.enum(['cmd', 'out', 'ok', 'note']).default('out') })) }).optional(),
  termP: z.object({ title: z.string(), lines: z.array(z.object({ t: z.string(), kind: z.enum(['cmd', 'out', 'ok', 'note']).default('out') })) }).optional(),
});
export const poisonChecklistSchema = z.object({
  ...base,
  rows: z.array(row).default([]),
  pagesP: z.array(z.array(z.number())).default([]),
  rowGap: z.number().default(34),
});

const Term: React.FC<{ term: { title: string; lines: { t: string; kind: string }[] }; pv: boolean }> = ({ term, pv }) => (
  <div style={{ background: CLAUDE.CARD, border: `2px solid ${CLAUDE.BORDER}`, borderRadius: 18, overflow: 'hidden', width: '100%' }}>
    <div style={{ background: CLAUDE.FOOTER, padding: pv ? '14px 28px' : '10px 24px', fontFamily: SANS, fontWeight: 700, fontSize: pv ? 52 : 32,
      letterSpacing: 1.5, color: CLAUDE.INK_SOFT }}>{term.title}</div>
    <div style={{ padding: pv ? '22px 28px' : '16px 24px' }}>
      {term.lines.map((l, i) => (
        <div key={i} style={{ fontFamily: MONO, fontSize: pv ? 68 : 38, lineHeight: 1.3, whiteSpace: 'pre-wrap', wordBreak: 'break-all',
          color: l.kind === 'ok' ? OK : l.kind === 'note' ? CLAUDE.INK_SOFT : CLAUDE.INK, fontWeight: l.kind === 'ok' ? 700 : 400 }}>{l.t}</div>
      ))}
    </div>
  </div>
);

const ChecklistInner: React.FC<z.infer<typeof poisonChecklistSchema>> = ({ title, titleP, rows, pagesP, rowGap, cues }) => {
  const { portrait: pv, reveal, t } = useClock();
  let shown = rows.map((_, i) => i);
  if (pv && pagesP.length) {
    let pg = 0;
    pagesP.forEach((g, k) => { if (g.length && t >= (cues[g[0]] ?? 0)) pg = k; });
    shown = pagesP[pg];
  }
  const fs = pv ? 72 : 46, ic = pv ? 124 : 78;
  return (
    <Stage title={title} titleP={titleP}>
      <div style={{ position: 'absolute', left: pv ? 54 : 96, right: pv ? 54 : 96, top: pv ? 460 : 190, height: pv ? 1180 : 760, display: 'flex',
        flexDirection: 'column', justifyContent: pv && shown.length > 1 ? 'space-between' : 'center', gap: pv ? 70 : rowGap }}>
        {shown.map((i) => {
          const r = rows[i];
          const o = reveal(cues[i]);
          const term = pv ? (r.termP ?? r.term) : r.term;
          if (term) return <div key={i} style={rise(o)}><Term term={term} pv={pv} /></div>;
          const col = r.tone === 'warn' ? WARN : r.tone === 'num' ? CLAUDE.SPARK : OK;
          const icon = r.icon || (r.tone === 'warn' ? 'alert-triangle' : 'circle-check');
          return (
            <div key={i} style={{ display: 'flex', alignItems: 'flex-start', gap: pv ? 26 : 24, ...rise(o) }}>
              {r.tone === 'num'
                ? <div style={{ width: ic, height: ic, borderRadius: ic / 2, background: CLAUDE.SPARK, color: '#FFFFFF', flexShrink: 0, display: 'flex',
                    alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontWeight: 700, fontSize: pv ? 60 : 40 }}>{r.icon}</div>
                : <Ico n={icon} size={ic} color={col} />}
              <div>
                <div style={{ fontFamily: SANS, fontSize: fs, color: CLAUDE.INK, lineHeight: 1.15 }}>{(pv && r.tP) || r.t}</div>
                {pv && r.subP
                  ? <div style={{ fontFamily: SANS, fontSize: 72, color: CLAUDE.INK_SOFT, marginTop: 8, lineHeight: 1.15 }}>{r.subP}</div>
                  : r.sub && <div style={{ fontFamily: MONO, fontSize: pv ? 68 : 40, color: pv ? CLAUDE.INK : CLAUDE.INK_SOFT, marginTop: 8, lineHeight: 1.25 }}>{r.sub}</div>}
              </div>
            </div>
          );
        })}
      </div>
    </Stage>
  );
};

export const PoisonHook = withCtx(HookInner);
export const PoisonApps = withCtx(AppsInner);
export const PoisonTwins = withCtx(TwinsInner);
export const PoisonProof = withCtx(ProofInner);
export const PoisonChain = withCtx(ChainInner);
export const PoisonBars = withCtx(BarsInner);
export const PoisonSandbox = withCtx(SandboxInner);
export const PoisonChecklist = withCtx(ChecklistInner);
