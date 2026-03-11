#redimension et rognage d'une image
import cv2

# imread() lecture d'image
img = cv2.imread("bus.jpeg")

# imshow() Afficher une image
#cv2.imshow("Bus",img)

# La manière de rogner en faisant comme une sélection dans une matrice
newImg1 = img[28:,40:]

#cv2.imshow("Rogner1", newImg1)

newImg2 = newImg1[25:,:]

#cv2.imshow("Rogner2", newImg2)

newImg3 = newImg2[:-14,:232]

cv2.imshow("Rogner", newImg3)


plaque1 = img[130:149,55:76]

cv2.imshow("Plaque", plaque1)


cv2.waitKey(0)