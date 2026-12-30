"""Film demos: the branch's own code. argv: tools dir, work dir. Provider calls simulated; every one is counted."""
import contextlib, io, json, os, sys, tempfile, threading
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import asset_gen as ag, ledger
from PIL import Image
calls=[]; WORK=sys.argv[2]
buf=io.BytesIO(); Image.new("RGB",(8,8)).save(buf,"JPEG"); JPG=buf.getvalue()
class Img:
    def sample(s,**k): calls.append("grok"); return type("R",(),{"image":JPG})()
class Vid:
    def generate(s,**k): calls.append("video"); return type("R",(),{"url":"x"})()
class X: image=Img(); video=Vid()
ag.xai_sdk.Client=lambda: X()
class Models:
    def generate_content(s,**k):
        calls.append("gemini"); p=type("P",(),{"inline_data":type("I",(),{"data":JPG})()})()
        return type("R",(),{"parts":[p]})()
ag.genai.Client=lambda: type("C",(),{"models":Models()})()
ag.requests.get=lambda *a,**k: type("D",(),{"content":b"m","raise_for_status":lambda s:None})()
def task(n):
    def f(*a,**k): calls.append(n); return n
    return f
ag.create_image_to_model_task=task("mesh"); ag.create_prerigcheck_task=task("chk")
ag.create_rig_task=task("rig"); ag.create_retarget_task=task("rt")
timeout=[False]
def poll(t):
    if timeout[0]: raise TimeoutError("slow")
    return {"output":{"rig_type":"biped"}}
ag.poll_task=poll; ag.download_model=lambda r,o: Path(o).write_bytes(b"g")
L=Path("design/asset-ledger.jsonl")
def fresh(spent=None,budget=None):
    os.chdir(tempfile.mkdtemp(dir=WORK)); calls.clear(); timeout[0]=False
    Image.new("RGB",(8,8)).save("ref.png")
    if spent is not None: ledger.append({"command":"image","ok":True,"path":"ref.png","cost_cents":spent})
    os.environ.pop("ASSET_GEN_BUDGET_CENTS",None)
    if budget is not None: os.environ["ASSET_GEN_BUDGET_CENTS"]=str(budget)
def run(*a):
    ag._ARGS=None; sys.argv=["asset_gen.py",*a]; o,e=io.StringIO(),io.StringIO(); c=0
    with contextlib.redirect_stdout(o),contextlib.redirect_stderr(e):
        try: ag.main()
        except SystemExit as x: c=x.code or 0
    return c,o.getvalue().strip().replace("\\u00a2","¢"),e.getvalue()
import tripo3d
def show(*a):
    c,o,_=run(*a); print("$ python3 asset_gen.py "+" ".join(a)); print(o.replace("\\u00b7","·")); print()
    return o
def poll_script(**ev):
    def p(t):
        x=ev.pop(t,None)
        if isinstance(x,Exception): raise x
        return {"output":{"rig_type":"biped"}}
    ag.poll_task=p
RIG=("rig","--image","ref.png","-o","knight.glb"); RES=("resume","-o","knight.glb")
print("== refusal: 195 cents recorded, budget 200"); fresh(195,200)
show("image","--model","gemini","--prompt","crate","-o","crate.png"); print("provider calls:",len(calls)); show("ledger")
print("== rig pauses halfway, then resumes, then resumes again"); fresh(None,200)
poll_script(mesh=TimeoutError("paused")); show(*RIG); poll_script(); show(*RES); show(*RES); show("ledger")
print(L.read_text())
