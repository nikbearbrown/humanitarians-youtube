import cv2, numpy as np
c=cv2.VideoCapture('source.mp4'); ims=[]
for t in (0,300,600,900,1200,1800,2400,3000):
    c.set(1,t); ok,im=c.read(); cv2.putText(im,'src%d'%t,(30,110),0,3,(0,0,255),8); ims.append(cv2.resize(im,(270,480)))
cv2.imwrite('2026-12-19-camera-mapping-and-fair-ablation/_source_montage.jpg',np.vstack([np.hstack(ims[:4]),np.hstack(ims[4:])]))
im=cv2.imread('clip_frames/00000.jpg'); cv2.imwrite('2026-12-19-camera-mapping-and-fair-ablation/_clip_f0_full.jpg',cv2.resize(im,(540,960)))
