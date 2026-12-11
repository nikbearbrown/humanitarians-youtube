# SOURCES — "The Loop That Gathers Evidence"

## Reads

```
cd projects/Mycroft-Finance-Investigator
wc -l mycroft_finance_investigator/agent.py     # 210
```

Tool registry, from `InvestigationAgent.__init__`:

```
self.tools = {
    "scan_material_variances": self._scan_material_variances,
    "analyze_category":        self._analyze_category,
    "inspect_driver_records":  self._inspect_driver_records,
}
```

Return value, from the end of the run method:

```
"status": "COMPLETED_PENDING_HUMAN_REVIEW",
"agent": {
    "name":   "monthly-performance-investigator",
    "policy": "local-evidence-driven-v0.1",
```

## Code shown on screen

`mycroft_finance_investigator/agent.py`, the `while state.pending:` loop, verbatim, including
the budget check and the full trace append.
