# SOURCES — hai-who-grades-the-grader

**1. The generated test statements, behind B05 and B06**
`matcher_eval.py` builds each statement family from the repository's own definition list:
correct answers as a full identifier, as a dotted tail, in prose, in a case variant, and as
a correct description that never uses the name; wrong answers as the identifier of a
same-named definition elsewhere, and of one already present in the evidence. Nothing is
hand-written, so no wording was chosen to flatter a result. 1,149 withheld definitions.

**2. The acceptance table, shown in B06**
Acceptance rate per family at each matching tier, including the `unrelated` control that
shows the matcher is not accepting indiscriminately.

**3. The ambiguity counts, shown in B07**
A census over all 4,815 definitions in the five repositories, then restricted to the items
actually withheld in the task sets. The `__init__` count is from that census.

**4. The agreement figure, B08**
From Part 4: the model's results scored at the strict and loose tiers, identical to three
decimals in every repository and both conditions, once responses were constrained to exact
identifiers.

## Where this sits in the project

Part 3 of Known Unknowns, written up in `PART_3_RESULTS.md`, merged 30 November 2026, with
the confirming measurement in Part 4. The repository is private to the Nenyax organisation,
so the figures are repeated on screen.
