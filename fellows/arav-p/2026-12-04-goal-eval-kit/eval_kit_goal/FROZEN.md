# eval_kit_goal FROZEN
Derived from eval_kit/ (box 12x12 cm inner, static, 4 quadrants; success = flat+at rest in TOP-LEFT quadrant; extra label 'Wrong quadrant'). See top of evaluate.py for the (assumed) image->box mapping: TOP_LEFT_SIGNS=(1,1).
Verified: `test_quadrants.py` -> 50/50 labels correct (log: week04/test_quadrants.log).

sha256 (files other than this one; computed at freeze):
```
b4c8d124609f5f8066eb03fc17e72058d87417005a7c1480e9f0acdc3801afef  eval_kit_goal/evaluate.py
f7c7a2d96c404258d4d469fba3db5309571138976384b3c7c2a5b663d3a6ff29  eval_kit_goal/scene.xml
96aafe85cdfb405b9412de70780d7fca27dd632c5cce8c585f9df93c63aa0292  eval_kit_goal/test_quadrants.py
```
Run: `cd eval_kit_goal && /opt/anaconda3/envs/franka/bin/python -c "import evaluate; from your_controller import controller_fn; evaluate.evaluate_controller(controller_fn)"` (evaluates seeds 0-49; one-liner check: `/opt/anaconda3/envs/franka/bin/python test_quadrants.py`)

## Path change for portability, no geometry or physics changes
`scene.xml` line 2 (the MuJoCo Menagerie `<include>`) was changed when this kit was copied into the repo. No other line in any kit file changed; `evaluate.py` and `test_quadrants.py` are byte-identical to the frozen original.

- original sha256: `f7c7a2d96c404258d4d469fba3db5309571138976384b3c7c2a5b663d3a6ff29`
- new sha256: `d0a42965044a71c6ca6475fcb4d5b96c894c9080e21783cfc2f0f0f9834963da`
- diff (username in the original absolute path redacted as `<user>`):
```diff
-  <include file="/Users/<user>/Desktop/mujoco-menagerie/franka_emika_panda/panda.xml" />
+  <include file="../third_party/mujoco_menagerie/franka_emika_panda/panda.xml" />
```

## Second path change for portability, no geometry or physics changes
When the repo was restructured into `fellows/arav-p/`, this kit moved one folder deeper, so the Menagerie `<include>` on line 2 of `scene.xml` now goes up one more level. No other line in any kit file changed.

- previous sha256: `d0a42965044a71c6ca6475fcb4d5b96c894c9080e21783cfc2f0f0f9834963da`
- new sha256: `535cd3d1cd99f75295a6931870fb340bd7f5de3aad67d2f1045d141ac98de5cd`
- diff:
```diff
-  <include file="../third_party/mujoco_menagerie/franka_emika_panda/panda.xml" />
+  <include file="../../third_party/mujoco_menagerie/franka_emika_panda/panda.xml" />
```
