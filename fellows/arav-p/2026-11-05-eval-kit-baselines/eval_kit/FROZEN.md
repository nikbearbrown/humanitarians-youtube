# eval_kit FROZEN
Single-cube kit: one 3.75 cm cube, closed box with 3 cm walls and a 6 x 6 cm inner area, randomized box and cube pose. Used for the single-cube results and Weeks 1-3. `evaluate_controller` runs seeds 0-49.

## Path change for portability, no geometry or physics changes
`scene.xml` line 2 (the MuJoCo Menagerie `<include>`) was changed when this kit was copied into the repo. No other line in any kit file changed; `evaluate.py` is byte-identical to the frozen original.

- original sha256: `ce05fc833544801fe7ec8c69809e47c20e7fdc93b4738c0f35757d294841297d`
- new sha256: `ead7305f11b5f044b6e3594284103ec0670209a606ed44fb479dcb10eb5ab6f4`
- diff (username in the original absolute path redacted as `<user>`):
```diff
-  <include file="/Users/<user>/Desktop/mujoco-menagerie/franka_emika_panda/panda.xml" />
+  <include file="../third_party/mujoco_menagerie/franka_emika_panda/panda.xml" />
```

## Second path change for portability, no geometry or physics changes
When the repo was restructured into `fellows/arav-p/`, this kit moved one folder deeper, so the Menagerie `<include>` on line 2 of `scene.xml` now goes up one more level. No other line in any kit file changed.

- previous sha256: `ead7305f11b5f044b6e3594284103ec0670209a606ed44fb479dcb10eb5ab6f4`
- new sha256: `23892c5480e408cbdb2ec87b811e06a17fccbf09dc5841c05c31e5286de4e788`
- diff:
```diff
-  <include file="../third_party/mujoco_menagerie/franka_emika_panda/panda.xml" />
+  <include file="../../third_party/mujoco_menagerie/franka_emika_panda/panda.xml" />
```
