# # import cv2
# # import mediapipe as mp
# # import pyautogui
# # import numpy as np
# # import time
# # from math import hypot

# # # Initialize MediaPipe Hands
# # mp_hands = mp.solutions.hands
# # hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
# # mp_draw = mp.solutions.drawing_utils

# # # Capture video from webcam
# # cap = cv2.VideoCapture(0)
# # cap.set(cv2.CAP_PROP_FPS, 15)
# # cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
# # cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# # # Screen size
# # SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()

# # # Variables for smoothing cursor movement
# # smooth_factor = 5
# # prev_x, prev_y = 0, 0

# # while cap.isOpened():
# #     ret, frame = cap.read()
# #     if not ret:
# #         print("❌ Error: Could not read frame.")
# #         break
    
# #     frame = cv2.flip(frame, 1)
# #     rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
# #     result = hands.process(rgb_frame)
    
# #     if result.multi_hand_landmarks:
# #         for hand_landmarks in result.multi_hand_landmarks:
# #             mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
# #             landmarks = hand_landmarks.landmark
# #             index_tip = landmarks[8]
# #             thumb_tip = landmarks[4]
# #             middle_tip = landmarks[12]
# #             ring_tip = landmarks[16]
# #             pinky_tip = landmarks[20]
# #             palm_base = landmarks[0]
            
# #             x = int(index_tip.x * SCREEN_WIDTH)
# #             y = int(index_tip.y * SCREEN_HEIGHT)
# #             x = prev_x + (x - prev_x) // smooth_factor
# #             y = prev_y + (y - prev_y) // smooth_factor
# #             prev_x, prev_y = x, y
            
# #             pyautogui.moveTo(x, y, duration=0.1)
            
# #             pinch_dist = np.linalg.norm(np.array([thumb_tip.x, thumb_tip.y]) - np.array([index_tip.x, index_tip.y]))
# #             if pinch_dist < 0.02:
# #                 pyautogui.click()
            
# #             palm_dist = hypot(index_tip.x - palm_base.x, index_tip.y - palm_base.y)
# #             if palm_dist < 0.1:
# #                 print("🛑 Locking Screen")
# #                 pyautogui.hotkey('win', 'l')
    
# #     cv2.imshow("Gesture Control", frame)
# #     time.sleep(0.05)
    
# #     if cv2.waitKey(1) & 0xFF == ord('q'):
# #         break

# # cap.release()
# # cv2.destroyAllWindows()

# import cv2
# import mediapipe as mp
# import pyautogui
# import numpy as np

# def detect_gestures(hand_landmarks):
#     """Detects gestures based on hand landmarks."""
#     # Extract landmark coordinates
#     thumb_tip = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]
#     index_tip = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
#     middle_tip = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_TIP]
#     ring_tip = hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_TIP]
#     pinky_tip = hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_TIP]
    
#     # Example gestures
#     if thumb_tip.y < index_tip.y and thumb_tip.y < middle_tip.y:
#         return "Thumbs Up"  # Can be mapped to volume increase
#     elif thumb_tip.y > index_tip.y and thumb_tip.y > middle_tip.y:
#         return "Thumbs Down"  # Can be mapped to volume decrease
#     elif abs(index_tip.x - middle_tip.x) < 0.05 and abs(index_tip.y - middle_tip.y) < 0.05:
#         return "Pinch"  # Can be mapped to Play/Pause
#     elif abs(index_tip.y - pinky_tip.y) < 0.05:
#         return "Swipe Right"  # Can be mapped to Next Track
#     elif abs(thumb_tip.x - pinky_tip.x) < 0.05:
#         return "Swipe Left"  # Can be mapped to Previous Track
#     return None

# # Initialize OpenCV and MediaPipe
# mp_hands = mp.solutions.hands
# hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
# mp_draw = mp.solutions.drawing_utils

# cap = cv2.VideoCapture(0)
# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret:
#         break
    
#     frame = cv2.flip(frame, 1)  # Flip horizontally
#     rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#     result = hands.process(rgb_frame)
    
#     if result.multi_hand_landmarks:
#         for hand_landmarks in result.multi_hand_landmarks:
#             mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
#             gesture = detect_gestures(hand_landmarks)
            
#             if gesture == "Thumbs Up":
#                 pyautogui.press("volumeup")
#             elif gesture == "Thumbs Down":
#                 pyautogui.press("volumedown")
#             elif gesture == "Pinch":
#                 pyautogui.press("space")  # Play/Pause
#             elif gesture == "Swipe Right":
#                 pyautogui.press("nexttrack")
#             elif gesture == "Swipe Left":
#                 pyautogui.press("prevtrack")
    
#     cv2.imshow("Gesture Control", frame)
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()
import cv2
import mediapipe as mp
import numpy as np
import pyautogui
import time
import math

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)

cap = cv2.VideoCapture(0)
prev_gesture = None
gesture_start_time = 0
def detect_gesture(landmarks):
    global prev_gesture, gesture_start_time
    
    thumb_tip = landmarks[4]
    index_tip = landmarks[8]
    middle_tip = landmarks[12]
    ring_tip = landmarks[16]
    pinky_tip = landmarks[20]
    
    palm_x = landmarks[0][0]
    palm_y = landmarks[0][1]
    
    fingers_up = [index_tip[1] < palm_y, middle_tip[1] < palm_y, ring_tip[1] < palm_y, pinky_tip[1] < palm_y]
    num_fingers_up = sum(fingers_up)
    
    # Gesture: Open Palm (Start Menu) - only if held for 2 seconds
    if num_fingers_up == 4 and thumb_tip[1] < palm_y:
        if prev_gesture != 'open_palm':
            prev_gesture = 'open_palm'
            gesture_start_time = time.time()
        elif time.time() - gesture_start_time > 2:
            pyautogui.hotkey('win')
            prev_gesture = None  # Reset after triggering
            return 'Start Menu Opened'
    
    # Gesture: Circular Motion (Volume Control)
    dist = math.hypot(index_tip[0] - thumb_tip[0], index_tip[1] - thumb_tip[1])
    if dist < 50 and num_fingers_up == 2:
        if index_tip[0] > thumb_tip[0]:
            pyautogui.press('volumeup')
            return 'Volume Up'
        else:
            pyautogui.press('volumedown')
            return 'Volume Down'
    
    return None

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        continue
    
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_frame)
    
    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            landmarks = [(lm.x * frame.shape[1], lm.y * frame.shape[0]) for lm in hand_landmarks.landmark]
            gesture = detect_gesture(landmarks)
            if gesture:
                cv2.putText(frame, gesture, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)
    
    cv2.imshow('Gesture Control', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
