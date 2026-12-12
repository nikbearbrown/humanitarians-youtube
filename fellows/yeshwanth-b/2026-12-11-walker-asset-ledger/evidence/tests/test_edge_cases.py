"""Edge cases for the asset ledger. argv[1] = asset-gen/tools dir. Paid API calls simulated offline."""
import io, json, os, stat, sys, contextlib, tempfile
from pathlib import Path
TOOLS, BASE = sys.argv[1], sys.argv[2]; sys.path.insert(0, TOOLS)
import asset_gen, ledger
from PIL import Image

def img(args, output, cost):
    Image.new("RGB", (8, 8)).save(output); asset_gen.result_json(True, path=str(output), cost_cents=cost)
asset_gen._generate_grok = asset_gen._generate_gemini = img
asset_gen.create_image_to_model_task = lambda *a, **k: "gen-1"
asset_gen.create_prerigcheck_task = lambda *a: "chk-1"
asset_gen.create_rig_task = lambda *a, **k: "rig-1"
asset_gen.create_retarget_task = lambda *a: "rt-1"
state = {"rigtype": "biped"}
def poll(tid): return {"output": {"rig_type": state["rigtype"]}}
asset_gen.poll_task = poll
asset_gen.download_model = lambda r, out: Path(out).write_bytes(b"glb")
class V:
    def generate(self, **k): return type("R", (), {"url": "http://x"})()
class C:
    video = V()
asset_gen.xai_sdk.Client = lambda: C()
asset_gen.requests.get = lambda url, timeout: type("D", (), {"content": b"mp4", "raise_for_status": lambda s: None})()

def run(*argv):
    asset_gen._ARGS = None; sys.argv = ["asset_gen.py", *argv]
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try: asset_gen.main(); code = 0
        except SystemExit as e: code = e.code
    return code, out.getvalue().strip(), err.getvalue()

def recs(): return [json.loads(l) for l in Path("design/asset-ledger.jsonl").read_text().splitlines()]
ok = 0
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok += cond
    if not cond: sys.exit(1)

os.chdir(tempfile.mkdtemp(dir=BASE))
# 1 stdout contract unchanged: exactly one JSON line with ok/cost_cents/path
c, out, _ = run("image", "--prompt", "crate", "-o", "assets/crate.png")
check("stdout is the same single JSON result", json.loads(out) == {"ok": True, "cost_cents": 2, "path": "assets/crate.png"} and "\n" not in out)
# 2 regenerate same file: cost summed, newest prompt wins
run("image", "--prompt", "crate v2", "-o", "assets/crate.png")
r = ledger.render(recs())
check("regenerated file: one row, 4¢, latest prompt kept", r.count("assets/crate.png") == 1 and "| 4¢ |" in r)
# 3 path spelled differently is the same file
run("image", "--prompt", "crate v3", "-o", "./assets/crate.png")
check("./assets/x and assets/x are one row", ledger.render(recs()).count("crate.png") == 1)
# 4 prompt with pipe and newline does not break the table
run("image", "--model", "gemini", "--prompt", "a | b\nc", "-o", "assets/odd|name.png")
t = ledger.render(recs()).splitlines()
check("pipe in path is escaped, table rows have 8 columns", all(l.replace("\\|", "").count("|") == 9 for l in t if l.startswith("| assets")))
# 5 video, rig, retarget records
c, out, _ = run("video", "--prompt", "walk", "--image", "assets/crate.png", "--duration", "3", "-o", "assets/walk.mp4")
v = recs()[-1]
check("video: xAI, 15¢, duration param, ref", v["provider"] == "xAI" and v["cost_cents"] == 15 and v["params"]["duration"] == 3 and v["refs"] == ["assets/crate.png"])
run("rig", "--image", "assets/crate.png", "-o", "assets/hero.glb")
rg = recs()[-1]
check("rig: Tripo3D, 55¢, model names rig", rg["cost_cents"] == 55 and "animate_rig" in rg["model"])
run("retarget", "--rigged", "assets/hero.glb", "--animation", "preset:biped:walk", "-o", "assets/hero_walk.glb")
rt = recs()[-1]
check("retarget: 10¢, animation param, rigged ref", rt["cost_cents"] == 10 and rt["params"]["animation"] == "preset:biped:walk" and rt["refs"] == ["assets/hero.glb"])
# 6 charged non-biped rig failure recorded, not in table, in total
state["rigtype"] = "quadruped"
c, out, _ = run("rig", "--image", "assets/crate.png", "-o", "assets/dog.glb")
d = recs()[-1]
check("charged failure recorded with error, exit 1", c == 1 and d["ok"] is False and d["cost_cents"] == 30 and "biped" in d["error"])
check("failed-only file not in table", "dog.glb" not in ledger.render(recs()))
# 7 free validation failure is NOT recorded
n = len(recs()); c, out, _ = run("retarget", "--rigged", "assets/none.glb", "--animation", "x", "-o", "assets/x.glb")
check("free failure (missing input) not recorded", c == 1 and len(recs()) == n)
# 8 `ledger` itself is never recorded
n = len(recs()); c, out, _ = run("ledger")
check("ledger command not recorded, exit 0", c == 0 and len(recs()) == n and out.startswith("| Asset"))
# 9 total = sum of every charge
total = sum(x["cost_cents"] for x in recs())
check(f"total spend line = {total}¢ sum of all records", f"Total spend: ${total/100:.2f}" in out or f"Total spend: {total}¢" in out)
# 10 malformed line skipped with warning
with open("design/asset-ledger.jsonl", "a") as f: f.write("{not json\n\n")
c, out, err = run("ledger")
check("malformed line skipped with warning", c == 0 and "not valid JSON" in err and out.startswith("| Asset"))
# 11 ledger unwritable: asset still saved, ok result, warning only
os.chmod("design/asset-ledger.jsonl", stat.S_IRUSR)
c, out, err = run("image", "--prompt", "x", "-o", "assets/ro.png")
os.chmod("design/asset-ledger.jsonl", stat.S_IRUSR | stat.S_IWUSR)
check("unwritable ledger: generation still succeeds, warning printed", c == 0 and json.loads(out)["ok"] and Path("assets/ro.png").exists() and "WARNING" in err)
# 12 no design/ folder yet: created with only the ledger
os.chdir(tempfile.mkdtemp(dir=BASE))
run("image", "--prompt", "x", "-o", "assets/a.png")
check("fresh project: design/ holds only the ledger", sorted(os.listdir("design")) == ["asset-ledger.jsonl"])
# 13 cost display over $1
check("cents format", ledger._cents(5) == "5¢" and ledger._cents(150) == "$1.50")
print(f"\n{ok} checks passed")

# 14 rig timeout after the rig task was submitted: charged 55, model recorded, resume links back
os.chdir(tempfile.mkdtemp(dir=BASE)); Path("assets").mkdir(); Image.new("RGB", (8, 8)).save("assets/h.png")
state["rigtype"] = "biped"; seq = {"i": 0}
def poll_rig_timeout(t):
    seq["i"] += 1
    if t == "rig-1" and seq["i"] == 3: raise TimeoutError("rig timed out")
    return {"output": {"rig_type": "biped"}}
asset_gen.poll_task = poll_rig_timeout
c, out, _ = run("rig", "--image", "assets/h.png", "-o", "assets/h_rig.glb")
check("rig timeout reports 55¢ charged", json.loads(out)["cost_cents"] == 55 and c == 1)
run("resume", "-o", "assets/h_rig.glb")
t = ledger.render(recs())
check("rig timeout + resume: model kept, 55¢ in row and total", "animate_rig" in t and "| 55¢ |" in t and "Total spend: 55¢ across 1 paid call" in t)
# 15 rig timeout during the mesh stage: only the mesh cost (30¢)
os.chdir(tempfile.mkdtemp(dir=BASE)); Path("assets").mkdir(); Image.new("RGB", (8, 8)).save("assets/h.png")
def poll_mesh_timeout(t):
    if t == "gen-1": raise TimeoutError("mesh timed out")
    return {"output": {"rig_type": "biped"}}
asset_gen.poll_task = poll_mesh_timeout
c, out, _ = run("rig", "--image", "assets/h.png", "-o", "assets/h_rig.glb")
check("rig timeout before rig submit reports 30¢", json.loads(out)["cost_cents"] == 30)
print(f"\n{ok} checks passed (with rig-timeout cases)")
