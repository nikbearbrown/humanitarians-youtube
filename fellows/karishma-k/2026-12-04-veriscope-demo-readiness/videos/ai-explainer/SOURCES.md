# Source notes

Project source:

- `instagram-authenticity-tool/models/EXTERNAL_VALIDATION.md`

Conceptual claims used in the explainer:

- A decision threshold converts a continuous model score into a binary action.
- Raising or lowering the threshold changes the balance between false positives and false negatives, and therefore precision and recall.
- Threshold choice should be based on representative labeled validation data and the operational costs of different errors.

## Claims requiring care

- VeriScope’s 99.9% precision and 34.8% recall refer only to the documented external benchmark at the 0.50 cutoff.
- The benchmark does not establish live Instagram performance.
