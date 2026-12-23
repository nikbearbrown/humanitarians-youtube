import cv2, numpy as np
im=cv2.imread('clip_frames/00000.jpg')
# box outer approx from week01 floor bbox [385,745,720,1080] + walls
crops=[im[660:840,300:480],im[660:840,640:820],im[990:1170,300:480],im[990:1170,640:820]]
crops=[cv2.resize(c,(360,360)) for c in crops]
cv2.imwrite('2026-12-19-camera-mapping-and-fair-ablation/clip_f0_box_corners.jpg',np.vstack([np.hstack(crops[:2]),np.hstack(crops[2:])]))
cv2.imwrite('2026-12-19-camera-mapping-and-fair-ablation/clip_f0_box.jpg',im[640:1180,280:840])
