import os
import time
from collections import deque
import cv2


cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Hata: Kamera acilamadi! Kamera baglantisini veya izinlerini kontrol edin.")
    input("Kapatmak icin Enter'a basin...")
    raise SystemExit


model_yolu = os.path.join(os.path.dirname(os.path.abspath(__file__)), "yunet.onnx")
detector = cv2.FaceDetectorYN.create(model_yolu, "", (320, 320))


merkez_noktalar = deque(maxlen=60)


baslangic_zamani = None
gecen_sure = 0.0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w = frame.shape[:2]
    detector.setInputSize((w, h))

    _, faces = detector.detect(frame)

    if faces is not None and len(faces) > 0:
        
        x, y, fw, fh = map(int, faces[0][:4])

        
        cx = x + fw // 2
        cy = y + fh // 2

        
        merkez_noktalar.append((cx, cy))

        
        cv2.rectangle(frame, (x, y), (x + fw, y + fh), (255, 0, 0), 2)
        cv2.circle(frame, (cx, cy), 4, (0, 0, 255), -1)

        
        if baslangic_zamani is None:
            baslangic_zamani = time.time()
        gecen_sure = time.time() - baslangic_zamani

        merkez_metni = f"Merkez: ({cx}, {cy})"
    else:
        
        baslangic_zamani = None
        gecen_sure = 0.0
        merkez_metni = "Merkez: (-, -)"

    
    for i in range(1, len(merkez_noktalar)):
        cv2.line(frame, merkez_noktalar[i - 1], merkez_noktalar[i], (0, 255, 255), 2)

    
    cv2.putText(frame, merkez_metni, (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    
    sure_metni = f"Sure: {gecen_sure:.1f} sn"
    cv2.putText(frame, sure_metni, (w - 200, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.imshow("Yuz Tespiti ve Takibi", frame)

    
    if cv2.waitKey(1) & 0xFF == ord("a"):
        break

cap.release()
cv2.destroyAllWindows()
