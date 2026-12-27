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
n=[0]
def check(name,cond,info=""):
    print(("PASS " if cond else "FAIL ")+name,"" if cond else info); n[0]+=1
    if not cond: sys.exit(1)
G=("image","--model","gemini","--prompt","p","-o","out/a.png")
def refused(cmd,spent,budget,cost):
    fresh(spent,budget)
    if cmd[0]=="retarget": Path("r.glb").write_bytes(b""); Path("r.glb.tripo.json").write_text('{"kind":"rig","animate_rig_task_id":"z"}')
    before=L.read_bytes(); c,o,_=run(*cmd); d=json.loads(o)
    want=f"Budget: this call costs {cost}¢; {spent}¢ of {budget}¢ spent, {budget-spent}¢ left. Ask the user to raise ASSET_GEN_BUDGET_CENTS."
    return c==1 and d=={"ok":False,"cost_cents":0,"error":want} and not calls and L.read_bytes()==before and not Path("out").exists(),(c,o,calls)
def allowed(cmd,spent,budget,cost):
    fresh(spent,budget)
    if cmd[0]=="retarget": Path("r.glb").write_bytes(b""); Path("r.glb.tripo.json").write_text('{"kind":"rig","animate_rig_task_id":"z"}')
    c,o,_=run(*cmd); return c==0 and json.loads(o)["cost_cents"]==cost and ledger.spent(ledger.read())==(spent or 0)+cost,(c,o)
cmds=[(("image","--prompt","p","-o","out/a.png"),2),(G,7),((*G,"--size","4K"),15),
 (("video","--prompt","p","--image","ref.png","--duration","4","-o","out/a.mp4"),20),
 (("glb","--image","ref.png","-o","out/a.glb"),30),(("glb","--quality","hd","--image","ref.png","-o","out/a.glb"),60),
 (("rig","--image","ref.png","-o","out/a.glb"),55),(("rig","--quality","hd","--image","ref.png","-o","out/a.glb"),85),
 (("retarget","--rigged","r.glb","--animation","preset:biped:walk","-o","out/a.glb"),10)]
for c,cost in cmds:
    nm=" ".join([c[0]]+[x for x in c if x in("gemini","4K","hd")])+f" {cost}¢"
    check(nm+": no budget, unchanged",*allowed(c,500,None,cost)); check(nm+": exactly at the limit allowed",*allowed(c,100,100+cost,cost))
    check(nm+": 1¢ over refused, no provider call, no ledger line, no folder",*refused(c,100,99+cost,cost))
check("no ledger yet: allowed",*allowed(G,None,7,7))
fresh(None,6); c,o,_=run(*G); check("no ledger yet: over is refused, ledger not created",c==1 and "0¢ of 6¢" in o and not calls and not L.exists(),o)
fresh(None,0); c,o,_=run(*G); check("budget 0 refuses every paid call",c==1 and not calls,o)
fresh(300,200); c,o,_=run(*G); check("already over: 0¢ left, not negative",c==1 and "300¢ of 200¢ spent, 0¢ left" in o,o)
check("blank value means no budget",*allowed(G,500," ",7))
for bad in ("abc","-5","2.50","$2"):
    fresh(5,bad); c,o,_=run(*G); check(f"invalid {bad!r}: clear error, no call",c==1 and "whole number of cents" in o and not calls and len(ledger.read())==1,o)
    c,o,e=run("ledger"); check(f"invalid {bad!r}: ledger still prints, warns",c==0 and "Total spend: 5¢" in o and "Budget:" not in o and "WARNING" in e,o+e)
fresh(5,200); L.write_bytes(b"\xff\xfe\n"); c,o,_=run(*G); check("unreadable ledger: refused, no call",c==1 and "Budget check failed" in o and not calls,o)
fresh(None,30); timeout[0]=True; run("glb","--image","ref.png","-o","out/a.glb"); timeout[0]=False
c,o,_=run("resume","-o","out/a.glb"); check("resume with nothing left is allowed",c==0 and json.loads(o)["ok"] and ledger.spent(ledger.read())==30,o)
fresh(51,200); c,o,_=run("ledger"); check("ledger budget line",o.splitlines()[-1]=="Budget: 200¢ · spent 51¢ · left 149¢",o)
fresh(51); c,o,_=run("ledger"); check("ledger without budget: no line","Budget" not in o,o)
fresh(95,100); b=threading.Barrier(4); res=[]
def go():
    try: ag._check_budget(2); ok=True
    except SystemExit: ok=False
    b.wait(); res.append(ok)
    if ok: ledger.append({"command":"image","cost_cents":2,"ok":True})
with contextlib.redirect_stdout(io.StringIO()):
    ts=[threading.Thread(target=go) for _ in range(4)]; [t.start() for t in ts]; [t.join() for t in ts]
s=ledger.spent(ledger.read()); check(f"4 parallel 2¢ calls: {s}¢ of 100¢, overshoot within in-flight price; next refused",s==103 and s-100<=8,s)
c,o,_=run("image","--prompt","p","-o","out/a.png"); check("call after overshoot is refused",c==1 and not calls,o)
print(n[0],"checks passed")
