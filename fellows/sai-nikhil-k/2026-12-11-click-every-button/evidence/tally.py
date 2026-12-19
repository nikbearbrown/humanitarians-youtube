"""tally.py — count Gavia-test-checklist-2026-12-14.xlsx from its cells.

The workbook's Summary sheet counts with COUNTIF formulas, and openpyxl
cannot evaluate formulas (a file saved without cached values reads as None).
So this reads the Status column of the Checklist sheet itself, and the Result
column of the Automated sheet, and recomputes every figure the reel shows.

usage: python3 tally.py <xlsx>
"""
import collections
import hashlib
import sys

import openpyxl

path = sys.argv[1]
print("file", path.rsplit("/", 1)[-1])
print("sha256", hashlib.sha256(open(path, "rb").read()).hexdigest())
wb = openpyxl.load_workbook(path)

summary = {r[0]: r[2] for r in wb["Summary"].iter_rows(values_only=True) if r[0]}
print("app", summary["App"])
print("date_tested", summary["Date tested"])

rows = [r for r in wb["Checklist"].iter_rows(min_row=2, values_only=True) if r[0] is not None]
status = collections.Counter(r[6] for r in rows)
areas = collections.OrderedDict()
for r in rows:
    areas.setdefault(r[1], collections.Counter())[r[6]] += 1

total = len(rows)
tested = status["Pass"] + status["Partial"] + status["Fail"]
print("features", total)
print("areas", len(areas))
for k in ("Pass", "Partial", "Fail", "Not tested"):
    print("status", k, status[k])
assert sum(status.values()) == total, "a row has a status outside the four"
print("tested", tested, f"{tested / total:.4f}")
print("passed", status["Pass"], f"{status['Pass'] / total:.4f}")
for a, c in areas.items():
    print("area", a, sum(c.values()), dict(c))
for r in rows:
    if r[6] in ("Fail", "Partial", "Not tested"):
        print("row", r[0], r[6], "|", r[1], "|", r[2])

issues = [r for r in wb["Issues"].iter_rows(min_row=2, values_only=True) if r[0] is not None]
print("issues", len(issues))
for r in issues:
    print("issue", r[0], r[1], "|", r[2])

auto = [r for r in wb["Automated"].iter_rows(min_row=2, values_only=True) if r[1]]
print("suites", len(auto), "pass", sum(r[2] == "Pass" for r in auto))
for r in auto:
    print("suite", r[2], "|", r[0], "|", r[1], "|", r[3])
