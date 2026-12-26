
import sys, json, numpy as np, mujoco
sys.path.insert(0,'eval_kit_goal'); import evaluate as ev
m=mujoco.MjModel.from_xml_path('eval_kit_goal/scene.xml'); out={}
for s in list(range(100,150))+list(range(200,250)):
    d=mujoco.MjData(m); ev.sample_env(s,m,d); mujoco.mj_forward(m,d); b=m.body('box').id; bm=d.xmat[b].reshape(3,3)
    out[s]=bm.tolist()
json.dump(out,open('2026-12-19-camera-mapping-and-fair-ablation/box_mats.json','w'))
