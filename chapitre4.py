import cv2
import numpy as np
#import matplotlib.pyplot as plt
# imread() lecture d'image
img = cv2.imread("cards.jpg")
hauteur, largeur = 600, 400
point_src = np.float32([[109,216],[280,182],[155,485],[356,445]])# les coordonées des points sources sont pris en 
#mode Z sans oublier que l'origine se trouve dans l'angle gauche en haut

point_vus = np.float32([[0,0],[largeur,0],[0,hauteur],[largeur,hauteur]])   # les coordonées des points de la forme de l'image que je veux désormais
#sont pris en mode Z
matrix = cv2.getPerspectiveTransform(point_src,point_vus)
imgTransform = cv2.warpPerspective(img, matrix, (largeur, hauteur)) # Il prend l'image orginale , prend la matrice de transformation et applique la matrice 
#à notre image




cv2.imshow("Cartes", img)

cv2.imshow("ImageT", imgTransform)

cv2.waitKey(0)
cv2.destroyAllWindows()
#plt.imshow(img)
#plt.show()