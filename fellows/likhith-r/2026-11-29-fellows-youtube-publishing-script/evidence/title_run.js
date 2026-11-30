// title_run.js — runs the real titleFrom_ (lines 277-288 of Main.js, copied verbatim into titleFrom.js).
const { titleFrom_ } = require('./titleFrom.js');
const long = 'HowTheFellowsPipelineChecksEveryVideoForFourKResolutionAndThenPublishesItToYouTubeAutomaticallyEveryTenMinutes_FellowA.mp4';
const long2 = 'HowOurFellowsPipelinePublishesEveryVideoThatPassesTheCheckStraightToThePlaylistWithNoManualStepsAtAll_FellowA.mp4';
const cases = [
  ['RagPipelines_FellowA.mp4', 'Fellow A'],
  ['VectorDatabases_FellowB.mov', 'Fellow B'],
  [long, 'Fellow A'],
  ['Why<AI>Agents_FellowB.mp4', 'Fellow B'],
  ['RagPipelines<v2>_FellowB.mp4', 'Fellow B'],
  ['Rag Pipelines <Draft>_FellowB.mp4', 'Fellow B'],
  [long2, 'Fellow A'],
  ['MCPProtocol_LikhithR.mp4', 'Likhith R'], // recorded, not shown: capital run "MCPP" is not split
];
for (const [name, fellow] of cases) {
  const t = titleFrom_(name, fellow);
  console.log(`titleFrom_(${JSON.stringify(name)} [${name.length} chars], ${JSON.stringify(fellow)})`);
  console.log(`  -> ${JSON.stringify(t)} [${t.length} chars]`);
}
