"""patch_preview.py — make each version's browser preview show a REAL detection.

Gavia's browser preview (desktop/src/dev/browserPreview.ts) stands in for the
Rust core and makes detections up. For the evolution reel every screenshot must
show the boxes Gavia's real core reports for the photo, so this rewrites, in a
scratch copy only:
  detections     -> globalThis.__GAVIA_REAL__[fileName].detections  (else the made-up sample)
  processingTime, imageWidth, imageHeight, modelName -> the real run's values
  version 'dev'  -> the release's own version (shown in Settings)
The capture script fills globalThis.__GAVIA_REAL__ from detect_one_<v>.out
(Gavia's own Rust Detector on the same photo, at that release's tag).
Nothing else in the interface is touched. usage: python3 patch_preview.py <desktop dir>
"""
import json, re, sys
from pathlib import Path

d = Path(sys.argv[1])
p = d / "src/dev/browserPreview.ts"
src = p.read_text()
version = json.loads((d / "package.json").read_text())["version"]
R = "(globalThis as any).__GAVIA_REAL__?.[meta.fileName ?? '']"
n = 0
def sub(pat, rep, s, count=1):
    global n
    s2, k = re.subn(pat, rep, s, count=count, flags=re.S)
    assert k == count, (pat, k)
    n += k
    return s2
src = sub(r"detections: (sampleDetections\([^\n]*\)),", rf"detections: {R}?.detections ?? \1,", src)
src = sub(r"(case 'detect': \{.*?)processingTime: 0\.35,", rf"\1processingTime: {R}?.processingTime ?? 0.35,", src)
src = sub(r"imageWidth: 4000,", rf"imageWidth: {R}?.imageWidth ?? 4000,", src)
src = sub(r"imageHeight: 3000,", rf"imageHeight: {R}?.imageHeight ?? 3000,", src)
src = sub(r"modelName: ('Loonet 1\.0 \(browser preview\)'|`\$\{model\.name\} \(browser preview\)`),",
          rf"modelName: {R}?.modelName ?? \1,", src)
src = sub(r"version: 'dev',", f"version: '{version}',", src)
p.write_text(src)
print(f"{d}: {n} substitutions, version {version}")
