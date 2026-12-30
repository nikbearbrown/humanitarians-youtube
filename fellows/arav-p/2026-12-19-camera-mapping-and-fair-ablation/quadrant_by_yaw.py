
import json, numpy as np
from collections import Counter
bm={int(k):np.array(v) for k,v in json.load(open('2026-12-19-camera-mapping-and-fair-ablation/box_mats.json')).items()}
def upname(M):
    c={"+x_box":M[:,0],"-x_box":-M[:,0],"+y_box":M[:,1],"-y_box":-M[:,1]}
    n=max(c,key=lambda k:c[k][0]); return n,c[n]
out={}
for wk,f in (("w5_100_149","week05/local_clean.json"),("w7_200_249","2026-12-19-camera-mapping-and-fair-ablation/clean_200.json")):
    if f.endswith("clean_200.json"):
        rows=[r for r in json.load(open(f))['rows'] if r['success']]; pts={r['seed']:(r['final_x'],r['final_y']) for r in rows}
    else:
        loc=json.load(open(f)); lab=json.load(open('week05/clean_rows.json')) if False else None
        pts={int(k):(v[0],v[1]) for k,v in loc.items() if abs(v[2]-0.02875)<0.005 and v[0]>0 and v[1]>0 and abs(v[0])<0.06 and abs(v[1])<0.06}
    up=Counter(); q=Counter(); per={}
    for s,(x,y) in pts.items():
        M=bm[s]; n,u=upname(M); r=np.cross(u,[0,0,1.0]); d=M@np.array([x,y,0])
        qq=("top" if d@u>0 else "bottom")+"-"+("right" if d@r>0 else "left"); up[n]+=1; q[qq]+=1
        per[s]=dict(yaw=round(float(np.degrees(np.arctan2(M[1,0],M[0,0]))),1),up=n,quad=qq)
    out[wk]=dict(n=len(pts),image_up=dict(up),image_quadrant=dict(q),per_seed=per)
    print(wk,len(pts),dict(up),dict(q))
json.dump(out,open('2026-12-19-camera-mapping-and-fair-ablation/quadrant_by_yaw.json','w'),indent=1)
print({s:v for s,v in out['w7_200_249']['per_seed'].items() if s in (201,202,203)})
