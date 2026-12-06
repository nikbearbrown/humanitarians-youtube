# FACTCHECK — claude-hai-walker-review

Every OBSERVED claim was re-run against **Walker `origin/main` `a596b23`** (github.com/nikbearbrown/walker), exported read-only with `git archive` by `evidence/run_evidence.sh`, on an Apple Silicon Mac (macOS 26.6.2, arm64). Outputs: `evidence/repo.txt`, `evidence/pip.txt`. The local clone was not modified.

| Beat | Claim on screen / in narration | Evidence | Result |
|---|---|---|---|
| B02 | Loop: Game brief → Build → Playtest → Inspect → Revise → Export | `README.md:4` | verbatim |
| B02 | `publish.sh --engine godot\|bevy\|babylon --agent claude\|codex` | `publish.sh:5`, cases at `:45-49` | matches |
| B02 | The agent must prove the result with a recording of the game running | `prompts/runtime.md:12` ("finish with a 15–20s video of the game in action") | matches |
| B03 | Four published items: runtime manifest, engine guide, asset-gen, gdd (Zelda) | `publish.sh:9`, `:99-133` | matches |
| B03 | asset-gen: images, video, 3D models, paid APIs | `asset-gen/SKILL.md:8,13,49` ("These are paid APIs") | matches |
| B03 | "about 40" `/gdd` commands, phase gates vision → build | 40 files in `gdd/commands/`; `gdd/SKILL.md:8` | matches |
| B04–B05 | "All contributions start with an issue. Do not open a PR without an approved issue." | `CONTRIBUTING.md:13` (bold in the file) | verbatim |
| B04–B05 | All 6 engine × agent combinations published | `repo.txt`: six `rc=0` | reproduced |
| B06 | Bevy repo, `gdd/commands/p3.md:6`, `:14`, `gdd/persona.md:112` | `repo.txt`, from `pub/bevy-claude/.claude/skills/gdd/` | verbatim; the persona excerpt is lines 112–113 |
| B06 | `engines/godot.md:3`: Godot 4 (.NET / Mono build), C# | `repo.txt` | on screen without the file's `**bold**` markers |
| B06 | Godot text reaches every engine | gdd skill lines naming Godot/GDScript: 5 in each of the 6 published repos | reproduced |
| B07 | `requirements.txt` lines 8–9: `onnxruntime-gpu`, `nvidia-cudnn-cu12==9.*` | `repo.txt` | verbatim |
| B07 | Terminal: two errors, then `Would install onnxruntime-1.32.0` | `pip.txt`, Python 3.14.4 / pip 26.3 | verbatim lines; each command's output trimmed to its error / result line |
| B07 | "Same result on Python 3.14 and 3.9." | `pip.txt`, Python 3.9.6 / pip 26.0.1: same two errors; CPU wheel resolves as `onnxruntime-1.19.2` | true. Note: `setup.md:77` says "Requires Python 3.10+" |
| B07 | `setup.md:81`: `pip install -r asset-gen/tools/requirements.txt`, for every platform | `setup.md:75-83` (the Python section has no per-OS split) | matches |
| B07 | The code already falls back to the CPU | `asset-gen/tools/rembg_matting.py:87` | verbatim excerpt (evidence for the narration's claim) |
| B08 | `tests/` and `.github/` not found | `repo.txt` | reproduced |
| B08 | 0 leftover `${TOKEN}` placeholders across all 6 | `repo.txt`: `total: 0` | reproduced |
| B09 | Fix 1: `publish.sh` fills `ENGINE_NAME` only in the manifest | `publish.sh:104-110` (skills) vs `:124-125` (manifest) | matches the problem the fix addresses |
| B09–B12 | Fixes and next steps | — | PROPOSED / PENDING; nothing opened, approved or merged |

## Spoken spellings (TTS only; the on-screen text is unchanged)

`publish.sh` → "publish dot S H" · `GDScript` → "G D Script" · `C#` → "C sharp" · `CI` → "C I" · `GPU` → "G P U".

## Notes for the reviewer

- The brief's terminal is an excerpt: the real pip output for `nvidia-cudnn-cu12` is a longer build traceback that ends in the `RuntimeError` line shown. The full logs are in `evidence/pip.txt`.
- Fix 2 as proposed limits the GPU packages to `sys_platform == "linux"`. NVIDIA also publishes Windows wheels for both packages, so this marker would move Windows users to the CPU build. That is a decision for the maintainers, worth stating in the issue.
- On the GitHub `main` the persona text is at line 112. In the older local clone (`86ad659`) it was line 111. The film follows `main`.
