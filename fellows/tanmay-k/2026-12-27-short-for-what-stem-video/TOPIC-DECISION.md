# Week 37 topic video: uniqueness sweep (2026-12-24)

Topic: `claude-for-computer-science/subagent-summary-protocol`
Status: built. Gate P passed 2026-12-24 (both scripts).

## Coverage
- origin/main at e854d4e6d (matches the GitHub tip): keyword search of fellows/.
- Unmerged branches: file paths only, via GitHub compare. Large branches may be capped at 300 files.
- 38 open PRs: file names and patches, keyword search.
- Keyword search can miss a reworded claim. Narration was read only for the closest films (opening ~2,600 characters each).

## Result
- No fellow film found on this topic.
- The library holds three versions of the reel: plain, `nbb-`, `claude-liam-`. Their claim: return a fixed-format summary, not raw dumps.

## Taken (do not use as the thesis)
| Claim | Where |
|---|---|
| Subagent keeps the main context clean; only the summary returns | claude/claude-agent-skills: vox-subagent-context, pattern-analysis-subagent |
| More agents cost reliability; handoffs lose things | fellows/adwait-c 2026-09-25-multi-agent-systems |
| Swarms help only if the task splits | fellows/muskan-k 2026-11-13-agent-swarms |
| Compaction silently loses details | fellows/harshita-n context-compaction |
| Silent drop versus refusal at the context limit | fellows/pranavi-j context-window-limits |
| "Done" can hide skipped work; completeness check | fellows/novia-d factcheck-handoff |
| A handoff needs a machine check | claude/claude-code handoff-condition-protocol |

## Candidate angles
A. "Short for What?" (recommended). A fixed-size summary is written before the next question is known, so which facts should survive depends on a question the writer may not have. Move: send the question down, and keep pointers to reopen sources. Testable with a local seeded simulation. Possible source, unverified: Tishby, Pereira, Bialek, information bottleneck (1999).

B. "Searched, or Skipped?" An empty risks field looks the same whether the subagent checked or never looked. Move: require a coverage field (read / not read). Nearer to novia-d's completeness check.

## Chosen
Angle A, "Short for What?" (`ANGLE.md`).

## Re-run before staging (2026-12-25)
- GitHub main tip is still e854d4e6d, the commit swept on 2026-12-24.
- 38 open PRs: title and file-name keyword search. One hit (a progress report, not a film on this topic). The only PR updated since 2026-12-24 is weekly reports and videos on other subjects; its added lines were searched.
- Unmerged branches without a PR were not re-checked.
- Result: no film found on this topic or claim.
