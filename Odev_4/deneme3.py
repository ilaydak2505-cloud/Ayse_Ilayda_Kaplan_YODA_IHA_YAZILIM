import cv2
import numpy as np

# 512x512 piksel boyutunda siyah bir tuval oluşturma
img = np.zeros((512, 512, 3), np.uint8)

# Pembe renk kodu (BGR formatında: Mavi, Yeşil, Kırmızı)
pembe_renk = (203, 192, 255)

# 1. Kalbin alt sivri kısmı için üçgen koordinatları (X, Y)
pts = np.array([[256, 420], [130, 250], [382, 250]], np.int32)
pts = pts.reshape((-1, 1, 2))

# 2. Kalbin üst yuvarlak kısımları için iki daire
# Sol daire
cv2.circle(img, (193, 250), 65, pembe_renk, -1)
# Sağ daire
cv2.circle(img, (319, 250), 65, pembe_renk, -1)

# Sonucu ekranda gösterme
cv2.imshow("Pembe Kalp", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
