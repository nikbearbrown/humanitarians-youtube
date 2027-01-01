# Verbatim copy of 2026-11-12-goal-extraction-bug/analyze.py; only input/output paths changed to 2027-01-01-goal-provenance-and-named-corner/.

import json,numpy as np,cv2
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
t=json.load(open("2027-01-01-goal-provenance-and-named-corner/tracks_rerun.json")); M=np.load("2027-01-01-goal-provenance-and-named-corner/_masks_rerun.npz")
C=t["1"];B=t["2"]; n=80
cx=np.array([c["cx"] for c in C]);cy=np.array([c["cy"] for c in C]);ca=np.array([c["area"] for c in C])
bx=np.array([b["cx"] for b in B]);by=np.array([b["cy"] for b in B]);ba=np.array([b["area"] for b in B])
sp=np.r_[0,np.hypot(np.diff(cx),np.diff(cy))]
# release = first frame where cube stays within 4px/frame for 3 frames AND inside box-floor frame-0 bbox
bb=B[0]; inside=(cx>bb["x0"])&(cx<bb["x1"])&(cy>bb["y0"])&(cy<bb["y1"])
rel=next(f for f in range(n-3) if inside[f:f+3].all() and (sp[f:f+3]<4).all())
print("release",rel,"speeds",np.round(sp,1).tolist())
fig,ax=plt.subplots(3,1,figsize=(10,10),sharex=True)
ax[0].plot(cx,label="cube x");ax[0].plot(bx,label="box x");ax[0].plot(cy,label="cube y");ax[0].plot(by,label="box y")
for a in ax: a.axvline(rel,color="r",ls="--"); a.axvline(44,color="k",ls=":")
ax[0].legend();ax[0].set_ylabel("px")
ax[1].plot(ca,label="cube area");ax[1].plot(ba,label="box floor area");ax[1].legend();ax[1].set_ylabel("mask px")
ax[2].plot(sp);ax[2].set_ylabel("cube speed px/frame");ax[2].set_xlabel("frame")
ax[0].set_title("red dashed = release frame (%d), black dotted = frame used by old goal code (44)"%rel)
plt.savefig("2027-01-01-goal-provenance-and-named-corner/track_plot_rerun.png",dpi=100)
def mk(k,f):
    return np.unpackbits(M["m%d_%d"%(k,f)])[:1920*1080].reshape(1920,1080).astype(bool)
for name,f in [("before_release",max(rel-3,0)),("release",rel),("last",79)]:
    im=cv2.imread("clip_frames/%05d.jpg"%f)
    for k,col in [(1,(0,0,255)),(2,(0,255,0))]:
        m=mk(k,f); im[m]=(im[m]*0.5+np.array(col)*0.5).astype(np.uint8)
    cv2.circle(im,(int(cx[f]),int(cy[f])),10,(255,0,0),-1);cv2.circle(im,(int(bx[f]),int(by[f])),10,(0,255,255),-1)
    cv2.putText(im,"f%d cube red/blue dot, box green/yellow dot"%f,(20,60),0,1.2,(255,255,255),3)
    cv2.imwrite("2027-01-01-goal-provenance-and-named-corner/frame_%s_f%d_rerun.jpg"%(name,f),im[300:1400])
s=3.75/166
cw=np.array([c["x1"]-c["x0"] for c in C]);ch=np.array([c["y1"]-c["y0"] for c in C])
print("cube bbox w,h at 0,44,79",[(int(cw[f]),int(ch[f])) for f in (0,44,79)])
print("box floor bbox f0",bb["x1"]-bb["x0"],bb["y1"]-bb["y0"],"=cm",(bb["x1"]-bb["x0"])*s,(bb["y1"]-bb["y0"])*s,"f79",B[79]["x1"]-B[79]["x0"],B[79]["y1"]-B[79]["y0"])
for nm,f,bf in [("last, box f79",79,79),("last, box f0",79,0),("release, box f0",rel,0),("f44, box f44",44,44),("f44, box f0",44,0)]:
    print(nm,"cube",round(cx[f]),round(cy[f]),"box",round(bx[bf]),round(by[bf]),"offset cm",round((cx[f]-bx[bf])*s,2),round((cy[f]-by[bf])*s,2))
print("median last10 cube",np.median(cx[70:]),np.median(cy[70:]))
