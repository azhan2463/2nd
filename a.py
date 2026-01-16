# import cv2
# import mediapipe as mp
# import os

# # ===============================
# # Mediapipe Setup
# # ===============================
# mp_hands = mp.solutions.hands
# mp_draw = mp.solutions.drawing_utils

# hands = mp_hands.Hands(
#     max_num_hands=1,
#     min_detection_confidence=0.7,
#     min_tracking_confidence=0.7
# )

# # ===============================
# # Create Folder to Save Images
# # ===============================
# save_dir = "hand_images"
# os.makedirs(save_dir, exist_ok=True)

# img_count = 0

# # ===============================
# # Open Webcam
# # ===============================
# cap = cv2.VideoCapture(0)

# print("Press 's' to save image")
# print("Press 'q' to quit")

# while True:
#     success, img = cap.read()
#     if not success:
#         break

#     img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
#     results = hands.process(img_rgb)

#     # ===============================
#     # Draw Hand Landmarks (YELLOW)
#     # ===============================
#     if results.multi_hand_landmarks:
#         for handLms in results.multi_hand_landmarks:
#             mp_draw.draw_landmarks(
#                 img,
#                 handLms,
#                 mp_hands.HAND_CONNECTIONS,
#                 mp_draw.DrawingSpec(color=(0, 255, 255), thickness=3, circle_radius=5),   # Yellow dots
#                 mp_draw.DrawingSpec(color=(0, 255, 255), thickness=3)                    # Yellow lines
#             )

#     # ===============================
#     # Show Frame
#     # ===============================
#     cv2.imshow("Hand Detection - Press S to Save", img)

#     key = cv2.waitKey(1)

#     # Save Image
#     if key == ord('s'):
#         file_name = f"{save_dir}/hand_{img_count}.jpg"
#         cv2.imwrite(file_name, img)
#         print(f"Saved: {file_name}")
#         img_count += 1

#     # Quit
#     if key == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()


import tensorflow as tf
import cv2
import numpy as np
import flask
import sklearn

print("TensorFlow:", tf.__version__)
print("OpenCV:", cv2.__version__)
print("NumPy:", np.__version__)
print("Flask:", flask.__version__)
print("Sklearn:", sklearn.__version__)
