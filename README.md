

#  Eye Open/Close Detection with Voice Feedback

This project detects whether a person’s eyes are **open or closed** in real time using **MediaPipe Face Mesh** and announces the eye state using **text-to-speech**.

It works with an **IP Webcam feed** and displays facial landmarks with a green contour.

---

##  Overview

The system calculates the **Eye Aspect Ratio (EAR)** from facial landmarks to determine eye state and provides **audio feedback** at controlled intervals.

---

## Features

* Real-time eye open/close detection
* IP camera video streaming
* Voice feedback using text-to-speech
* Green facial contour visualization
* Cooldown system to prevent repeated speech
* Live EAR value display

---

##  Technologies Used

* Python
* OpenCV
* MediaPipe
* NumPy
* pyttsx3 (Text-to-Speech)

---

##  Requirements

* Python 3.7+
* OpenCV
* MediaPipe
* NumPy
* pyttsx3

---

## Installation

```bash
pip install opencv-python mediapipe numpy pyttsx3
```

---

## Usage

1. Replace the IP Webcam URL in the code:

```python
ip_camera_url = "http://<your-ip>:8080/video"
```

2. Run the script:

```bash
python eye_detection_voice.py
```

3. Press **`q`** to quit the application.

---

##  How It Works

1. Captures video from an IP camera
2. Detects facial landmarks using MediaPipe
3. Computes Eye Aspect Ratio (EAR)
4. Classifies eye state as **open** or **close**
5. Announces the detected state using voice output

---

##  Key Parameters

| Parameter           | Description                     |
| ------------------- | ------------------------------- |
| `EYE_AR_THRESH`     | Threshold to detect eye closure |
| `COOLDOWN_DURATION` | Frames between voice alerts     |
| `LEFT_EYE_IDX`      | Landmark indices for left eye   |
| `RIGHT_EYE_IDX`     | Landmark indices for right eye  |

---

##  Limitations

* Requires good lighting conditions
* Accuracy depends on camera angle
* Works best with a single face
* IP camera must be stable

---

##  Author

**Rita Pradhan**
Created on August 5, 2025

---

##  License

This project is intended for **educational and experimental purposes** only.

---


