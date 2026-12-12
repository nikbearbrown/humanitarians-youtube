"""Drive asset_gen.main() with the paid API calls simulated offline; check the ledger it writes."""
import io, json, os, sys, types, contextlib, tempfile
from pathlib import Path

TOOLS = sys.argv[1]
sys.path.insert(0, TOOLS)
import asset_gen
from PIL import Image

def simulated_image(args, output, cost):
    Image.new("RGB", (8, 8)).save(output); asset_gen.result_json(True, path=str(output), cost_cents=cost)
asset_gen._generate_grok = simulated_image
asset_gen._generate_gemini = simulated_image
calls = {"poll": 0}
asset_gen.create_image_to_model_task = lambda *a, **k: "task-1"
def poll(task_id):
    calls["poll"] += 1
    if calls["poll"] == 1: raise TimeoutError("timed out")   # first glb times out (charged)
    return {}
asset_gen.poll_task = poll
asset_gen.download_model = lambda result, out: Path(out).write_bytes(b"glb")

def run(*argv):
    asset_gen._ARGS = None
    sys.argv = ["asset_gen.py", *argv]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
        try: asset_gen.main()
        except SystemExit as e: pass
    return buf.getvalue().strip()

os.chdir(tempfile.mkdtemp())
print(run("image", "--prompt", "red car | side view", "-o", "assets/car.png"))
print(run("image", "--model", "gemini", "--size", "2K", "--prompt", "hero", "--image", "assets/car.png", "-o", "assets/hero.png"))
print(run("image", "--model", "gemini", "--size", "8K", "--prompt", "bad", "-o", "assets/bad.png"))  # validation error: no record
print(run("glb", "--image", "assets/hero.png", "-o", "assets/hero.glb"))     # timeout, charged 30
print(run("resume", "-o", "assets/hero.glb"))                                 # completes, 0
print(run("image", "--prompt", "temp ref", "-o", "assets/tmp.png")); os.remove("assets/tmp.png")
print("---- ledger lines")
lines = Path("design/asset-ledger.jsonl").read_text().splitlines()
for l in lines: print(l)
assert len(lines) == 5, len(lines)
print("---- ledger output")
print(run("ledger"))


os.remove("design/asset-ledger.jsonl"); print("---- no ledger:", repr(run("ledger")))
# argv[1] was consumed above; asset_gen.main() reads sys.argv set in run()
print("---- checks")
recs = [json.loads(l) for l in lines]
assert [r["command"] for r in recs] == ["image", "image", "glb", "resume", "image"]
assert recs[2]["ok"] is False and recs[2]["cost_cents"] == 30 and "error" in recs[2]
assert recs[1]["refs"] == ["assets/car.png"] and recs[1]["provider"] == "Google"
print("all checks passed")
