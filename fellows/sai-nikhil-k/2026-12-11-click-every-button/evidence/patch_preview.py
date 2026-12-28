"""patch_preview.py — make Gavia 0.7.0's browser preview show REAL results.

Gavia's browser preview (desktop/src/dev/browserPreview.ts) stands in for the
Rust core so the interface runs in a plain browser, and it makes results up.
For this reel every screen must show what Gavia's real core returns, so this
rewrites, in a scratch copy only (never ~/Documents/gavia):

  detect        -> the DetectionResult JSON Gavia's own Service returned for
                   that model + file (evidence/wire_json.out), fresh id
  detect_calls  -> the CallResult JSON for that recording, fresh id
  models        -> the two models the app ships (the preview's made-up custom
                   "loon_retrained" entry is dropped)
  model         -> globalThis.__GAVIA_MODEL__ (the capture picks the model)
  dataDir       -> ~/Library/Gavia, the app's real default in 0.7.0
  version 'dev' -> 0.7.0 (package.json)

A file with no real result fails loudly instead of falling back to made-up
boxes. Nothing else in the interface is touched.
usage: python3 patch_preview.py <desktop dir>
"""
import json
import re
import sys
from pathlib import Path

d = Path(sys.argv[1])
p = d / "src/dev/browserPreview.ts"
src = p.read_text()
version = json.loads((d / "package.json").read_text())["version"]
n = 0


def sub(pat, rep, s, count=1):
    global n
    s2, k = re.subn(pat, rep, s, count=count, flags=re.S)
    assert k == count, (pat, k)
    n += k
    return s2


WIRE = "(globalThis as any).__GAVIA_WIRE__"
# detect: return the real wire result for (model, file).
src = sub(
    r"(case 'detect': \{\n.*?const model = chosenModel\(\)\n)",
    r"\1      const real = " + WIRE + r"?.[`${model.id}:${meta.fileName}`]\n"
    r"      if (!real) throw new ApiError('INTERNAL_ERROR', `no real result for ${model.id}:${meta.fileName}`, 0)\n"
    r"      return { ...real, id } as T\n",
    src,
)
# detect_calls: return the real wire result for the recording.
src = sub(
    r"(case 'detect_calls': \{\n\s*const \{ meta, bytes \} = unframe<DetectMeta>\(body\(args\)\)\n)",
    r"\1      const real = " + WIRE + r"?.[`calls:${meta.fileName}`]\n"
    r"      if (!real) throw new ApiError('INTERNAL_ERROR', `no real result for calls:${meta.fileName}`, 0)\n"
    r"      void bytes\n"
    r"      return { ...real, id: crypto.randomUUID().replace(/-/g, '') } as T\n",
    src,
)
# The app ships two models; drop the preview's made-up custom one.
src = sub(r"(/\*\* What each preview model calls its boxes\. \*/)", r"PREVIEW_MODELS.splice(2)\n\n\1", src)
# Saved results look their subject up by the real model name.
src = sub(r"\(model\) => `\$\{model\.name\} \(browser preview\)` === modelName", "(model) => model.name === modelName", src)
src = sub(r"model: 'loon_v1',", "model: (globalThis as any).__GAVIA_MODEL__ ?? 'loon_v1',", src)
src = sub(r"dataDir: '~/Library/Application Support/Gavia',", "dataDir: '~/Library/Gavia',", src)
src = sub(r"defaultDataDir: '~/Library/Application Support/Gavia',", "defaultDataDir: '~/Library/Gavia',", src)
src = sub(r"modelsDir: '~/Library/Application Support/Gavia/models',", "modelsDir: '~/Library/Gavia/models',", src)
src = sub(r"version: 'dev',\n\}", f"version: '{version}',\n}}", src)
p.write_text(src)
print(f"{d}: {n} substitutions, version {version}")
