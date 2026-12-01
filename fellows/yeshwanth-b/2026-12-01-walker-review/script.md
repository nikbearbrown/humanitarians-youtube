# Script — Walker, Reviewed

ai-explainer, claude-hai channel (Yeshwanth Balaji, @HumanitariansAI), on the repo's spine (skills/make/ai-explainer/SKILL.md): cold open → hesitant-writer BLUF → body → recap → Your Turn → title outro. Narration: local Kokoro voice `am_onyx` at speed 0.9, an AI voice narrating as Yeshwanth Balaji.

## B00 · ClaudeComposerAsk · 0:00.0

**On screen:** Claude composer types the review question; three answer lines summarize the film

**Narration:** Hej, this is Yeshwanth Balaji. This is a review of Walker, Humanitarians AI's framework for building games with AI agents: what it does today, three problems I found and reproduced, and the fixes I'm proposing.

## B01 · BrutalistHesitantWriter · 0:15.0

**On screen:** the hesitant writer types "Walker is a game engine", strikes "a game engine" and corrects it to "a publisher"; two more lines: three problems reproduced, three fixes proposed

**Narration:** Walker is a publisher, not a game engine. Three problems, reproduced. Three fixes, proposed, and none of them merged yet. Here is the evidence for each one.

## B02 · WalkerBoard · OBSERVED · 0:26.9

**On screen:** the six-step loop as cards; then walker → publish.sh --engine … --agent … → new game repo, the three engines and two agents with their logos

**Narration:** Walker isn't a game. It's a publisher. One script, publish dot S H, copies a set of instructions into a new, empty game folder. An AI agent like Claude Code or Codex then builds the game there, and it has to prove the result with a recording of the game actually running, not just code that compiles.

## B03 · WalkerBoard · OBSERVED · 0:47.4

**On screen:** four numbered cards land on their phrases: runtime manifest, engine guide, asset-gen skill, gdd skill (Zelda)

**Narration:** Each game repo gets four things: the agent's working rules, a guide for the chosen engine, a tool for generating art with AI, and Zelda, a design assistant that writes the game design document the agent builds from.

## B04 · WalkerBoard · OBSERVED · 1:04.4

**On screen:** Walker's own contribution rule as a verbatim quote card, cited to CONTRIBUTING.md:13

**Narration:** Walker requires an approved issue before any code change, so the first job was evidence.

## B05 · WalkerBoard · OBSERVED · 1:13.4

**On screen:** four numbered method steps land on "read / published / scanned / tested"

**Narration:** So I read the source, published every engine and agent combination, scanned the output, and tested the setup on a real machine.

## B06 · WalkerBoard · OBSERVED · 1:24.1

**On screen:** three verbatim excerpts from the Bevy repo with Godot / GDScript in the warning colour; then p3.md "typed GDScript" ≠ godot.md:3 "C#"

**Narration:** I published a Bevy game, and its design assistant still says the engine is Godot and the language is G D Script. Even for actual Godot games, the design text says G D Script while the engine guide says C sharp. The design document and the code the agent writes can disagree from the very first step.

## B07 · WalkerBoard · OBSERVED · 1:45.5

**On screen:** requirements.txt with the two GPU lines marked; the captured arm64 terminal (two errors, then onnxruntime installs); setup.md:81; the CPU fallback line

**Narration:** The asset tool lists two packages that only exist for NVIDIA GPUs. On a Mac they can't be installed, yet the setup guide tells Mac users to install them. The CPU version of the same library installs fine, and the code already falls back to the CPU on its own. Only the dependency list is wrong. Students and nonprofit teams on ordinary laptops are blocked at step one.

## B08 · WalkerBoard · OBSERVED · 2:12.1

**On screen:** tests/ and .github/ → not found; the "checked and ruled out" card: 0 placeholders across all 6 combinations

**Narration:** Walker has no tests and no C I. I also checked whether unfilled template placeholders slip into published repos. Today none do. That isn't a bug, so I'm not reporting it as one. But nothing would catch it if it happened, which is the case for a test.

## B09 · WalkerBoard · PROPOSED · 2:30.1

**On screen:** fix card 1: problem on the left, the proposed fix on the right; the maintainer decision carries a PENDING tag

**Narration:** Three small, focused fixes. Make the design text follow the engine you chose.

## B10 · WalkerBoard · PROPOSED · 2:41.6

**On screen:** fix card 2: the platform-marked requirements lines and the setup.md note

**Narration:** Install G P U packages only where they can work.

## B11 · WalkerBoard · PROPOSED · 2:50.8

**On screen:** fix card 3: the publish smoke test, four steps, run as a GitHub Action on every PR

**Narration:** And add a smoke test that publishes every combination on every change, so problems like these get caught before anyone hits them.

## B12 · WalkerBoard · PENDING · 3:04.1

**On screen:** four numbered next steps; the closing status card: issues drafted · fixes proposed · nothing merged yet

**Narration:** Next, each finding becomes its own issue with this evidence attached. Once a maintainer approves, each fix ships as a small pull request with before-and-after proof. Evidence first, approval second, code third.

## B13 · ClaudeVerdictArtifact · 3:20.7

**On screen:** recap artifact page: the three issues and the status of the fixes

**Narration:** Recap. Walker publishes the instructions an AI agent builds a game from. The design text names Godot for every engine, the install fails on a Mac, and nothing tests a publish. Three fixes are proposed, and none of them is merged.

## B14 · ClaudeComposerAsk · 3:37.0

**On screen:** Your Turn composer types the suggested prompt; two "look for" lines

**Narration:** Your turn. Paste this into Claude: Here is an open-source project I use. Read its contributing guide first. Then help me reproduce one real problem from a clean install, show me the exact commands and output, and draft an issue with a fix marked as a proposal, not a pull request. Watch two things in the answer: whether it reads the rules before it suggests any code, and whether every claim comes with a command you can run yourself. That's the difference between a review and an opinion.

## B15 · ChannelTitleOutro · 4:04.7

**On screen:** title-restate outro with the Humanitarians AI wordmark and @HumanitariansAI

**Narration:** Walker, Reviewed: What It Does, What's Broken, How to Fix It Humanitarians AI.

Total: 251.8 s.
