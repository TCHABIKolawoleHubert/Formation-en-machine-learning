import cv2
# imread() lecture d'image
img = cv2.imread("butterfly.jpg")

# imshow() Afficher une image
#cv2.imshow("Papillon",img)


# cvtColor(img, drapeau de couleur)
imgBlack = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# GaussianBlur() flooter une image
imgFloo = cv2.GaussianBlur(imgBlack, (15,15),0)

# Canny() afficher les contours de l'image
imgCanny = cv2.Canny(imgFloo, 150, 150)

# La manière de rogner en faisant comme une sélection dans une matrice
newImg = img[100:300,200:400]

cv2.imshow("Rogner", newImg)

cv2.imshow("Papillon Noir",imgBlack)
cv2.imshow("Papillon Flou",imgFloo )
cv2.imshow("Papillon",imgCanny)
cv2.waitKey(0)

print(imgBlack.shape)