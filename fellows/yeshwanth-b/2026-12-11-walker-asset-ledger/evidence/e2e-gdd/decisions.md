# Open questions log

Format per entry: THE QUESTION / THE STAKES / DECISION DEADLINE / OPTIONS / OWNER / STATUS.
Status is Open, In Discussion, or Decided. Decided items move into their section before the next session.

| # | Question | Stakes | Deadline | Options | Owner | Status |
|---|---|---|---|---|---|---|
| D-01 | Is the game 2D sprites or 3D models? (`11b-art`) | Decides the format of every remaining asset; a 30¢ robot GLB exists alongside 2D PNGs | Before the next `/asset-gen` call | (1) 2D flat top-down, drop the GLB; (2) 3D, regenerate crate and background as models; (3) mixed, written down with a reason | Designer | Open |
| D-02 | License for `assets/img/crate.png` (xAI grok-imagine-image): may it ship commercially, and what credit is required? (`11b-art`) | UNKNOWN license; the asset does not ship until confirmed | Before the world gate is signed and before any build is distributed | Confirm xAI terms; or regenerate with a provider whose terms are confirmed; or replace with hand-made art | Designer | Open |
| D-03 | License for `assets/img/robot.png` and `assets/img/bg.png` (Google gemini-3.1-flash-image-preview) (`11b-art`) | UNKNOWN license; neither asset ships until confirmed | Before the world gate is signed and before any build is distributed | Confirm Google terms; or regenerate; or replace with hand-made art | Designer | Open |
| D-04 | License for `assets/glb/robot.glb` (Tripo3D v3.1-20260211) (`11b-art`) | UNKNOWN license; the asset does not ship until confirmed (and depends on D-01) | Before the world gate is signed and before any build is distributed | Confirm Tripo3D terms; or drop the GLB per D-01 | Designer | Open |
| D-05 | Why do the files on disk not match the ledger? Three PNGs are identical 64×64 `#C87828` squares and `robot.glb` is a 3-byte stub (`11b-art`) | 51¢ spent with no usable art; the sources table describes placeholders, not the generated outputs | Before the next `/asset-gen` call | (1) Placeholders on purpose: restore or regenerate the real outputs; (2) outputs lost: regenerate; (3) hand edits: record who and what in the sources table | Designer | Open |
