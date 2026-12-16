// runtime/remotion/src/scenes/BackgroundAgents.tsx — ChannelTitleOutro, with handleStyle (serif handle, no logo),
// optional gap (title → handle spacing on 16:9) and pre-line titles (explicit line breaks) used by this film
export const channelTitleOutroSchema = z.object({
  title: z.string().default('Title'),
  handle: z.string().default('@HumanitariansAI'),
  logo: z.string().optional(),
  handleStyle: z.enum(['sans', 'serif']).default('sans'),   // serif: the handle in Claude serif ink, as the writer and recap bylines
  gap: z.number().optional(),   // title → handle spacing on 16:9 (default 60)
  durationSeconds: z.number().optional(),
});

export const ChannelTitleOutro: React.FC<z.infer<typeof channelTitleOutroSchema>> = ({ title, handle, logo, handleStyle, gap }) => {
  const { width, height, portrait, reveal } = useClock();
  const titleIn = Math.min(1, reveal(0.2, true));
  const markIn = Math.min(1, reveal(1.0, true));
  const t = title.replace(/[.]$/, '');
  return (
    <AbsoluteFill style={{ background: CLAUDE.PAGE, alignItems: 'center', justifyContent: 'center' }}>
      <div style={{ width: width * (portrait ? 0.84 : 0.86), textAlign: 'center', opacity: titleIn,
        transform: `translateY(${(1 - titleIn) * 24}px)` }}>
        <div style={{ fontFamily: SERIF, fontSize: portrait ? 138 : 150, lineHeight: 1.1, color: CLAUDE.INK, whiteSpace: 'pre-line' }}>
          {t}<span style={{ color: CLAUDE.SPARK }}>.</span>
        </div>
        <div style={{ marginTop: portrait ? 420 : (gap ?? 60), opacity: markIn, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 22 }}>
          {logo && <Img src={staticFile(logo)} style={{ height: portrait ? 100 : 120 }} />}
          <div style={handleStyle === 'serif'
            ? { fontFamily: SERIF, fontSize: portrait ? 96 : 76, color: CLAUDE.INK }
            : { fontFamily: SANS, fontSize: portrait ? 84 : 64, color: CLAUDE.INK_SOFT, letterSpacing: 1 }}>{handle}</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
