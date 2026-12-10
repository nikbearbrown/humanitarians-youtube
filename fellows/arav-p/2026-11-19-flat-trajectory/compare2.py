
import json,numpy as np
t=json.load(open("trajectory_3d.json")); P=np.array([[p["x"],p["y"]] for p in t])*100  # cm
w=json.load(open("week01/tracks.json"))["1"]; s=3.75/166
cx=np.array([c["cx"] for c in w]);cy=np.array([c["cy"] for c in w])
best=None
for a in range(0,70):
  for b in range(a+8,80):
    idx=np.linspace(a,b,len(P));X=np.interp(idx,range(80),cx);Y=np.interp(idx,range(80),cy)
    Q=np.c_[X-X[0],Y-Y[0]]*s
    d=np.hypot(*(Q-P).T).max()
    if best is None or d<best[0]: best=(round(d,2),a,b)
print("best-window max diff cm",best)
Q=np.c_[cx-cx[0],cy-cy[0]]*s
print("peak displacement cm: json",np.hypot(*P.T).max()," week1",np.hypot(*Q.T).max())
print("json z max cm 0.0 ; n points",len(P))
