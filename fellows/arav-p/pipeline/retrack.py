
import sys,os,json,cv2,numpy as np
from pathlib import Path
HERE=Path(__file__).resolve().parent
# usage: SAM2_CHECKPOINT=/path/to/sam2_hiera_tiny.pt python pipeline/retrack.py [clip_frames_dir]
# clip_frames = source frames 35-114 of the YouTube clip (not included; see README)
from sam2.build_sam import build_sam2_video_predictor
ck=os.environ.get("SAM2_CHECKPOINT", str(HERE/"checkpoints"/"sam2_hiera_tiny.pt"))
p=build_sam2_video_predictor("sam2_hiera_t.yaml",ck,device="cpu")
st=p.init_state(video_path=sys.argv[1] if len(sys.argv)>1 else str(HERE/"clip_frames"))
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
json.dump(out,open(HERE/"tracks.json","w"))
np.savez_compressed(HERE/"_masks.npz",**masks)
print("done")
