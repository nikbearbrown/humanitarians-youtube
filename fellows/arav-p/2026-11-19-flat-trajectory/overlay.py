
import json,numpy as np,cv2
t=json.load(open("trajectory_3d.json")); P=np.array([[p["x"],p["y"]] for p in t])/(3.75/166/100)  # px
w=json.load(open("week01/tracks.json"))["1"]
cx=np.array([c["cx"] for c in w]);cy=np.array([c["cy"] for c in w])
a=33; anchor=np.array([cx[a],cy[a]])
J=anchor+P
for name,f in [("start",0),("midcarry",20),("rest",79)]:
    im=cv2.imread("clip_frames/%05d.jpg"%f)
    for i in range(1,80): cv2.line(im,(int(cx[i-1]),int(cy[i-1])),(int(cx[i]),int(cy[i])),(0,0,255),4)
    cv2.circle(im,(int(cx[f]),int(cy[f])),14,(255,0,0),-1)
    for q in J: cv2.circle(im,(int(q[0]),int(q[1])),4,(0,255,255),-1)
    cv2.putText(im,"f%d blue=week1 cube, red=week1 path, yellow=trajectory_3d.json (anchored f33)"%f,(10,50),0,0.9,(255,255,255),3)
    cv2.imwrite("week02/overlay_%s_f%d.jpg"%(name,f),im[250:1250])
print("json spans px",np.ptp(P,axis=0),"week1 spans px",np.ptp(cx),np.ptp(cy))
