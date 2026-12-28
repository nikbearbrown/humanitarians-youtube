
import json,numpy as np
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
t=json.load(open("trajectory_3d.json")); P=np.array([[p["x"],p["y"],p["z"]] for p in t])*100
w=json.load(open("week01/tracks.json"))["1"]; s=3.75/166
W=np.c_[[c["cx"] for c in w],[c["cy"] for c in w]]*s; W=W-W[0]
fig,ax=plt.subplots(1,2,figsize=(11,5))
ax[0].plot(W[:,0],W[:,1],".-",label="week01 re-track (cm, rel. f0)");ax[0].plot(P[:,0],P[:,1],"o-",label="trajectory_3d.json x,y")
ax[0].invert_yaxis();ax[0].axis("equal");ax[0].legend();ax[0].set_xlabel("cm");ax[0].set_ylabel("cm (image y down)")
ax[1].plot(P[:,2],label="json z (cm)");ax[1].plot(np.hypot(P[:,0],P[:,1]),label="json |xy| (cm)");ax[1].plot(np.hypot(*W.T)[:48],label="week01 |xy| first 48 fr (cm)");ax[1].legend();ax[1].set_xlabel("point index")
plt.tight_layout();plt.savefig("week02/path_compare.png",dpi=100)
print("json: max |xy| %.2f cm, path %.2f cm, max z %.2f cm"%(np.hypot(P[:,0],P[:,1]).max(),np.hypot(*np.diff(P[:,:2],axis=0).T).sum(),P[:,2].max()))
print("week1: max |xy| %.2f cm, path %.2f cm"%(np.hypot(*W.T).max(),np.hypot(*np.diff(W,axis=0).T).sum()))
