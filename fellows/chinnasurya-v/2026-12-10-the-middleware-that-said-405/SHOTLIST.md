# SHOTLIST — THE MIDDLEWARE THAT SAID 405

3840x2160, 24 fps. Four colours, hard cuts only, no easing, no rounded corners.
All visuals rendered out-of-tree by `scenes/` into `media/`. Row scaffolding is
drawn from the first frame of every beat so the layout never re-flows.

| Beat | Act | What the viewer watches |
|---|---|---|
| B00 | INTRO · title card | TITLE. "THE MIDDLEWARE THAT SAID 405" flush left; signal rule above; mono subtitle `A REQUEST THAT NEVER ARRIVED`. |
| B01 | THE SYMPTOM | Two mono rows: `POST /api/lti/login` in paper. Hard cut. `405 METHOD NOT ALLOWED` in signal. |
| B02 | WHAT 405 ACTUALLY MEANS | One mute row: `NOT A BUG IN THE HANDLER`. Hard cut. One signal row, alone: `A DIFFERENT HANDLER ANSWERED`. |
| B03 | WHAT SITS IN FRONT | Three stacked rows: `REQUEST` in mute, `MIDDLEWARE` in signal, `ROUTE` in mute. The middle row twice the height of the others. |
| B04 | WHY THAT IS EXACTLY WRONG HERE | Four rows appearing on hard cuts, each replacing the last: `UNAUTHENTICATED`, `REDIRECT TO SIGN IN`, `GET ONLY`, `405` in signal. |
| B05 | THE FIX, AND THE PART THAT NEEDED CARE | Three mono rows, the first two in paper, the third in signal: `/api/lti/* - THROUGH`, `/api/access/verify - THROUGH`, `/api/access/generate-token - ST |
| B06 | WHAT MADE IT HARD TO SEE | Two rows in mute: `MIDDLEWARE - CORRECT` and `ROUTE - CORRECT`. Hard cut to one signal row: `THE ORDER - WRONG`. |
| B07 | OUTRO | Two rows: `THE HANDLER NEVER RAN` in mute, `LOOK FURTHER UP` in signal. Hard cut to the title restated. |

Audio is the master clock. Establishing states carry short fixed frame counts;
the settled content state carries the largest elastic weight.
