import cv2
import mediapipe as mp
import pyautogui
import numpy as np

# Set screen size
SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Capture video from webcam
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FPS, 60)  # Increase FPS for smoother tracking
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# Reduce smoothing factor for faster response
smooth_factor = 2
prev_x, prev_y = 0, 0

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("❌ Error: Could not read frame.")
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    result = hands.process(rgb_frame)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Extract landmark positions
            landmarks = hand_landmarks.landmark
            index_tip = landmarks[8]
            thumb_tip = landmarks[4]

            # Convert coordinates to screen resolution
            x = int(index_tip.x * SCREEN_WIDTH)
            y = int(index_tip.y * SCREEN_HEIGHT)

            # Smooth cursor movement
            x = prev_x + (x - prev_x) // smooth_factor
            y = prev_y + (y - prev_y) // smooth_factor
            prev_x, prev_y = x, y

            # Faster cursor movement
            pyautogui.moveTo(x, y, duration=0)  # No delay

            # Detect click gesture (thumb & index pinch)
            pinch_dist = np.linalg.norm(
                np.array([thumb_tip.x, thumb_tip.y]) - np.array([index_tip.x, index_tip.y])
            )
            if pinch_dist < 0.02:  # Adjust threshold
                print("🖱️ Click Detected")
                pyautogui.click()

    cv2.imshow("Fast Finger Mouse Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
