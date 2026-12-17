"""Rig job times out after the rig task is submitted, then is resumed. argv[1] = tools dir."""
import io, sys, os, tempfile, contextlib
from pathlib import Path
sys.path.insert(0, sys.argv[1]); os.chdir(tempfile.mkdtemp())
import asset_gen, ledger
from PIL import Image
Path("assets").mkdir(); Image.new("RGB", (8, 8)).save("assets/hero.png")
asset_gen.create_image_to_model_task = lambda *a, **k: "gen-1"
asset_gen.create_prerigcheck_task = lambda *a: "chk-1"
asset_gen.create_rig_task = lambda *a, **k: "rig-1"
n = {"i": 0}
def poll(t):
    n["i"] += 1
    if t == "rig-1" and n["i"] == 3: raise TimeoutError("rig timed out")
    return {"output": {"rig_type": "biped"}}
asset_gen.poll_task = poll
asset_gen.download_model = lambda r, out: Path(out).write_bytes(b"glb")
def run(*a):
    asset_gen._ARGS = None; sys.argv = ["asset_gen.py", *a]
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        try: asset_gen.main()
        except SystemExit: pass
    print(out.getvalue().strip())
run("rig", "--image", "assets/hero.png", "-o", "assets/hero_rig.glb")
run("resume", "-o", "assets/hero_rig.glb")
print(ledger.render(ledger.read(ledger.LEDGER_PATH)))
