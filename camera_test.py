import cv2

cap = cv2.VideoCapture(0)
cap.release()  # Release any previously locked camera

cap = cv2.VideoCapture(0)
if cap.isOpened():
    print("✅ Camera is working!")
    cap.release()
else:
    print("❌ Camera still not accessible.")
