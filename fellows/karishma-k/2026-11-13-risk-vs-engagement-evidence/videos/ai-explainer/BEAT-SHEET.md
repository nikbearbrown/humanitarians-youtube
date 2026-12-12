# Beat Sheet — Data Leakage

| Beat | Scene | Visual |
|---|---|---|
| B00 | Brilliant for the wrong reason | Test information flowing backward |
| B01 | Three dataset roles | Train, validation, test |
| B02 | Direct leakage | Answer-derived feature enters model |
| B03 | Duplicate leakage | Same record on both sides |
| B04 | Shared-source leakage | Related records cross the split |
| B05 | Preprocessing leakage | Full-dataset fitting contaminates training |
| B06 | Prevention | Split, group, deduplicate, pipeline |
| B07 | External validation | New source and population |
| B08 | Human provenance check | Code detects; researchers document |
| B09 | Close | Was the test data truly unseen? |
