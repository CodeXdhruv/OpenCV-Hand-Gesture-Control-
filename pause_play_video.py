# import cv2
# import mediapipe as mp

# # Initialize MediaPipe Hands module
# mp_hands = mp.solutions.hands
# hands = mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5)
# mp_draw = mp.solutions.drawing_utils

# # Open the camera (use the working backend and index if necessary)
# cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # Use cv2.CAP_DSHOW for Windows

# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret:
#         print("❌ Error: Could not read frame.")
#         break

#     frame = cv2.flip(frame, 1)  # Flip for a mirror effect
#     rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)  # Convert to RGB for MediaPipe

#     # Process frame with MediaPipe Hands
#     result = hands.process(rgb_frame)

#     if result.multi_hand_landmarks:
#         for hand_landmarks in result.multi_hand_landmarks:
#             mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

#     cv2.imshow("Hand Tracking", frame)

#     if cv2.waitKey(1) & 0xFF == ord('q'):  # Press 'q' to exit
#         break

# cap.release()
# cv2.destroyAllWindows()

import cv2
import mediapipe as mp
import pyautogui

# Initialize MediaPipe Hands module
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Open camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # Use correct backend for Windows

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("❌ Error: Could not read frame.")
        break

    frame = cv2.flip(frame, 1)  # Mirror effect
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)  # Convert to RGB for MediaPipe

    # Process frame with MediaPipe Hands
    result = hands.process(rgb_frame)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Get landmark positions
            landmarks = hand_landmarks.landmark

            # Calculate distances between fingers (for gesture detection)
            thumb_tip = landmarks[4]  # Thumb tip
            index_tip = landmarks[8]  # Index finger tip
            middle_tip = landmarks[12]  # Middle finger tip
            ring_tip = landmarks[16]  # Ring finger tip
            pinky_tip = landmarks[20]  # Pinky tip

            # Check if hand is open (spread fingers)
            if (thumb_tip.y < index_tip.y and
                index_tip.y < middle_tip.y and
                middle_tip.y < ring_tip.y and
                ring_tip.y < pinky_tip.y):
                print("🖐 Open Hand Detected → Play Video")
                pyautogui.press("space")  # Simulate spacebar key for Play/Pause

            # Check if hand is closed (fist)
            elif (abs(thumb_tip.y - pinky_tip.y) < 0.05 and
                  abs(index_tip.y - ring_tip.y) < 0.05):
                print("✊ Fist Detected → Pause Video")
                pyautogui.press("space")  # Simulate spacebar key for Play/Pause

    cv2.imshow("Hand Gesture Video Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):  # Press 'q' to exit
        break

cap.release()
cv2.destroyAllWindows()
