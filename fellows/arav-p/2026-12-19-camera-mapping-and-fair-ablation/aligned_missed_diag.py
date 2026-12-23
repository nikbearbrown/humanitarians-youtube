
import sys, json, numpy as np, mujoco
from pathlib import Path
root=Path('.').resolve()
sys.path.insert(0,str(root/"eval_kit_goal")); sys.path.insert(0,str(root/"2026-12-19-camera-mapping-and-fair-ablation"))
import evaluate as ev, warped_aligned as wa
from scipy.stats import binomtest
A={r['seed']:r for r in json.load(open('2026-12-19-camera-mapping-and-fair-ablation/aligned_200.json'))['rows']}
C={r['seed']:r for r in json.load(open('2026-12-19-camera-mapping-and-fair-ablation/clean_200.json'))['rows']}
b=sum(C[s]['success'] and not A[s]['success'] for s in C); c=sum(A[s]['success'] and not C[s]['success'] for s in C)
print('paired: clean-only pass',b,'aligned-only pass',c,'both',sum(C[s]['success'] and A[s]['success'] for s in C),'McNemar exact p',binomtest(min(b,c),b+c,0.5).pvalue)
missed=[s for s in A if A[s]['label']=='Missed grasp']
out={}
for seed in missed:
    model=mujoco.MjModel.from_xml_path(str(root/"eval_kit_goal/scene.xml")); model.opt.timestep=ev.PHYSICS_PARAMS['timestep']
    for i in range(model.ngeom):
        n=model.geom(i).name
        if "cube" in n or "table" in n or "finger" in n:
            model.geom_friction[i]=ev.PHYSICS_PARAMS['friction']; model.geom_solimp[i,:5]=ev.PHYSICS_PARAMS['solimp']; model.geom_solref[i,:2]=ev.PHYSICS_PARAMS['solref']
    data=mujoco.MjData(model); ev.sample_env(seed,model,data); mujoco.mj_forward(model,data)
    g=model.geom('cube0_geom').id; h=model.body('hand').id; k=[0]; rec=[]
    def cb(m,d):
        k[0]+=1; rec.append((k[0],d.geom_xpos[g][2],d.xpos[h].copy(),d.qpos[7]+d.qpos[8],d.geom_xpos[g][:2].copy()))
    mujoco.set_mjcb_control(cb); wa.make_controller((0.03,0.03))(model,data); mujoco.set_mjcb_control(None)
    t0=1100+1155  # approx: 100 settle +500+500 approach + 52*5 close +200 settle = 1560; find transport start from gripper ctrl
    # transport start = first step after close+settle: 100+1000+260+200 = 1560
    T=1560; hz0=rec[T][2][2]; hxy0=rec[T][2][:2]
    lost=next((i for i in range(T,T+2000) if rec[i][3]<0.01),None)
    if lost is None: out[seed]=dict(lost=None); continue
    dz=rec[lost][2][2]-hz0; dxy=float(np.linalg.norm(rec[lost][2][:2]-hxy0)); cmove=float(np.linalg.norm(rec[lost][4]-rec[T][4]))
    out[seed]=dict(steps_into_transport=lost-T,hand_rise_cm=round(dz*100,2),hand_horiz_cm=round(dxy*100,2),cube_slid_cm=round(cmove*100,2),cube_max_z=round(max(r[1] for r in rec),4))
    print(seed,out[seed],flush=True)
json.dump(dict(paired=dict(clean_only=b,aligned_only=c),missed=out),open('2026-12-19-camera-mapping-and-fair-ablation/aligned_missed_diag.json','w'),indent=1)
