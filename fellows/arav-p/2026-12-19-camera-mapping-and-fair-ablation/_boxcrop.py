import cv2, numpy as np
ims=[]
for i in (0,79):
    im=cv2.imread('clip_frames/%05d.jpg'%i)[700:1150,180:780]; ims.append(im)
cv2.imwrite('2026-12-19-camera-mapping-and-fair-ablation/_box_crop_f0_f79.jpg',np.hstack(ims))
