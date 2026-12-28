# PROMPTS — Check the Shape First

**No open generation slots.** No image model, no paid API.

## B00 — the on-screen typed ask
> LeetCode tags problems by pattern. What does each pattern assume about its input, and what breaks when that's false?

## B06 — the handoff the viewer can paste
> Here are a LeetCode problem's constraints: [paste]. Which patterns do they allow, what does each one assume, and what small input breaks the wrong one?

## Evidence commands
```bash
R=weekly_updates/2026-12-04-check-the-shape-first
python3 -I $R/evidence/window_check.py > $R/evidence/window_check.out      # ~3 s, seeded
# LeetCode facts: POST https://leetcode.com/graphql with
#   query q($titleSlug:String!){ question(titleSlug:$titleSlug){ questionFrontendId title difficulty isPaidOnly content topicTags{name} } }
# for minimum-size-subarray-sum, shortest-subarray-with-sum-at-least-k, two-sum-ii-input-array-is-sorted
# → evidence/leetcode_problems.out (first sentence, constraints, tags)
```
