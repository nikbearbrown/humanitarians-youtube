/**
 * YtPublish.tsx — reel-local, DUAL-ASPECT Remotion components for
 * claude-hai-youtube-publish ("The Fellows YouTube Publishing Script", @HumanitariansAI) —
 * Likhith's project update on Part 2 of the Fellows video pipeline (a Google Apps Script).
 *
 * Same contract as Yolo.tsx (stage helpers from JevExplainer.tsx): each component lays out natively
 * for 16:9 (<Name>) and 9:16 (<Name>916) — never a crop — and every motion is a pure function of
 * progress, conformed via `durationSeconds`.
 *
 * HONESTY: every state, message, size and title string below is copied from a real node run saved in
 * youtube/brutalist/claude-hai-youtube-publish/evidence/ (rules_run.out.txt, title_run.out.txt,
 * sim.out.txt, master_sizes.out.txt) of the script's own sources. Drive, Sheets and YouTube are drawn
 * natively (logos from icons/logos). No Drive / playlist / sheet / video ids (the simulation's mocked
 * id is the placeholder VIDEO_ID), no emails, no real Fellows' names: 'Fellow A' / 'Fellow B'.
 *
 *   YpHook   — B02 Pass/<Fellow> shortcuts from Part 1; manual upload → my script
 *   YpWatch  — B03 every 10 min: Drive changes → consider_ verdicts → Sheet row PENDING
 *   YpSize   — B04 classifySize on 6 / 44.9 / 45 / 60 MB; TooLargeForUpload mirror; my masters 5.3–10.3 MB
 *   YpUpload — B05 the YouTube upload request (private, title, description, Education) → playlist
 *   YpOnce   — B06 playlist fails once: UPLOADED keeps the id; run 2 only re-adds; 1 upload call
 *   YpFail   — B07 GONE, UPLOAD_FAILED, PLAYLIST_FAILED; 4.5 of 6 min; the lock
 *   YpStatus — B08 tested end to end; Script properties → same code; next steps
 *   YpClose  — B09 the Sheet settles; people decide only the flagged rows
 */
import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { z } from 'zod';
import { CLAUDE } from './tokens/claude';
import { SERIF, SANS, MONO, ACC_TEXT, ramp, ease, durMeta, useStage, Bug, Title, Spark } from './JevExplainer';

type St = ReturnType<typeof useStage>;
// drawing colours stay > 48 RGB from INK and MUTE (GATE T reads those bands as text)
const LINE = '#8A4A2E';
const FOLDER = '#B5AE9B';
const LOGO = { drive: 'logos/google-drive/google-drive-01.svg', sheets: 'logos/google-sheets/google-sheets-01.svg', youtube: 'logos/youtube/youtube-01.svg' };

// free-text floors: 16:9 sans ≥ 44, 9:16 sans ≥ 76 (GATE T §8.1 at 4K). Smaller text lives in filled chips.
const fsFree = (P: boolean) => (P ? 76 : 44);
// per-scene zoom: every chip / text / log / icon size is multiplied by it (16:9 and 9:16 set their own)
const Zoom = React.createContext(1);
const useZ = () => React.useContext(Zoom);

const Chip: React.FC<{ text: string; size: number; a?: number; fill?: string; mono?: boolean; wrap?: boolean; style?: React.CSSProperties }> = ({ text, size: size0, a = 1, fill, mono, wrap, style }) => { const size = size0 * useZ(); return (
  <span style={{
    display: 'inline-block', padding: `${size * 0.18}px ${size * 0.45}px`, borderRadius: wrap ? size * 0.4 : size, boxSizing: 'border-box',
    background: fill ?? CLAUDE.INK, fontFamily: mono ? MONO : SANS, fontSize: size, lineHeight: 1.2, color: CLAUDE.CARD,
    opacity: a, whiteSpace: wrap ? 'normal' : 'nowrap', ...style,
  }}>{text}</span>
); };

const stateFill = (s: string) =>
  s === 'PLAYLISTED' || s === 'UPLOADED' || s === 'OK' ? CLAUDE.INK : s === 'PENDING' || s === 'ignored' ? CLAUDE.INK_SOFT : ACC_TEXT;

const Logo: React.FC<{ name: keyof typeof LOGO; size: number; style?: React.CSSProperties }> = ({ name, size, style }) => { const z = useZ(); return (
  <Img src={staticFile(LOGO[name])} style={{ width: size * z, height: size * z, objectFit: 'contain', flex: 'none', ...style }} />
); };

// an app window drawn natively: white card, light border, a light bar with the product logo + a short title
const Win: React.FC<{ P: boolean; x: number; y: number; w: number; h?: number; logo: keyof typeof LOGO; title: string; a?: number; children?: React.ReactNode; accent?: boolean }> = ({ P, x, y, w, h, logo, title, a = 1, children, accent }) => {
  const z = useZ();
  const bar = (P ? 112 : 78) * z;
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, opacity: a, background: CLAUDE.CARD, borderRadius: 20,
      border: `3px solid ${accent ? ACC_TEXT : CLAUDE.BORDER}`, boxSizing: 'border-box', overflow: 'hidden' }}>
      <div style={{ height: bar, background: CLAUDE.FOOTER, display: 'flex', alignItems: 'center', gap: P ? 20 : 16, padding: `0 ${P ? 26 : 24}px`, borderBottom: `3px solid ${CLAUDE.BORDER}` }}>
        <Logo name={logo} size={P ? 76 : 52} />
        <span style={{ fontFamily: SANS, fontSize: fsFree(P) * z, color: CLAUDE.INK, whiteSpace: 'nowrap' }}>{title}</span>
      </div>
      <div style={{ position: 'relative' }}>{children}</div>
    </div>
  );
};

// console output: INK card, white mono lines (each line can fade in on its own)
const LogCard: React.FC<{ x: number; y: number; w: number; size: number; lines: { text: string; a?: number; accent?: boolean }[]; a?: number; gap?: number }> = ({ x, y, w, size: size0, lines, a = 1, gap: gap0 }) => { const z = useZ(); const size = size0 * z; const gap = gap0 === undefined ? undefined : gap0 * z; return (
  <div style={{ position: 'absolute', left: x, top: y, width: w, opacity: a, background: CLAUDE.INK, borderRadius: 18, padding: `${size * 0.8}px ${size * 0.9}px`, boxSizing: 'border-box',
    display: 'flex', flexDirection: 'column', gap: gap ?? size * 0.55 }}>
    {lines.map((l, i) => (
      <div key={i} style={{ fontFamily: MONO, fontSize: size, lineHeight: 1.3, color: l.accent ? '#F0B49C' : CLAUDE.CARD, opacity: l.a ?? 1, whiteSpace: 'pre-wrap', wordBreak: 'break-word' }}>{l.text}</div>
    ))}
  </div>
); };

const FolderIcon: React.FC<{ s: number; shortcut?: boolean; video?: boolean }> = ({ s: s0, shortcut, video }) => { const s = s0 * useZ(); return (
  <svg viewBox="0 0 40 32" width={s} height={s * 0.8} style={{ flex: 'none', overflow: 'visible' }}>
    {video ? (
      <g><rect x={3} y={1} width={30} height={30} rx={4} fill={LINE} /><path d="M14 9L25 16L14 23Z" fill={CLAUDE.CARD} /></g>
    ) : (
      <path d="M2 6Q2 2 6 2H15L19 7H34Q38 7 38 11V27Q38 30 34 30H6Q2 30 2 27Z" fill={FOLDER} />
    )}
    {shortcut && <g><circle cx={33} cy={26} r={8} fill={CLAUDE.CARD} /><path d="M29 29Q29 22 36 22M32 19L36 22L32 25" fill="none" stroke={ACC_TEXT} strokeWidth={2.6} strokeLinecap="round" strokeLinejoin="round" /></g>}
  </svg>
); };

const Arrow: React.FC<{ len: number; vertical?: boolean; color?: string; sw?: number; a?: number; style?: React.CSSProperties }> = ({ len, vertical, color = LINE, sw = 8, a = 1, style }) => {
  const head = Math.max(30, sw * 4.5);
  return (
    <svg width={vertical ? head * 1.4 : len} height={vertical ? len : head * 1.4} style={{ overflow: 'visible', opacity: a, flex: 'none', ...style }}>
      {vertical ? (
        <path d={`M${head * 0.7} 0V${len - 4}M${head * 0.7 - head * 0.6} ${len - head}L${head * 0.7} ${len - 4}L${head * 0.7 + head * 0.6} ${len - head}`} fill="none" stroke={color} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" />
      ) : (
        <path d={`M0 ${head * 0.7}H${len - 4}M${len - head} ${head * 0.7 - head * 0.6}L${len - 4} ${head * 0.7}L${len - head} ${head * 0.7 + head * 0.6}`} fill="none" stroke={color} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" />
      )}
    </svg>
  );
};

const Row: React.FC<{ children?: React.ReactNode; gap?: number; style?: React.CSSProperties; a?: number }> = ({ children, gap = 16, style, a = 1 }) => (
  <div style={{ display: 'flex', alignItems: 'center', gap, opacity: a, ...style }}>{children}</div>
);

const Txt: React.FC<{ P: boolean; text: string; size?: number; color?: string; serif?: boolean; style?: React.CSSProperties }> = ({ P, text, size, color, serif, style }) => { const z = useZ(); return (
  <span style={{ fontFamily: serif ? SERIF : SANS, fontSize: (size ?? fsFree(P)) * z, color: color ?? CLAUDE.INK, lineHeight: 1.15, ...style }}>{text}</span>
); };

// [16:9, 9:16] zoom per scene
const ZOOMS: Record<string, [number, number]> = {
  YpHook: [1.35, 1], YpWatch: [1.2, 1], YpSize: [1.1, 1], YpUpload: [1.15, 1],
  YpOnce: [1.35, 1], YpFail: [1.2, 1], YpStatus: [1.3, 1.15], YpClose: [1.25, 1.2],
};

const W = (P: boolean) => (P ? 1080 : 1920);
const fade = (t: number, a: number, d = 0.08) => ease(ramp(t, a, a + d));

// ===========================================================================
// YpHook — B02: Part 1's Pass folder is the input; manual upload → my script
// ===========================================================================
export const ypHookSchema = z.object({
  title: z.string().default('Part 2 starts at Pass'),
  part1: z.string().default('Part 1 · 4K check (input)'),
  folders: z.array(z.object({ fellow: z.string(), file: z.string() })).default([
    { fellow: 'Fellow A', file: 'RagPipelines_FellowA.mp4' },
    { fellow: 'Fellow B', file: 'VectorDatabases_FellowB.mov' },
  ]),
  manual: z.string().default('manual upload'),
  mine: z.string().default('Part 2 · my script'),
  sparkLine: z.string().default('It runs on its own.'),
  durationSeconds: z.number().optional(),
});
export const ypHookMeta = durMeta(6.4);
export const YpHook: React.FC<z.infer<typeof ypHookSchema>> = ({ title, part1, folders, manual, mine, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const win = P ? { x: S.x, y: 400, w: S.w } : { x: S.x, y: 320, w: 1060 };
  const rowFs = P ? 40 : 40;
  const strike = ease(ramp(t, 0.6, 0.68));
  const mineIn = fade(t, 0.66);
  const flow = ease(ramp(t, 0.42, 0.56));
  const ytX = P ? S.x + 450 : 1400;
  const ytY = P ? 960 : 360;
  return (
    <Zoom.Provider value={ZOOMS.YpHook[P ? 1 : 0]}><AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: win.x, top: win.y - (P ? 104 : 112) }}>
        <Chip text={part1} size={P ? 44 : 40} fill={CLAUDE.INK_SOFT} a={fade(t, 0.12)} />
      </div>
      <Win P={P} x={win.x} y={win.y} w={win.w} logo="drive" title="Drive  ›  Pass" a={fade(t, 0)}>
        <div style={{ padding: P ? '26px 30px' : '22px 28px', display: 'flex', flexDirection: 'column', gap: P ? 18 : 14 }}>
          {folders.map((f, i) => (
            <React.Fragment key={f.fellow}>
              <Row gap={P ? 22 : 18} a={fade(t, 0.04 + i * 0.06)}>
                <FolderIcon s={P ? 84 : 58} />
                <Txt P={P} text={f.fellow} />
              </Row>
              <Row gap={P ? 18 : 16} a={fade(t, 0.16 + i * 0.1)} style={{ paddingLeft: P ? 70 : 76 }}>
                <FolderIcon s={P ? 64 : 50} shortcut video />
                <Chip text={f.file} size={rowFs} fill={CLAUDE.INK_SOFT} />
              </Row>
            </React.Fragment>
          ))}
        </div>
      </Win>
      {/* the hand-off to YouTube */}
      <div style={{ position: 'absolute', left: P ? S.x + 170 : 1185, top: P ? 1040 : 500, width: P ? 220 : 190, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14, opacity: flow }}>
        <Arrow len={P ? 200 : 180} sw={P ? 10 : 9} />
      </div>
      <div style={{ position: 'absolute', left: ytX, top: ytY, opacity: flow }}>
        <Logo name="youtube" size={P ? 230 : 300} />
      </div>
      <div style={{ position: 'absolute', left: P ? S.x : 1180, top: P ? 1215 : 830, width: P ? S.w : S.r - 1180, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: P ? 6 : 18 }}>
        {strike < 1 && (
          <span style={{ position: 'relative', opacity: flow * (1 - mineIn) }}>
            <Txt P={P} text={manual} />
            <span style={{ position: 'absolute', left: -6, right: -6, top: '55%', height: P ? 8 : 6, background: ACC_TEXT, transform: `scaleX(${strike})`, transformOrigin: 'left', zIndex: -1 }} />
          </span>
        )}
      </div>
      <div style={{ position: 'absolute', left: P ? S.x : 1180, top: P ? 1205 : 820, width: P ? S.w : S.r - 1180, display: 'flex', justifyContent: 'center', opacity: mineIn }}>
        <Chip text={mine} size={P ? 52 : 46} fill={ACC_TEXT} />
      </div>
      <Spark st={st} text={sparkLine} at={0.82} />
      <Bug st={st} />
    </AbsoluteFill></Zoom.Provider>
  );
};

// ===========================================================================
// YpWatch — B03: every 10 minutes, Drive's changes → consider_ → Sheet row PENDING
// verdicts copied from sim.out.txt §0
// ===========================================================================
export const ypWatchSchema = z.object({
  title: z.string().default('Watching for new shortcuts'),
  every: z.string().default('every 10 min'),
  api: z.string().default('Drive.Changes.list'),
  checks: z.array(z.object({ what: z.string(), verdict: z.string() })).default([
    { what: 'new shortcut in Pass / Fellow A', verdict: 'PENDING' },
    { what: 'its own output', verdict: 'ignored' },
    { what: 'created before setup', verdict: 'ignored' },
    { what: 'directly in Pass, no Fellow', verdict: 'ignored' },
    { what: 'inside TooLargeForUpload', verdict: 'ignored' },
  ]),
  row: z.object({ name: z.string(), fellow: z.string(), result: z.string() }).default({ name: 'RagPipelines_FellowA.mp4', fellow: 'Fellow A', result: 'PENDING' }),
  sparkLine: z.string().default('Only new shortcuts.'),
  durationSeconds: z.number().optional(),
});
export const ypWatchMeta = durMeta(6.0);
export const YpWatch: React.FC<z.infer<typeof ypWatchSchema>> = ({ title, every, api, checks, row, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const ang = t * 360 * 1.5;
  const cIn = (i: number) => fade(t, 0.14 + i * 0.07);
  const sheetIn = fade(t, 0.52);
  const rowIn = fade(t, 0.6);
  const chk = P ? 38 : 42;
  const clock = (
    <svg viewBox="0 0 100 100" width={P ? 120 : 110} height={P ? 120 : 110} style={{ flex: 'none' }}>
      <circle cx={50} cy={50} r={44} fill={CLAUDE.CARD} stroke={LINE} strokeWidth={7} />
      <line x1={50} y1={50} x2={50 + 30 * Math.sin((ang * Math.PI) / 180)} y2={50 - 30 * Math.cos((ang * Math.PI) / 180)} stroke={ACC_TEXT} strokeWidth={7} strokeLinecap="round" />
      <line x1={50} y1={50} x2={50} y2={26} stroke={LINE} strokeWidth={7} strokeLinecap="round" />
    </svg>
  );
  const top = P ? 300 : 210;
  return (
    <Zoom.Provider value={ZOOMS.YpWatch[P ? 1 : 0]}><AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Row gap={P ? 14 : 22} a={fade(t, 0.02)} style={{ position: 'absolute', left: S.x, top }}>
        {clock}
        <Chip text={every} size={P ? 42 : 46} />
        <Logo name="drive" size={P ? 84 : 72} />
        <Chip text={api} size={P ? 32 : 40} mono fill={CLAUDE.INK_SOFT} />
      </Row>
      <div style={{ position: 'absolute', left: S.x, top: top + (P ? 150 : 175), width: P ? S.w : 1080, display: 'flex', flexDirection: 'column', gap: P ? 18 : 30 }}>
        {checks.map((c, i) => (
          <Row key={c.what} gap={18} a={cIn(i)} style={{ justifyContent: 'space-between' }}>
            {P ? <Chip text={c.what} size={chk} fill={CLAUDE.INK_SOFT} /> : <Txt P={P} text={c.what} />}
            <Chip text={c.verdict} size={chk} fill={c.verdict === 'PENDING' ? ACC_TEXT : CLAUDE.INK_SOFT} />
          </Row>
        ))}
      </div>
      <Win P={P} x={P ? S.x : 1230} y={P ? 960 : 385} w={P ? S.w : S.r - 1230} logo="sheets" title="Sheets  ›  Log" a={sheetIn}>
        <div style={{ padding: P ? '22px 26px' : '22px 24px', display: 'flex', flexDirection: 'column', gap: P ? 16 : 18 }}>
          <Row gap={14} style={{ flexWrap: 'wrap' }}>
            {['name', 'fellow', 'result'].map((h) => <Chip key={h} text={h} size={P ? 34 : 34} fill={CLAUDE.GHOST} />)}
          </Row>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 12, opacity: rowIn }}>
            <Chip text={row.name} size={P ? 40 : 32} fill={CLAUDE.INK_SOFT} style={{ alignSelf: 'flex-start' }} />
            <Row gap={14}><Chip text={row.fellow} size={P ? 40 : 36} fill={CLAUDE.INK_SOFT} /><Chip text={row.result} size={P ? 44 : 40} fill={ACC_TEXT} /></Row>
          </div>
        </div>
      </Win>
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill></Zoom.Provider>
  );
};

// ===========================================================================
// YpSize — B04: classifySize at the 45 MB default (rules_run.out.txt),
// the TooLargeForUpload mirror (sim.out.txt §2), my own masters (master_sizes.out.txt)
// ===========================================================================
export const ypSizeSchema = z.object({
  title: z.string().default('The size check'),
  samples: z.array(z.object({ mb: z.number(), result: z.string(), reason: z.string() })).default([
    { mb: 6, result: 'OK', reason: '6MB, within the 45MB limit' },
    { mb: 44.9, result: 'OK', reason: '44.9MB, within the 45MB limit' },
    { mb: 45, result: 'OK', reason: '45MB, within the 45MB limit' },
    { mb: 60, result: 'TOO_LARGE', reason: '60MB exceeds the 45MB upload limit; re-render shorter or at a lower bitrate' },
  ]),
  limit: z.string().default('limit 45 MB'),
  ceiling: z.string().default('Apps Script ≈ 50 MB'),
  mirror: z.array(z.string()).default(['Pass', 'TooLargeForUpload', 'Fellow B', 'LongTalk_FellowB.mp4']),
  uploads: z.string().default('upload calls: 0'),
  masters: z.string().default('my 4K masters: 5.3–10.3 MB'),
  sparkLine: z.string().default('Too big waits for a person.'),
  durationSeconds: z.number().optional(),
});
export const ypSizeMeta = durMeta(5.9);
export const YpSize: React.FC<z.infer<typeof ypSizeSchema>> = ({ title, samples, limit, ceiling, mirror, uploads, masters, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const ax = P ? { x0: S.x + 40, x1: S.r - 60, y: 520 } : { x0: S.x + 50, x1: S.r - 90, y: 350 };
  const X = (mb: number) => ax.x0 + (mb / 60) * (ax.x1 - ax.x0);
  const axIn = fade(t, 0.02);
  const sIn = (i: number) => fade(t, 0.14 + i * 0.08);
  const mirIn = fade(t, 0.55);
  const masIn = fade(t, 0.7);
  const tickFs = P ? 36 : 40;
  const logFs = P ? 25 : 25;
  return (
    <Zoom.Provider value={ZOOMS.YpSize[P ? 1 : 0]}><AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      {/* axis */}
      <svg width={W(P)} height={P ? 1920 : 1080} style={{ position: 'absolute', left: 0, top: 0, opacity: axIn, overflow: 'visible' }}>
        <line x1={ax.x0} y1={ax.y} x2={ax.x1} y2={ax.y} stroke={LINE} strokeWidth={6} />
        {/* my masters band */}
        <rect x={X(5.3)} y={ax.y - 16} width={X(10.3) - X(5.3)} height={32} rx={6} fill={LINE} opacity={masIn} />
        <line x1={X(45)} y1={ax.y - (P ? 150 : 140)} x2={X(45)} y2={ax.y + 26} stroke={ACC_TEXT} strokeWidth={6} strokeDasharray="16 12" />
        <line x1={X(50)} y1={ax.y - (P ? 150 : 140)} x2={X(50)} y2={ax.y + 26} stroke={CLAUDE.GHOST} strokeWidth={6} strokeDasharray="6 12" />
        {samples.map((s, i) => (
          <g key={s.mb} opacity={sIn(i)}>
            <circle cx={X(s.mb)} cy={ax.y} r={P ? 20 : 18} fill={s.result === 'OK' ? CLAUDE.INK : ACC_TEXT} stroke={CLAUDE.CARD} strokeWidth={4} />
          </g>
        ))}
      </svg>
      {[0, 10, 20, 30, 40, 50, 60].map((v) => (
        <div key={v} style={{ position: 'absolute', left: X(v) - 60, width: 120, top: ax.y + 34, textAlign: 'center', opacity: axIn }}>
          <Chip text={`${v}`} size={tickFs} fill={CLAUDE.INK_SOFT} />
        </div>
      ))}
      <div style={{ position: 'absolute', left: X(45) - (P ? 400 : 300), top: ax.y - (P ? 220 : 200), opacity: axIn }}>
        <Chip text={limit} size={P ? 38 : 38} fill={ACC_TEXT} />
      </div>
      <div style={{ position: 'absolute', ...(P ? { right: W(P) - S.r } : { left: X(50) - 60 }), top: ax.y - (P ? 220 : 200), opacity: axIn }}>
        <Chip text={ceiling} size={P ? 34 : 36} fill={CLAUDE.GHOST} />
      </div>
      <div style={{ position: 'absolute', left: X(5.3) - 10, top: ax.y - (P ? 100 : 90), opacity: masIn }}>
        <Chip text={masters} size={P ? 34 : 36} fill={LINE} />
      </div>
      <LogCard x={S.x} y={P ? 650 : 480} w={P ? S.w : 1010} size={logFs}
        lines={samples.flatMap((s, i) => [
          { text: `classifySize(${s.mb}, 45) -> ${s.result}`, a: sIn(i), accent: s.result !== 'OK' },
          { text: `  ${s.reason}`, a: sIn(i) },
        ])} gap={P ? 8 : 6} />
      <div style={{ position: 'absolute', left: P ? S.x : 1150, top: P ? 1085 : 500, width: P ? S.w : S.r - 1150, opacity: mirIn,
        display: 'flex', flexDirection: P ? 'row' : 'column', flexWrap: 'wrap', gap: P ? 10 : 14, alignItems: 'flex-start' }}>
        {mirror.map((m, i) => (
          <Row key={m} gap={10} style={{ paddingLeft: P ? 0 : i * 34 }}>
            <FolderIcon s={P ? 50 : 52} video={i === mirror.length - 1} shortcut={i === mirror.length - 1} />
            <Chip text={m} size={P ? 32 : 36} fill={i === 1 ? ACC_TEXT : CLAUDE.INK_SOFT} />
          </Row>
        ))}
        <Chip text={uploads} size={P ? 36 : 40} mono style={{ marginTop: P ? 6 : 12 }} />
      </div>
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill></Zoom.Provider>
  );
};

// ===========================================================================
// YpUpload — B05: the upload request from sim.out.txt §1, title rules from title_run.out.txt
// ===========================================================================
export const ypUploadSchema = z.object({
  title: z.string().default('The upload'),
  file: z.string().default('RagPipelines_FellowA.mp4'),
  fields: z.array(z.object({ label: z.string(), value: z.string() })).default([
    { label: 'Title', value: 'Rag Pipelines' },
    { label: 'Description', value: 'Submitted by Fellow A via the Brutalist Fellows pipeline.' },
    { label: 'Category', value: 'Education' },
    { label: 'Visibility', value: 'Private' },
  ]),
  playlist: z.string().default('✓ added to the playlist'),
  rules: z.array(z.string()).default([
    'titleFrom_(…113 chars…) -> 100 chars',
    'titleFrom_("Rag Pipelines <Draft>_FellowB.mp4")',
    '  -> "Rag Pipelines Draft"',
  ]),
  sparkLine: z.string().default('Private, then playlisted.'),
  durationSeconds: z.number().optional(),
});
export const ypUploadMeta = durMeta(5.1);
export const YpUpload: React.FC<z.infer<typeof ypUploadSchema>> = ({ title, file, fields, playlist, rules, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const fIn = (i: number) => fade(t, 0.14 + i * 0.09);
  const plIn = fade(t, 0.66);
  const ruIn = fade(t, 0.5);
  const win = P ? { x: S.x, y: 400, w: S.w } : { x: 760, y: 200, w: S.r - 760 };
  return (
    <Zoom.Provider value={ZOOMS.YpUpload[P ? 1 : 0]}><AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 290 : 300, width: P ? S.w : 620, display: 'flex', flexDirection: P ? 'row' : 'column', alignItems: P ? 'center' : 'flex-start', gap: 18, opacity: fade(t, 0.02) }}>
        <Row gap={14} style={{ flexDirection: P ? 'row' : 'column', alignItems: 'flex-start' }}><Logo name="drive" size={P ? 64 : 64} /><Chip text={file} size={P ? 36 : 36} fill={CLAUDE.INK_SOFT} /></Row>
        {!P && <Arrow len={220} style={{ marginLeft: 60 }} />}
      </div>
      <Win P={P} x={win.x} y={win.y} w={win.w} logo="youtube" title="YouTube  ›  Upload video" a={fade(t, 0.04)}>
        <div style={{ padding: P ? '24px 28px' : '22px 30px', display: 'flex', flexDirection: 'column', gap: P ? 20 : 18 }}>
          {fields.map((f, i) => (
            <div key={f.label} style={{ display: 'flex', flexDirection: 'row', alignItems: 'center', gap: P ? 16 : 20, opacity: fIn(i) }}>
              <Txt P={P} text={f.label} size={P ? 44 : 44} color={CLAUDE.INK} style={{ width: P ? 270 : 330, flex: 'none', fontFamily: SANS, ...(P ? {} : {}) }} />
              <Chip text={f.value} size={P ? 40 : 40} wrap fill={f.label === 'Title' ? ACC_TEXT : CLAUDE.INK} style={{ maxWidth: P ? S.w - 350 : 660 }} />
            </div>
          ))}
          <Row a={plIn} gap={14}><Chip text={playlist} size={P ? 46 : 44} fill={CLAUDE.INK} /></Row>
        </div>
      </Win>
      <LogCard x={S.x} y={P ? 1080 : 650} w={P ? S.w : 620} size={P ? 26 : 25} a={ruIn} lines={rules.map((r) => ({ text: r }))} gap={6} />
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill></Zoom.Provider>
  );
};

// ===========================================================================
// YpOnce — B06: sim.out.txt §1 — playlist fails once, upload called exactly once
// ===========================================================================
export const ypOnceSchema = z.object({
  title: z.string().default('Never uploaded twice'),
  runs: z.array(z.object({ run: z.string(), result: z.string(), youtubeId: z.string(), attempts: z.string(), reason: z.string(), steps: z.array(z.object({ s: z.string(), ok: z.boolean() })) })).default([
    { run: 'run 1', result: 'UPLOADED', youtubeId: 'VIDEO_ID', attempts: '1', reason: 'error, will retry: mock playlist error',
      steps: [{ s: 'upload', ok: true }, { s: 'id saved', ok: true }, { s: 'playlist', ok: false }] },
    { run: 'run 2', result: 'PLAYLISTED', youtubeId: 'VIDEO_ID', attempts: '2', reason: 'live on the private playlist',
      steps: [{ s: 'upload skipped', ok: true }, { s: 'playlist', ok: true }] },
  ]),
  counter: z.string().default('YouTube.Videos.insert calls'),
  // Main.js lines 259-263, verbatim (the id is saved before addToPlaylist_ runs)
  code: z.array(z.string()).default(["r[COL.youtubeId] = video.id;", "r[COL.result] = 'UPLOADED';", 'addToPlaylist_(c, r);']),
  sparkLine: z.string().default('Uploaded exactly once.'),
  durationSeconds: z.number().optional(),
});
export const ypOnceMeta = durMeta(4.4);
export const YpOnce: React.FC<z.infer<typeof ypOnceSchema>> = ({ title, runs, counter, code, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const rIn = (i: number) => fade(t, 0.1 + i * 0.3, 0.06);
  const sIn = (i: number, j: number) => fade(t, 0.12 + i * 0.3 + j * 0.06, 0.05);
  const cur = t < 0.4 ? -1 : t < 0.55 ? 0 : 1;
  const r = cur >= 0 ? runs[cur] : { result: 'PENDING', youtubeId: '', attempts: '0', reason: '' };
  const cIn = fade(t, 0.66);
  const cell = P ? 36 : 34;
  return (
    <Zoom.Provider value={ZOOMS.YpOnce[P ? 1 : 0]}><AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Win P={P} x={S.x} y={P ? 290 : 200} w={S.w} logo="sheets" title={P ? 'Sheets  ›  Log' : 'Sheets  ›  Log  ›  RagPipelines_FellowA.mp4'} a={fade(t, 0.02)}>
        <div style={{ padding: P ? '20px 26px' : '18px 26px', display: 'flex', flexWrap: 'wrap', gap: P ? 14 : 16, alignItems: 'center' }}>
          <Chip text={`result: ${r.result}`} size={P ? 42 : 40} fill={stateFill(r.result)} />
          <Chip text={`youtubeId: ${r.youtubeId || '—'}`} size={cell} fill={CLAUDE.INK_SOFT} />
          <Chip text={`attempts: ${r.attempts}`} size={cell} fill={CLAUDE.INK_SOFT} />
          {r.reason && <Chip text={`reason: ${r.reason}`} size={cell} mono fill={CLAUDE.INK} wrap />}
        </div>
      </Win>
      <div style={{ position: 'absolute', left: S.x, top: P ? 700 : 560, width: P ? S.w : 1180, display: 'flex', flexDirection: 'column', gap: P ? 24 : 22 }}>
        {runs.map((ru, i) => (
          <Row key={ru.run} gap={P ? 12 : 18} a={rIn(i)} style={{ flexWrap: 'wrap' }}>
            <Txt P={P} text={ru.run} style={{ width: P ? 230 : 160 }} />
            {ru.steps.map((s, j) => (
              <Chip key={s.s} text={`${s.ok ? '✓' : '✗'} ${s.s}`} size={P ? 40 : 40} fill={s.ok ? CLAUDE.INK : ACC_TEXT} a={sIn(i, j)} />
            ))}
          </Row>
        ))}
      </div>
      <LogCard x={S.x} y={P ? 930 : 770} w={P ? S.w : 820} size={P ? 28 : 20} a={fade(t, 0.3)} gap={4}
        lines={code.map((c) => ({ text: c }))} />
      <div style={{ position: 'absolute', left: P ? S.x : 1240, top: P ? 1110 : 470, width: P ? S.w : S.r - 1260, display: 'flex', flexDirection: P ? 'row' : 'column', alignItems: 'center', justifyContent: 'center', gap: P ? 26 : 6, opacity: cIn }}>
        <span style={{ fontFamily: SERIF, fontSize: P ? 220 : 340, lineHeight: 1, color: ACC_TEXT }}>1</span>
        <Chip text={counter} size={P ? 34 : 24} mono />
      </div>
      <Spark st={st} text={sparkLine} at={0.82} />
      <Bug st={st} />
    </AbsoluteFill></Zoom.Provider>
  );
};

// ===========================================================================
// YpFail — B07: sim.out.txt §3–6 and the run() guards in Main.js
// ===========================================================================
export const ypFailSchema = z.object({
  title: z.string().default('When things go wrong'),
  rows: z.array(z.object({ name: z.string(), result: z.string(), reason: z.string(), attempts: z.number() })).default([
    { name: 'A_FellowA.mp4', result: 'GONE', reason: 'shortcut deleted before it was processed', attempts: 1 },
    { name: 'B_FellowB.mp4', result: 'GONE', reason: 'source video permanently deleted', attempts: 1 },
    { name: 'C_FellowA.mp4', result: 'UPLOAD_FAILED', reason: 'gave up after 5 attempts', attempts: 6 },
    { name: 'D_FellowB.mp4', result: 'PLAYLIST_FAILED', reason: 'uploaded as video id VIDEO_ID but could not be added to the playlist after 5 attempts; add it manually', attempts: 6 },
  ]),
  budget: z.string().default('each run stops at 4.5 min · limit 6 min'),
  lockLine: z.string().default('The previous run is still going; skipping this one.'),
  budgetLine: z.string().default('Time budget used; the rest wait for the next run.'),
  sparkLine: z.string().default('Stops, flags, resumes.'),
  durationSeconds: z.number().optional(),
});
export const ypFailMeta = durMeta(5.8);
export const YpFail: React.FC<z.infer<typeof ypFailSchema>> = ({ title, rows, budget, lockLine, budgetLine, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const rowIn = (i: number) => fade(t, 0.04 + i * 0.08);
  // attempts tick 1 → 6 for the two retrying rows between 0.22 and 0.5
  const att = (n: number) => (n === 1 ? 1 : Math.max(1, Math.min(6, 1 + Math.floor(ramp(t, 0.22, 0.5) * 6))));
  const tIn = fade(t, 0.52);
  const tim = ease(ramp(t, 0.55, 0.68));
  const lkIn = fade(t, 0.68);
  const barX = P ? S.x : 1290, barW = P ? S.w : S.r - 1290;
  return (
    <Zoom.Provider value={ZOOMS.YpFail[P ? 1 : 0]}><AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 290 : 200, width: P ? S.w : 1130, display: 'flex', flexDirection: 'column', gap: P ? 16 : 18 }}>
        {rows.map((r, i) => {
          const a = att(r.attempts);
          const done = r.attempts === 1 || a >= 6;
          const shown = done ? r.result : 'PENDING';
          return (
            <div key={r.name} style={{ display: 'flex', flexDirection: 'column', gap: 8, opacity: rowIn(i) }}>
              <Row gap={14} style={{ flexWrap: 'wrap' }}>
                <Chip text={r.name} size={P ? 34 : 34} fill={CLAUDE.INK_SOFT} />
                <Chip text={shown} size={P ? 38 : 38} fill={stateFill(shown)} />
                {r.attempts > 1 && <Chip text={`attempts ${a}`} size={P ? 32 : 32} mono fill={CLAUDE.INK} />}
              </Row>
              {done && <Chip text={r.reason} size={P ? 28 : 28} mono wrap fill={CLAUDE.INK} style={{ alignSelf: 'flex-start', maxWidth: P ? S.w : 1120 }} />}
            </div>
          );
        })}
      </div>
      {/* run timer */}
      <div style={{ position: 'absolute', left: barX, top: P ? 930 : 280, width: barW, opacity: tIn }}>
        <Chip text={budget} size={P ? 34 : 32} wrap />
        <svg width={barW} height={70} style={{ display: 'block', marginTop: 16, overflow: 'visible' }}>
          <rect x={0} y={14} width={barW} height={40} rx={10} fill={CLAUDE.CARD} stroke={CLAUDE.BORDER} strokeWidth={3} />
          <rect x={0} y={14} width={barW * 0.75 * tim} height={40} rx={10} fill={LINE} />
          <line x1={barW * 0.75} y1={0} x2={barW * 0.75} y2={68} stroke={ACC_TEXT} strokeWidth={6} />
        </svg>
      </div>
      {/* the lock */}
      <div style={{ position: 'absolute', left: barX, top: P ? 1090 : 560, width: barW, opacity: lkIn, display: 'flex', flexDirection: P ? 'row' : 'column', gap: 16, alignItems: P ? 'center' : 'flex-start' }}>
        <svg viewBox="0 0 60 70" width={P ? 70 : 80} height={P ? 82 : 94} style={{ flex: 'none' }}>
          <path d="M16 32V20Q16 6 30 6Q44 6 44 20V32" fill="none" stroke={LINE} strokeWidth={8} />
          <rect x={6} y={30} width={48} height={36} rx={8} fill={LINE} />
        </svg>
        <LogCard x={0} y={0} w={P ? S.w - 90 : barW} size={P ? 26 : 26} lines={[{ text: lockLine }, { text: budgetLine, a: fade(t, 0.74) }]} gap={8} />
      </div>
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill></Zoom.Provider>
  );
};

// ===========================================================================
// YpStatus — B08: where it stands (Config.js: settings live in Script properties)
// ===========================================================================
export const ypStatusSchema = z.object({
  title: z.string().default('Where it stands'),
  done: z.array(z.string()).default(['Tested end to end on a test folder', 'Built like the real Fellows folder']),
  next: z.string().default('Next: the real Fellows Pass folder and the channel playlist, under the shared HAI account'),
  props: z.array(z.object({ key: z.string(), test: z.string(), real: z.string() })).default([
    { key: 'PASS_FOLDER_ID', test: 'test Pass folder', real: 'real Pass folder' },
    { key: 'PLAYLIST_ID', test: 'test playlist', real: 'channel playlist' },
  ]),
  same: z.string().default('same code, unchanged'),
  tree: z.array(z.string()).default(['Pass', 'Fellow A', 'Fellow B']),
  treeNote: z.string().default('test folder = real structure'),
  sparkLine: z.string().default('Same code, real folder.'),
  durationSeconds: z.number().optional(),
});
export const ypStatusMeta = durMeta(5.7);
export const YpStatus: React.FC<z.infer<typeof ypStatusSchema>> = ({ title, done, next, props, same, tree, treeNote, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const dIn = (i: number) => fade(t, 0.08 + i * 0.12);
  const swap = ease(ramp(t, 0.5, 0.6));
  const nIn = fade(t, 0.64);
  const card = P ? { x: S.x, y: 700, w: S.w } : { x: 1000, y: 220, w: S.r - 1000 };
  return (
    <Zoom.Provider value={ZOOMS.YpStatus[P ? 1 : 0]}><AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <div style={{ position: 'absolute', left: S.x, top: P ? 290 : 220, width: P ? S.w : 870, display: 'flex', flexDirection: 'column', gap: P ? 22 : 34 }}>
        {done.map((d, i) => (
          <Row key={d} gap={16} a={dIn(i)}>
            <Chip text="✓" size={P ? 44 : 44} />
            <Chip text={d} size={P ? 38 : 33} fill={CLAUDE.INK_SOFT} />
          </Row>
        ))}
        <Row gap={16} a={nIn} style={{ alignItems: 'flex-start' }}>
          <Chip text="→" size={P ? 44 : 44} fill={ACC_TEXT} />
          <Chip text={next} size={P ? 38 : 36} wrap fill={ACC_TEXT} style={{ maxWidth: P ? S.w - 110 : 760 }} />
        </Row>
      </div>
      <div style={{ position: 'absolute', left: card.x, top: card.y, width: card.w, opacity: fade(t, 0.3), background: CLAUDE.CARD, border: `3px solid ${CLAUDE.BORDER}`, borderRadius: 20, boxSizing: 'border-box', padding: P ? '22px 26px' : '24px 28px', display: 'flex', flexDirection: 'column', gap: P ? 16 : 20 }}>
        <Txt P={P} text="Script properties" size={P ? 76 : 48} />
        {props.map((p) => (
          <Row key={p.key} gap={14} style={{ flexWrap: P ? 'wrap' : 'nowrap' }}>
            <Chip text={p.key} size={P ? 34 : 30} mono />
            <span style={{ position: 'relative', display: 'inline-block' }}>
              <Chip text={p.test} size={P ? 34 : 30} fill={CLAUDE.INK_SOFT} a={1 - swap} />
              <Chip text={p.real} size={P ? 34 : 30} fill={ACC_TEXT} a={swap} style={{ position: 'absolute', left: 0, top: 0 }} />
            </span>
          </Row>
        ))}
        <Row gap={14} a={swap}><Chip text={same} size={P ? 36 : 36} /></Row>
      </div>
      <div style={{ position: 'absolute', left: P ? S.x : 1000, top: P ? 1130 : 640, width: P ? S.w : S.r - 1000, opacity: fade(t, 0.2), display: 'flex', flexDirection: P ? 'row' : 'column', flexWrap: 'wrap', gap: P ? 10 : 12 }}>
        <Chip text={treeNote} size={P ? 32 : 32} fill={CLAUDE.GHOST} />
        <Row gap={P ? 10 : 18} style={{ flexWrap: 'wrap' }}>
          {tree.map((f, i) => (
            <Row key={f} gap={8}><FolderIcon s={P ? 48 : 52} /><Chip text={f} size={P ? 30 : 34} fill={i === 0 ? CLAUDE.INK : CLAUDE.INK_SOFT} /></Row>
          ))}
        </Row>
      </div>
      <Spark st={st} text={sparkLine} at={0.84} />
      <Bug st={st} />
    </AbsoluteFill></Zoom.Provider>
  );
};

// ===========================================================================
// YpClose — B09: rows from the simulation runs; only the flagged ones need a person
// ===========================================================================
export const ypCloseSchema = z.object({
  title: z.string().default('People decide the rest'),
  rows: z.array(z.object({ name: z.string(), fellow: z.string(), result: z.string(), decide: z.boolean() })).default([
    { name: 'RagPipelines_FellowA.mp4', fellow: 'Fellow A', result: 'PLAYLISTED', decide: false },
    { name: 'LongTalk_FellowB.mp4', fellow: 'Fellow B', result: 'TOO_LARGE', decide: true },
    { name: 'A_FellowA.mp4', fellow: 'Fellow A', result: 'GONE', decide: false },
    { name: 'C_FellowA.mp4', fellow: 'Fellow A', result: 'UPLOAD_FAILED', decide: true },
    { name: 'D_FellowB.mp4', fellow: 'Fellow B', result: 'PLAYLIST_FAILED', decide: true },
  ]),
  decide: z.string().default('a person decides'),
  note: z.string().default('rows from the simulation runs'),
  sparkLine: z.string().default('The Sheet says when.'),
  durationSeconds: z.number().optional(),
});
export const ypCloseMeta = durMeta(3.3);
export const YpClose: React.FC<z.infer<typeof ypCloseSchema>> = ({ title, rows, decide, note, sparkLine }) => {
  const st = useStage(); const { t, P, S } = st;
  const rIn = (i: number) => fade(t, 0.04 + i * 0.05, 0.08);
  const hi = fade(t, 0.42);
  return (
    <Zoom.Provider value={ZOOMS.YpClose[P ? 1 : 0]}><AbsoluteFill style={{ background: CLAUDE.PAGE }}>
      <Title st={st} text={title} />
      <Win P={P} x={S.x} y={P ? 290 : 200} w={S.w} logo="sheets" title="Sheets  ›  Log" a={fade(t, 0)}>
        <div style={{ padding: P ? '20px 24px' : '18px 28px', display: 'flex', flexDirection: 'column', gap: P ? 14 : 14 }}>
          {rows.map((r, i) => (
            <div key={r.name} style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 12, opacity: rIn(i), flexWrap: P ? 'wrap' : 'nowrap',
              padding: P ? '8px 10px' : '6px 12px', borderRadius: 14, border: `4px solid ${r.decide && hi > 0.01 ? ACC_TEXT : 'transparent'}` }}>
              <Row gap={12} style={{ flexWrap: P ? 'wrap' : 'nowrap' }}>
                <Chip text={r.name} size={P ? 32 : 36} fill={CLAUDE.INK_SOFT} />
                {!P && <Chip text={r.fellow} size={34} fill={CLAUDE.INK_SOFT} />}
              </Row>
              <Row gap={12}>
                <Chip text={r.result} size={P ? 34 : 38} fill={stateFill(r.result)} />
                <Chip text={decide} size={P ? 30 : 34} fill={ACC_TEXT} a={r.decide ? hi : 0} />
              </Row>
            </div>
          ))}
        </div>
      </Win>
      <div style={{ position: 'absolute', left: S.x, top: P ? 1262 : 885, opacity: fade(t, 0.2) }}>
        <Chip text={note} size={P ? 30 : 30} fill={CLAUDE.GHOST} />
      </div>
      <Spark st={st} text={sparkLine} at={0.78} />
      <Bug st={st} />
    </AbsoluteFill></Zoom.Provider>
  );
};
