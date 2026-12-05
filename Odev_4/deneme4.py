import cv2
import numpy as np

img = np.zeros((512, 512, 3), np.uint8)
# 0 255
print(img)

# img[:] = 255, 0, 0

cv2.line(img, (0, 0), (img.shape[1], img.shape[0]), (0, 255, 0), 3)
cv2.rectangle(img, (110, 200), (450, 140), (0, 250, 250), cv2.FILLED)
cv2.circle(img, (150, 400), 75, (255, 255, 56), 3)
cv2.putText(img, "turtleyna", (100, 350), cv2.FONT_HERSHEY_COMPLEX, 2, (150, 150, 150), 2)

cv2.imshow("karaResim", img)

cv2.waitKey(0)
