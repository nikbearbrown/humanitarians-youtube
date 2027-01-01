# Verbatim copy of 2026-11-12-goal-extraction-bug/retrack.py; only the two output paths changed to 2027-01-01-goal-provenance-and-named-corner/.

import sys,json,cv2,numpy as np
sys.path.append("/opt/anaconda3/envs/franka/lib/python3.11/site-packages")
from sam2.build_sam import build_sam2_video_predictor
ck="/Users/regata3010/projects/franka-skill/new/runs/phase3/checkpoints/sam2_hiera_tiny.pt"
p=build_sam2_video_predictor("sam2_hiera_t.yaml",ck,device="cpu")
st=p.init_state(video_path="clip_frames")
p.add_new_points_or_box(st,frame_idx=0,obj_id=1,box=np.array([295,405,490,615],np.float32))   # cube in hand
p.add_new_points_or_box(st,frame_idx=0,obj_id=2,box=np.array([385,745,720,1080],np.float32))  # inner floor
out={1:[],2:[]}; masks={}
def props(m):
    y,x=np.where(m)
    if len(x)==0: return dict(cx=None,cy=None,area=0)
    return dict(cx=float(x.mean()),cy=float(y.mean()),area=int(len(x)),x0=int(x.min()),x1=int(x.max()),y0=int(y.min()),y1=int(y.max()))
for f,ids,lg in p.propagate_in_video(st):
    for k,i in enumerate(ids):
        m=(lg[k]>0).cpu().numpy()[0]; d=props(m); d['frame']=f; out[int(i)].append(d)
        masks["m%d_%d"%(i,f)]=np.packbits(m)
json.dump(out,open("2027-01-01-goal-provenance-and-named-corner/tracks_rerun.json","w"))
np.savez_compressed("2027-01-01-goal-provenance-and-named-corner/_masks_rerun.npz",**masks)
print("done")
