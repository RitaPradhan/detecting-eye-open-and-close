# -*- coding: utf-8 -*-
"""
Created on Tue Jan 20 11:10:36 2026

@author: RITA PRADHAN
"""

import cv2
import mediapipe as mp
import numpy as np
import pyttsx3

# Initialization (same as your code)
mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils

EYE_AR_THRESH = 0.25
RIGHT_EYE_IDX = [33, 160, 158, 133, 153, 144]
LEFT_EYE_IDX = [362, 385, 387, 263, 373, 380]

def eye_aspect_ratio(landmarks, eye_indices, img_w, img_h):
    points = [(int(landmarks.landmark[i].x * img_w), int(landmarks.landmark[i].y * img_h)) for i in eye_indices]
    A = np.linalg.norm(np.array(points[1]) - np.array(points[5]))
    B = np.linalg.norm(np.array(points[2]) - np.array(points[4]))
    C = np.linalg.norm(np.array(points[0]) - np.array(points[3]))
    ear = (A + B) / (2.0 * C)
    return ear

# Replace with your IP Webcam URL
ip_camera_url = "http://192.0.0.4:8080/video"

engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Optional: speech speed

cap = cv2.VideoCapture(ip_camera_url)

speech_cooldown_frames = 0  # frame counter for cooldown between speech
COOLDOWN_DURATION = 45  # cooldown duration (frames), approx 1.5 seconds at 30fps

with mp_face_mesh.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    min_detection_confidence=0.3,
    min_tracking_confidence=0.3) as face_mesh:

    print("Starting eye open/close detection with repeated voice. Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame from IP Webcam.")
            break

        img_h, img_w, _ = frame.shape
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(frame_rgb)

        eye_state = None

        if results.multi_face_landmarks:
            landmarks = results.multi_face_landmarks[0]

            # Draw green facial contour
            mp_drawing.draw_landmarks(
                image=frame,
                landmark_list=landmarks,
                connections=mp_face_mesh.FACEMESH_CONTOURS,
                landmark_drawing_spec=None,
                connection_drawing_spec=mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=2)
            )

            left_ear = eye_aspect_ratio(landmarks, LEFT_EYE_IDX, img_w, img_h)
            right_ear = eye_aspect_ratio(landmarks, RIGHT_EYE_IDX, img_w, img_h)
            avg_ear = (left_ear + right_ear) / 2.0

            eye_state = "close" if avg_ear < EYE_AR_THRESH else "open"

            cv2.putText(frame, f"EAR: {avg_ear:.2f}", (30, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
            cv2.putText(frame, f"State: {eye_state}", (30, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2,
                        (0, 0, 255) if eye_state == "close" else (255, 0, 0), 3)
        else:
            cv2.putText(frame, "No face detected", (30, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 3)

        # Speak every COOLDOWN_DURATION frames when eye_state is detected
        if eye_state is not None:
            if speech_cooldown_frames <= 0:
                engine.say(eye_state)
                engine.runAndWait()
                speech_cooldown_frames = COOLDOWN_DURATION
            else:
                speech_cooldown_frames -= 1
        else:
            speech_cooldown_frames = 0  # reset if no face detected

        cv2.imshow("Eye Open/Close Detection with Voice and Green Border", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()