import cv2

# imread() lecture d'image
img = cv2.imread("butterfly.jpg",1)
print(img.shape)
pt1 = (0,0) #l'angle supérieur de notre rectangle
pt2 = (493,356) #l'angle inférieur de notre rectangle
red = (0,0,255)
#line
cv2.line(img, pt1, pt2, red,3)
#rectangle
cv2.rectangle(img, pt1, pt2, red,5)

pt3 = (193,70)
pt4 = (274,146)
red = (0,0,255)

cv2.rectangle(img, pt3, pt4, red,5)

#circle
cv2.circle(img, pt3, 100,red,5)# image, centre, rayon,couleur,épaiseur



# imshow() Afficher une image




cv2.imshow("Papillon",img)

cv2.waitKey(0)