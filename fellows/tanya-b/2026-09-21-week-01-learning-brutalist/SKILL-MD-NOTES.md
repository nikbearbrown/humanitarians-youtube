# What a SKILL.md file is (study notes)

A **skill** is a packaged set of instructions Claude follows for one kind of job. In
brutalist.art every skill lives in `skills/make/<skill-name>/SKILL.md`. The project's
`CLAUDE.md` says to read the whole SKILL.md before building: it is doctrine, not a README.

## Anatomy of a SKILL.md
1. **Front matter** (between `---` lines): `name` and a `description` that says when
   the skill should be used (its trigger words).
2. **Doctrine**: the fixed structure of the film the skill makes. Example from
   `ai-explainer`: beat 1 is the Claude composer greeting, beat 2 the "hesitant writer"
   overview, then the explainer middle, then "Your Turn", then the outro.
3. **Gates**: steps that must pass before the next one runs (for example a pedagogy
   review before narration audio is generated).
4. **Laws**: rules that apply to every film of that skill.

## Skill tiers (`skills/TIERS.md`)
| Tier | Skills | Who |
|---|---|---|
| Fellow (free) | `fellows`, `ai-explainer`, `hai`, `your-turn`, `duration-planner` (+ `nopunt` reference) | anyone new |
| Advanced | `deep-explainer`, `cli-explainer`, `tldr`, `show-tell`, `lecture`, `nbb`, … | Professor Bear's sign-off |
| Paid | `explainer` (AI stills/video) | explicit spend approval per step |

The fellow tier is deliberately capped at five builders so a new person is not lost
among variants.

## Skills I opened
⟪TODO⟫ keep only the ones you actually opened, e.g. `ai-explainer`, `fellows`, `hai`,
`duration-planner`, `show-tell`, `medhavy-walkthrough`.
