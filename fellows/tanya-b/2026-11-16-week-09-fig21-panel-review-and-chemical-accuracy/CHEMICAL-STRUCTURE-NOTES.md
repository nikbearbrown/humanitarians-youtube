# Putting a correct chemical compound into an Illustrae figure

## The problem
Illustrae draws molecules as generic ball clusters. It cannot be trusted to draw a real
structure (irinotecan, SN-38, SN-38G, the glucuronide group) accurately, so a figure that
shows a "molecule" risks showing the wrong one.

## Options I looked at
⟪TODO⟫ keep only the ones you actually looked at, and add your findings.
- [ ] Take the real 2D structure from **PubChem** (irinotecan, SN-38, SN-38 glucuronide)
      and place it onto the Illustrae panel as an overlay.
- [ ] Draw the structure in a chemistry editor (**ChemDraw**, **ChemSketch**, **MarvinSketch**)
      and import it.
- [ ] Render it from SMILES with **RDKit** (free, code) for an exact, reproducible image.
- [ ] Keep molecules symbolic (a labelled shape) and say so in the storyboard, the way
      Figure 20 used a generic hexagon for camptothecin.

## Decision
⟪TODO⟫
