from ultralytics import YOLO

print("Loading model...")
model = YOLO("yolov8n.pt")  # first time will download
print("✅ Model loaded!")

import cv2
print("Opening camera...")
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("⚠️ Camera not found!")
else:
    print("✅ Camera ready!")
    cap.release()
