# Frictional log — Nov 16–22, 2026

- Build was interrupted by a Python kernel / server death, then restarted. Hit a Claude 429 rate limit on the university account Nov 15 — waited for reset, then sent a small continuation only.
- Early knockout bug: knockout within 5s of kickoff was 29.8% over 30 matches; fixed with a kickoff reset (all cars home, full health, cannot be damaged for 2.5s) — 0% after the fix.
- Console error was a missing favicon.ico — added an empty icon, 0 console errors.
- 2026-11-17: Push was rejected at first (`main -> main (fetch first)`); fixed with `git pull --rebase`, then push succeeded, commit 29ce3d7.
- 2026-11-22: Played the game myself and recorded it.
