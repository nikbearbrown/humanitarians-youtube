// 7. ChannelTitleOutro — title-restate outro for a channel that is NOT claude-liam / @NikBearBrown
// (OUTRO-LOCK reserves ClaudeTitleOutro, its hardcoded handle and mascot, for claude-liam reels).
// Poster-style serif title with the terracotta period, the channel wordmark, the handle. No mascot.

export const channelTitleOutroSchema = z.object({
  title: z.string().default('Title'),
  handle: z.string().default('@HumanitariansAI'),
  logo: z.string().optional(),
  handleStyle: z.enum(['sans', 'serif']).default('sans'),   // serif: the handle in Claude serif ink, as the writer and recap bylines
  durationSeconds: z.number().optional(),
});

export const ChannelTitleOutro: React.FC<z.infer<typeof channelTitleOutroSchema>> = ({ title, handle, logo, handleStyle }) => {
  const { width, height, portrait, reveal } = useClock();
  const titleIn = Math.min(1, reveal(0.2, true));
  const markIn = Math.min(1, reveal(1.0, true));
  const t = title.replace(/[.]$/, '');
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE, alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ width: width * (portrait ? 0.84 : 0.86), textAlign: 'center', opacity: titleIn,
        transform: `translateY(${(1 - titleIn) * 24}px)` }}>
        <div style={{ fontFamily: SERIF, fontSize: portrait ? 138 : 150, lineHeight: 1.1, color: CLAUDE.INK }}>
          {t}<span style={{ color: CLAUDE.SPARK }}>.</span>
        </div>
        <div style={{ marginTop: portrait ? 420 : 60, opacity: markIn, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 22 }}>
          {logo && <Img src={staticFile(logo)} style={{ height: portrait ? 100 : 120 }} />}
          <div style={handleStyle === 'serif'
            ? { fontFamily: SERIF, fontSize: portrait ? 96 : 76, color: CLAUDE.INK }
            : { fontFamily: SANS, fontSize: portrait ? 84 : 64, color: CLAUDE.INK_SOFT, letterSpacing: 1 }}>{handle}</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
