"""Hand-placed cube test. Run: python test_quadrants.py (from eval_kit_goal/).
Controller teleports cube above a chosen box-frame point (lifted flag set), drops it, steps to rest.
Cases cycle per seed (box pose/yaw differs per seed). Expected: TL->Pass, other quadrants->Wrong quadrant, outside->Landed outside box."""
import io, contextlib, sys, numpy as np, mujoco
sys.path.insert(0, '.')
import evaluate
CASES = [("TL",(0.03,0.03),"Pass"),("TR",(0.03,-0.03),"Wrong quadrant"),
         ("BL",(-0.03,0.03),"Wrong quadrant"),("BR",(-0.03,-0.03),"Wrong quadrant"),
         ("outside",(0.11,0.0),"Landed outside box")]
n=[0]
def ctrl(model,data):
    i=n[0]; n[0]+=1
    bid=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_BODY,"box")
    cid=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_BODY,"cube0")
    j=model.body_jntadr[cid]; q=model.jnt_qposadr[j]
    lp=np.array([*CASES[i%5][1],0.0])
    w=data.xpos[bid]+data.xmat[bid].reshape(3,3)@lp
    data.qpos[q:q+3]=[w[0],w[1],0.07]
    data.qpos[q+3:q+7]=[1,0,0,0]
    for _ in range(1500): mujoco.mj_step(model,data)
buf=io.StringIO()
with contextlib.redirect_stdout(buf): evaluate.evaluate_controller(ctrl)
rows=[l.split("|")[1:-1] for l in buf.getvalue().splitlines() if l.startswith("| ") and l.split("|")[1].strip().isdigit()]
bad=0
for r in rows:
    s=int(r[0]); name,_,exp=CASES[s%5]; got=r[2].strip() if r[1].strip()=="Fail" else "Pass"
    ok=got==exp; bad+=not ok
    if s<10 or not ok: print(s,name,"expected",exp,"got",got,"OK" if ok else "MISMATCH",r[3].strip())
print(f"{len(rows)-bad}/{len(rows)} labels correct"); sys.exit(1 if bad else 0)
