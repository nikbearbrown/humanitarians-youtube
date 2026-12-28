# FACTCHECK — sandbox-checks
Design facts from Myelin `docs/DESIGN_SPECIFICATION.md` (initial plan). Every checker/sandbox result on screen is copied from `demo/RUN-LOG.txt`; the demo scripts were run on `demo/candidates/*.py`.

| Beat | Claim | Verdict | Source |
|---|---|---|---|
| B00 | One step of the Myelin plan: checking code an AI wrote before trusting it | TRUE (plan) | DESIGN_SPECIFICATION.md §3 |
| B01 | AI-written functions must pass checks before an agent uses them | TRUE (plan: AST validation → sandbox → 98% gate → registry) | DESIGN_SPECIFICATION.md §3 |
| B02 | Code parsed into a syntax tree without running; banned imports/calls flagged (network, files) | TRUE (plan: "AST validation (bans network, disk I/O, dangerous modules)"); banned lists are illustrative | DESIGN_SPECIFICATION.md §3; demo/ast_check.py |
| B03 | Clean function PASS; `import requests` REJECT line 1; string-built `open` PASS (slipped through) | TRUE — measured | demo/RUN-LOG.txt |
| B04 | Separate process blocks files/network at runtime; caught `open('notes.txt')` | TRUE — measured; demo guard (Python audit hook), labelled "not a hardened sandbox". Plan: zero-network, zero-model subprocess sandbox | demo/RUN-LOG.txt; DESIGN_SPECIFICATION.md §3, §8 |
| B05 | Tested on newest 30%; ≥ 98% agreement on non-abstained cases; may say unsure | TRUE (plan) | DESIGN_SPECIFICATION.md §1, §3, §5 |
| B05 | Two IDs in one message → "unsure" | TRUE — measured | demo/RUN-LOG.txt |
