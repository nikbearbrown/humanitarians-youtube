
import json,numpy as np
from scipy.ndimage import gaussian_filter1d
F0,F1=0,31; SCALE_PX=166.0; CUBE_M=0.0375; Z0=0.434
from pathlib import Path
HERE=Path(__file__).resolve().parent
w=json.load(open(HERE/"tracks.json"))["1"]
A=np.array([c["area"] for c in w],float); cx=np.array([c["cx"] for c in w]); cy=np.array([c["cy"] for c in w])
s=np.sqrt(A); s0=s[F0]; pxm=CUBE_M/SCALE_PX
h=Z0*(1-s0/s)
fr=list(range(F0,F1+1))
hz=gaussian_filter1d(h[F0:F1+1],1.5); hz=hz-hz[0]
pts=[dict(x=float((cx[f]-cx[F0])*pxm),y=float((cy[f]-cy[F0])*pxm),z=float(hz[i])) for i,f in enumerate(fr)]
meta=dict(source_file="week01/tracks.json (object 1 = cube, SAM2 re-track)",frame_range=[F0,F1],scale_px_per_cube=SCALE_PX,cube_size_m=CUBE_M,
 px_to_m=pxm,height_method="h=Z0*(1-s0/s_t), s=sqrt(mask area), s0=sqrt(area at frame %d)=%.1f px"%(F0,s0),Z0_m=Z0,Z0_note="assumption (SKILL.md)",
 smoothing="gaussian sigma=1.5 on z; z relative to frame %d"%F0,xy_convention="x=dx_px, y=dy_px relative to start frame (image axes, same as old files)",
 old_file="trajectory_3d_flat_old.json")
json.dump(dict(meta=meta,points=pts),open(HERE/"trajectory_3d.json","w"),indent=1)
P=np.array([[p["x"],p["y"],p["z"]] for p in pts])*100
print(len(pts),"max|xy| cm",np.hypot(P[:,0],P[:,1]).max(),"max z cm",P[:,2].max(),"end",P[-1])
