# Frictional log: Week 5, features, spec and freeze

## 28 Dec 2026

**Tried and expected.** Turn the filings and prices into features, write the rules down, and freeze everything
before any training. I expected this to be mostly bookkeeping.

**Where it resisted.**
- Yahoo's "close" is already adjusted for later splits, so share count times price gave the wrong company size.
  A split history was downloaded and every later split is undone.
- Firms that report shares by class have no single share count, so they have no market value. Left missing.
- Git on Windows would have changed line endings and broken the fingerprints on a fresh copy.
  `.gitattributes` now pins them.

**What Claude contributed.** Claude (Claude Code) wrote the code and the spec, found and fixed the split
problem, and ran the checks and the rebuild. I reviewed the code.

**Now understood.** A freeze only means something if the frozen inputs rebuild the same files.

**Still open.** Survivorship is stated, not fixed.
