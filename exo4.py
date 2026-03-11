import cv2
import numpy as np
img = cv2.imread("1.jpg")
hauteur, largeur = 600, 400
ps = np.float32([[393,433],[929,512],[81,1185],[945,1337]])
pv = np.float32([[0,0],[largeur,0],[0,hauteur],[largeur,hauteur]])
matrix = cv2.getPerspectiveTransform(ps,pv)
imgT = cv2.warpPerspective(img, matrix, (largeur, hauteur))

cv2.imshow("Image Initiale", img)
cv2.imshow("Image Transformée", imgT)

cv2.waitKey(0)
cv2.destroyAllWindows()