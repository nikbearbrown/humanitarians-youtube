# Frictional log: Week 4, point-in-time layer

## 28 Dec 2026

**Tried and expected.** Build the lookup that decides what an agent may know on a given day, then check 50
values by hand against the filings. I expected the lookup to be the hard part.

**Where it resisted.**
- 50 clean checks do not reveal rare errors. Looking for impossible jumps instead turned up unit mistakes
  (thousands filed as dollars) at Atmos Energy and BankUnited, then 10,501 such jumps in total.
- Some companies report total revenue and contract revenue separately, and the "total" label was sometimes
  the smaller of the two. The larger one is now used.
- The first notes recorded 190,831 snapshots and 41 tags. The frozen table has 190,733 and 40; corrected.

**What Claude contributed.** Claude (Claude Code) wrote the code, read the 50 filings, found the errors above
and chose the rules for them. I reviewed the code.

**Now understood.** A random sample says how common errors can be; a targeted search finds the rare, large ones.

**Still open.** Nobody but Claude has read the 50 filings.
