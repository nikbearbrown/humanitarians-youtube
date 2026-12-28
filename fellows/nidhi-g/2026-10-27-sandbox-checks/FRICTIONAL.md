# Frictional Log — Checking AI-Written Code

**Fellow:** Nidhi Grover<br>
**Project:** Iacon Autonomics (RL Environment)<br>
**Folder:** `2026-10-27-sandbox-checks`<br>
**Week:** Week 5 (2026-10-21 – 2026-10-27)<br>
**Type:** STEM/AI video<br>
**Project repository:** [myelin](https://github.com/nidhi-humanitarians/myelin)

---

## 2026-10-27 — Topic, demo and script
*(Written late on 2026-12-12; describes work from 2026-10-27.)*

- **What I was working on:** A short STEM/AI concept video for Week 5, drawn from the Myelin repository.
- **Tried / expected:** Asked Claude to suggest a topic that could be built in under 1 hour 15 minutes, then asked for something more technical that was still short.
- **Where it resisted / what I did next:** The first suggestion (why abstention makes agents safer) was not technical enough. I chose the sandbox check instead, asked for it to be explained and how it related to the project, and then went ahead. The checker was built and run before any narration was written, so the script describes real output.
- **Claude / others:** I provided the repository and the context and chose the topic. Claude wrote and ran the demo checker and turned the results into a script, which I approved.
- **Understand now / still don't:** A syntax-tree check alone is not enough: a function that built `open` from two strings passed it, and only the runtime guard blocked it.
- **Evidence:** [SCRIPT.md](SCRIPT.md) · [FACTCHECK.md](FACTCHECK.md) · [demo/RUN-LOG.txt](demo/RUN-LOG.txt)

## 2026-10-27 → 10-28 — Build
*(Written late on 2026-12-12; describes work from 2026-10-27 to 2026-10-28.)*

- **Where it resisted / what I did next:**
  - A code card in the second scene started past the safe edge and was moved before the build.
  - A new fill check held back the 16:9 build until the overview scene was re-rendered at the right size.
  - The build script stopped on a false alarm, was corrected, and the build resumed.
  - The first 9:16 master failed the final frame check because the opening header ran past the right edge; the portrait header was shortened to "Checking AI Code" and rebuilt.
- **Claude / others:** Claude ran the build and fixed these problems; I approved the final video.
- **Evidence:** [TYPECHECK.md](TYPECHECK.md) · [vertical/TYPECHECK.md](vertical/TYPECHECK.md) · [final/sandbox-checks.verified.json](final/sandbox-checks.verified.json) · [vertical/final/sandbox-checks-vertical.verified.json](vertical/final/sandbox-checks-vertical.verified.json) · [video](https://www.youtube.com/watch?v=WDqDvIFZDIQ)
