
import sys, json, builtins, io, contextlib
from pathlib import Path
import numpy as np, mujoco
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/"eval_kit_goal")); sys.path.insert(0,str(root/"2026-12-19-camera-mapping-and-fair-ablation"))
import evaluate as ev, warped_aligned as wa
seed=int(sys.argv[1]); mode=sys.argv[2] if len(sys.argv)>2 else "full"
model=mujoco.MjModel.from_xml_path(str(root/"eval_kit_goal/scene.xml"))
model.opt.timestep=ev.PHYSICS_PARAMS['timestep']
for i in range(model.ngeom):
    n=model.geom(i).name
    if "cube" in n or "table" in n or "finger" in n:
        model.geom_friction[i]=ev.PHYSICS_PARAMS['friction']; model.geom_solimp[i,:5]=ev.PHYSICS_PARAMS['solimp']; model.geom_solref[i,:2]=ev.PHYSICS_PARAMS['solref']
data=mujoco.MjData(model); ev.sample_env(seed,model,data); mujoco.mj_forward(model,data)
g=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_GEOM,"cube0_geom"); h=mujoco.mj_name2id(model,mujoco.mjtObj.mjOBJ_BODY,"hand")
log=[]; k=[0]
def cb(m,d):
    k[0]+=1
    if k[0]%100==0: log.append((k[0],round(float(d.geom_xpos[g][2]),4),round(float(d.xpos[h][2]),4),round(float(d.qpos[7]+d.qpos[8]),4),round(float(np.linalg.norm(d.geom_xpos[g][:2]-d.xpos[h][:2])),4), round(float(d.ctrl[7]),0)))
mujoco.set_mjcb_control(cb)
wa.make_controller((0.03,0.03))(model,data)
mujoco.set_mjcb_control(None)
for r in log[:45]: print(r)
