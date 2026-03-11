import cv2

# imread() lecture d'image
img = cv2.imread("pomme.jpeg",1)
pt3 = (22,22)
pt4 = (209,209)
red = (0,0,255)

cv2.rectangle(img, pt3, pt4, red,3)
cv2.putText(img,'Pomme',(142,35),cv2.FONT_HERSHEY_PLAIN, 1, red, 1)
cv2.imshow("Pomme",img)

cv2.waitKey(0)