# PROMPTS - week10 (Nov 23)

No external generative image or video models are used. All approved visual beats render locally from Remotion scene props.

## B00 - cold-open question

> Can we prove the patch optimizer reaches OpenVLA's attention before training a single patch?

## B01 - claim-boundary correction

> Correct "the patch now steers the robot" to "the patch now tests the gradient," and show the tempting claim beside the actual one.

## B02 - differentiable training path

> Input: static plain-coaster frames. Phases: Kornia composite, 16x16 token mask, frozen OpenVLA attention forward, masked attention loss plus TV. Output: patch gradient and checkpoint.

## B03 - path terms

> Define three terms: the fused six-channel visual input, attention mass on the patch cells, and total-variation smoothness.

## B04 - executed evidence

> Show 3/3 local tests, live HTTP 200, attention mass 0.36921, and patch gradient L1 11.35 as measured rows, sourced from the attention-magnet smoke suite on libero-object.

## B05 - result artifact

> The trainer is implemented and the live one-step gradient check passes. End on the boundary: no trained attention-magnet patch, no steering success claimed.

## B06 - viewer handoff

> Design a test that proves a frozen VLA's attention gradient reaches a composited patch without changing model weights. Include a processor-equivalence check, a token-mask check, and a finite-gradient check.

## B07 - outro

> Restate the episode title "Attention-Magnet Training Path" under the Security In Physical AI descriptor.
