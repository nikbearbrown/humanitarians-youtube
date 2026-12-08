# PEDAGOGY — policy-decompilation-evaluation

**Audience:** PM, fellows and early-career engineers.

**Goal:** the viewer leaves knowing:
- why a held-out test, independent agents and pre-registered baselines turn one good result into evidence
- that the only MountainCar misses are float32 ties
- that "exact" is solved but "short and exact" is not

**Order and why:**
1. **Ask (B00):** last week's three gaps become this week's question.
2. **Protocol (B01):** the rules come before any number, so the numbers can be trusted. "Used once" is the key idea.
3. **Agents and baselines (B02):** independent agents, plus baselines written before results. This rules out lucky agents and tuned comparisons.
4. **Final test (B03):** the headline, as perfect games per environment, with the tree and hand rule alongside.
5. **CartPole bars (B04):** one chart shows the gap between "close" (93%, 85%) and "exact" (100%).
6. **Float ties (B05):** explain the only imperfection immediately, so it doesn't undercut the claim. It is a precision tie, not a decompiler error.
7. **Disagreements (B06):** where approximate programs fail (close calls). This motivates why exactness matters.
8. **Explorer (B07):** how anyone can check the result themselves.
9. **Next (B08), Your turn (B09):** short and exact is next; the viewer reasons about float32 vs float64.

**Left out on purpose:**
- Interval values and closed-loop scores, which are in the work report.
- MountainCar agent 1's failure to learn, which is in the friction log.
