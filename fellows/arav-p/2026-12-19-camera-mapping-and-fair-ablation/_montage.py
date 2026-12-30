import cv2, numpy as np
ims=[]
for i in (0,20,31,79):
    im=cv2.imread('clip_frames/%05d.jpg'%i); cv2.putText(im,'f%d'%i,(30,110),0,4,(0,0,255),8); ims.append(cv2.resize(im,(405,720)))
cv2.imwrite('2026-12-19-camera-mapping-and-fair-ablation/_clip_montage.jpg',np.hstack(ims))
