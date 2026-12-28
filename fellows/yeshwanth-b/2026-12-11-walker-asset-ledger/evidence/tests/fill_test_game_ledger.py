import io, os, sys, contextlib
from pathlib import Path
sys.path.insert(0, ".claude/skills/asset-gen/tools")   # the PUBLISHED tool
import asset_gen
from PIL import Image
def img(args, output, cost):
    Image.new("RGB", (64, 64), (200, 120, 40)).save(output); asset_gen.result_json(True, path=str(output), cost_cents=cost)
asset_gen._generate_grok = asset_gen._generate_gemini = img
asset_gen.create_image_to_model_task = lambda *a, **k: "gen-1"
calls = {"n": 0}
def poll(t):
    calls["n"] += 1
    if calls["n"] == 1: raise TimeoutError("Tripo3D task gen-1 timed out")
    return {}
asset_gen.poll_task = poll
asset_gen.download_model = lambda r, out: Path(out).write_bytes(b"glb")
def run(*a):
    asset_gen._ARGS = None; sys.argv = ["asset_gen.py", *a]
    with contextlib.redirect_stderr(io.StringIO()):
        try: asset_gen.main()
        except SystemExit: pass
run("image", "--prompt", "wooden crate, flat colors, solid white background", "-o", "assets/img/crate.png")
run("image", "--model", "gemini", "--prompt", "small robot hero, 3/4 view, solid white background", "-o", "assets/img/robot.png")
run("glb", "--image", "assets/img/robot.png", "-o", "assets/glb/robot.glb")
run("resume", "-o", "assets/glb/robot.glb")
run("image", "--prompt", "warehouse background, first draft", "-o", "assets/img/bg_draft.png")
os.remove("assets/img/bg_draft.png")   # draft thrown away
run("image", "--model", "gemini", "--size", "2K", "--aspect-ratio", "16:9", "--prompt", "warehouse background", "-o", "assets/img/bg.png")
