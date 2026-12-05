import cv2


hayvan="tilki.jpg"

img=cv2.imread(hayvan)

width,height=400,400
imgRes=cv2.resize(img,(width,height))

cv2.imshow("normal",img)
cv2.imshow("resize",imgRes)

cv2.waitKey(0)
cv2.destroyAllWindows()
