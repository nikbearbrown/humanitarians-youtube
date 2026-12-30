# Frictional Log: The Asset Ledger

## 2026-12-30: entry written after the work

**Record provenance:** written on 2026-12-30, after the work, from the records in this folder, and drafted with Claude's help. The folder date is 2026-12-11.

### What I tried
Make Walker's asset tool write one line for every call that saves a file or spends money, so the sources table and total spend come from a record and not from the agent's memory (Issue #3, PR #4).

### What stood out
Keeping it to "record only" helped. It kept the change small and easy to review, and the spend cap could become its own proposal later. The rig timeout showing 0¢ when 55¢ had been charged was the most useful thing the testing found.

### Where it resisted
- A character rig that timed out was recorded as 0¢, although 55¢ had been charged.
- A ledger written before any design command would have left the project without its status file.
- Testing with real providers would have cost money.

### What was done next
- The rig timeout now reports what was already charged: 30¢, or 55¢ once rigging has started.
- One line in the design skill fixed the missing status file.
- Provider calls were simulated: 19 of 19 edge cases, 60 of 60 parallel writes and 6 of 6 publish targets passed.
- A fresh agent, not told about the ledger, found the command by itself and copied the table correctly.

### Who did what
I decided the scope (record only, no spend cap), which recommendations to accept, the timing and the review points, and made the commits and PR myself. Claude (Claude Code) wrote the code, the tests and the record. At the 8 December meeting, Nik described the ledger as "memory for the game."

### What I understand now
The tool knows the model, the prompt and the cost at the moment it makes the asset, so that is the right place to write it down. An agent's memory gets shortened over a long run, but a file stays.

### What comes next
- Run a live check with a real key (about 2¢).
- Have a person confirm the provider licenses.
- The spend cap continued as Issue #5.

### Evidence
[README](README.md) · [full record](RECORD.md) · [report](REPORT.md) · [EVIDENCE.md](../EVIDENCE.md)
