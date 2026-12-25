How do you swap out the system behind a play button without anyone noticing? Netflix tests the new one with copies of real traffic first. Here is how replay testing works, and why a raw diff of two correct answers is almost all noise.

This week's second reel walks through the Netflix Technology Blog post "Migrating Critical Traffic At Scale with No Downtime — Part 1" by Shyam Gala, Javier Fernandez-Ivern, Anup Rokkam Pratap and Devang Shah (May 4, 2023). It uses the post's own diagrams.

The idea:
1. Replay testing. Netflix copies real production requests and sends each one down two paths, the existing system and the new one, then captures both answers, compares them, and writes a report.
2. One number. Each copy shares an ID with its original, so the two answers join into a pair. The headline is the match rate: matching pairs over compared pairs. Engineers fix what doesn't match and replay until the mismatch rate is acceptably low.
3. Clear the noise first. Two correct answers rarely match byte for byte: timestamps differ, lists come back in another order, and the data behind them can change between the two calls. So each pair's lineage (a checksum of the data behind it) is checked, and both answers are normalized before the diff.
4. Who makes the copy. First the device sent every request twice, at the cost of the viewer's own device. Then a server forked the calls, which tangled replay code with business logic. Netflix's latest approach is a separate replay service that resends logged requests.

We tested the "clear the noise" step on a laptop. A toy version of the post's playback example (not Netflix's code or data): 10,000 requests, an old service, and a rewrite with one planted bug, a device table that forgot one rare old TV. While the replay ran, 8 titles gained a new language or encode. A raw diff flagged all 9,962 joined pairs, because timestamps always differ. Normalizing left 133. The lineage check left 16, and all 16 were the planted bug: every request from that one TV, 16 out of 10,000. Match rate: 9,811 of 9,827 compared pairs, 99.84%.

Try it yourself: give an assistant two responses that should mean the same thing, and ask which differences are noise and which are bugs.

Read the post: https://netflixtechblog.com/migrating-critical-traffic-at-scale-with-no-downtime-part-1-ba1c7a1c7835

Chapters
0:00 How do you prove a rewrite works?
0:09 Replay testing
0:20 One number: the match rate
0:32 Clear the noise first
0:46 Our toy run
1:01 Who makes the copy
1:14 Verdict
1:23 Your turn

Credits
Diagrams: Netflix Technology Blog, "Migrating Critical Traffic At Scale with No Downtime — Part 1" (Shyam Gala, Javier Fernandez-Ivern, Anup Rokkam Pratap, Devang Shah; May 4, 2023), used with credit.
Netflix "N" mark: Netflix's trademark (path from Simple Icons).
Our test: a deterministic Python toy (evidence/replay_test.py, seed 1211); the bug in it is planted.

Production note: narration is Kokoro TTS (am_onyx), local and free. Built with the brutalist.art toolkit (Remotion), with no paid services.

TAGS: Netflix, replay testing, traffic replay, shadow traffic, system migration, zero downtime, microservices, testing in production, regression testing, data lineage, software testing, Humanitarians AI, Computational Skepticism

HASHTAGS: #SoftwareTesting #Netflix #HumanitariansAI
