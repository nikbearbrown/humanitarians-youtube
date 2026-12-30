"""Issue #5 cases. argv: tools dir, work dir. Provider calls simulated; every one is counted."""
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
import tripo3d, subprocess, signal, time
real_poll=tripo3d.poll_task
n=[0]
def check(name,cond,info=""):
    print(("PASS " if cond else "FAIL ")+name,"" if cond else info); n[0]+=1
    if not cond: sys.exit(1)
R_=("rig","--image","ref.png","-o","out/a.glb"); M=("glb","--image","ref.png","-o","out/a.glb"); RES=("resume","-o","out/a.glb")
def total(): return ledger.spent(ledger.read()) if L.exists() else 0
def script(**ev):
    """ev: task -> exception or result, applied once"""
    def p(t):
        x=ev.pop(t,None)
        if isinstance(x,Exception): raise x
        return x or {"output":{"rig_type":"biped"}}
    ag.poll_task=p
def dl(fail):
    s=[fail]
    def f(r,o):
        if s[0]: s[0]-=1; raise IOError("dl broke")
        Path(o).write_bytes(b"g")
    ag.download_model=f
TO=lambda:TimeoutError("slow"); TF=lambda t:tripo3d.TaskFailed(t,"failed")
def go(cmd,exp): 
    c,o,_=run(*cmd); d=json.loads(o); check(f"   {cmd[0]} reports {exp}¢, total {total()}¢",d["cost_cents"]==exp,o); return d
print("rig times out in mesh"); fresh(); dl(0); script(mesh=TO()); go(R_,30); go(RES,25); check("total 55",total()==55); go(RES,0); check("no double charge",total()==55 and calls.count("rig")==1)
print("rig times out in prerigcheck"); fresh(); script(chk=TO()); go(R_,30); go(RES,25); check("total 55",total()==55)
print("rig times out in rig, then resume times out"); fresh(); script(rig=TO()); go(R_,55); script(rig=TO()); go(RES,0); go(RES,0); check("total 55",total()==55)
print("resume times out in newly started rig"); fresh(); script(mesh=TO()); go(R_,30); script(rig=TO()); go(RES,25); go(RES,0); check("total 55",total()==55)
print("rig task fails: mesh only"); fresh(); script(rig=TF("rig")); d=go(R_,30); check("no resume hint","Resume" not in d["error"]); script(rig=TF("rig")); go(RES,0)
print("mesh task fails: refunded"); fresh(); script(mesh=TF("mesh")); go(M,0); check("nothing in ledger",not L.exists())
print("rig HTTP error while polling rig"); fresh(); script(rig=IOError("502")); d=go(R_,55); check("resume hint","do not resubmit" in d["error"]); go(RES,0)
print("not biped after resume"); fresh(); script(mesh=TO(),chk={"output":{"rig_type":"quad"}}); go(R_,30); go(RES,0)
print("not biped direct"); fresh(); script(chk={"output":{"rig_type":"quad"}}); go(R_,30)
print("rig submit rejected"); fresh(); script(); old=ag.create_rig_task
def bad(*a,**k): raise RuntimeError("no credit")
ag.create_rig_task=bad; go(R_,30); ag.create_rig_task=old; go(RES,25); check("total 55",total()==55)
print("glb download fails"); fresh(); script(); dl(1); go(M,30); go(RES,0); check("total 30",total()==30)
print("hd rig"); fresh(); script(mesh=TO()); go((*R_,"--quality","hd"),60); go(RES,25); check("total 85",total()==85)
print("upload fails: free, sidecar of the finished job kept"); fresh(); script(); dl(0); go(M,30); sc=Path("out/a.glb.tripo.json").read_text(); old=ag.create_image_to_model_task; ag.create_image_to_model_task=bad; go(M,0); ag.create_image_to_model_task=old; check("sidecar intact",Path("out/a.glb.tripo.json").read_text()==sc)
print("retarget"); fresh(); script(); go(R_,55)
RT=("retarget","--rigged","out/a.glb","--animation","preset:biped:walk","-o","out/w.glb"); script(rt=TO()); go(RT,10); go(("resume","-o","out/w.glb"),0); script(rt=TF("rt")); go((*RT[:-1],"out/x.glb"),0); check("total 65",total()==65)
print("older sidecars"); 
for stage,ids,exp in (("image_to_model",{},25),("animate_rig",{"prerigcheck_task_id":"chk","animate_rig_task_id":"rig"},0)):
    fresh(); script(); Path("out").mkdir(); Path("out/a.glb.tripo.json").write_text(json.dumps({"kind":"rig","preset":"default","status":"pending","stage":stage,"image_to_model_task_id":"mesh",**ids})); go(RES,exp)
print("process killed mid-job"); fresh(); 
code=f"""import sys,time; sys.path.insert(0,{sys.path[0]!r}); import asset_gen as ag
ag.create_image_to_model_task=lambda *a,**k:'mesh'
def p(t): print('POLL',file=sys.stderr,flush=True); time.sleep(60)
ag.poll_task=p; sys.argv=['x','rig','--image','ref.png','-o','out/a.glb']; ag.main()"""
pr=subprocess.Popen([sys.executable,"-c",code],stderr=subprocess.PIPE,text=True)
while "POLL" not in pr.stderr.readline(): pass
pr.kill(); pr.wait(); check("nothing recorded at the kill",not L.exists()); script(); go(RES,55)
r=ledger.read()[-1]; check("provenance recovered",r["refs"]==["ref.png"] and "animate_rig" in r["model"]); check("table shows model","animate_rig" in ledger.render(ledger.read()))
print("poll statuses"); tripo3d._headers=lambda:{}
for st,exc in [(s,tripo3d.TaskFailed) for s in("failed","cancelled","banned","expired")]+[("unknown",RuntimeError)]:
    tripo3d.requests=type("Q",(),{"get":staticmethod(lambda *a,**k:type("D",(),{"raise_for_status":lambda s:None,"json":lambda s:{"data":{"status":st}}})())})
    try: real_poll("t",timeout=2,interval=0); e=None
    except Exception as x: e=x
    check(f"   {st}",type(e) is exc,repr(e))
print("images and video"); I=("image","--prompt","p","-o","out/a.png")
fresh(); good=JPG; JPG=b"junk"; go(I,2); go(G if "G" in globals() else ("image","--model","gemini","--prompt","p","-o","out/a.png"),7); JPG=good
def boom(s,**k): raise RuntimeError("401")
o1,o2=Img.sample,Models.generate_content; Img.sample=Models.generate_content=boom; go(I,0); go(("image","--model","gemini","--prompt","p","-o","out/a.png"),0); Img.sample,Models.generate_content=o1,o2
V=("video","--prompt","p","--image","ref.png","--duration","4","-o","out/a.mp4")
og=ag.requests.get
def nd(*a,**k): raise IOError("reset")
ag.requests.get=nd; d=go(V,20); check("paid video URL given","download it from x" in d["error"]); ag.requests.get=og
ov=Vid.generate
def vt(s,**k): raise TimeoutError("poll")
Vid.generate=vt; go(V,20); Vid.generate=boom; go(V,0); Vid.generate=ov; go(V,20)
print(n[0],"checks passed")
