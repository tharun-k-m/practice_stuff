# proto_narrator.py
# Requirements: pip install opencv-python ultralytics pyttsx3

import cv2
import time
import pyttsx3
from ultralytics import YOLO

# Initialize
cap = cv2.VideoCapture(0)  # webcam (use path to video file if needed)
model = YOLO('yolov8n.pt')  # tiny model; downloaded on first run
tts = pyttsx3.init()
tts.setProperty('rate', 170)

last_spoken = 0.0
SPEAK_INTERVAL = 1.0  # seconds between narrations
CONF_THRESH = 0.5

def narrate(text):
    """Speak text aloud with throttling to avoid constant chatter."""
    global last_spoken
    now = time.time()
    if now - last_spoken < SPEAK_INTERVAL:
        return
    last_spoken = now
    print(f"[Narrating] {text}")  # debug
    tts.say(text)
    tts.runAndWait()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Resize for speed
    h, w = frame.shape[:2]
    img = cv2.resize(frame, (640, int(640*h/w)))

    # Run detection
    results = model(img, imgsz=640, conf=CONF_THRESH, verbose=False)
    r = results[0]
    boxes = r.boxes
    names = []

    for box in boxes:
        cls_id = int(box.cls[0])
        conf = float(box.conf[0])
        if conf < CONF_THRESH:
            continue
        name = model.names[cls_id] if model.names else str(cls_id)

        # ✅ Get x_center from xywh (normalized later)
        x_center = box.xywh[0][0].item()
        normalized_x = x_center / img.shape[1]

        names.append((name, normalized_x))

    if names:
        locs = []
        for n, xnorm in names[:3]:  # top 3
            pos = 'left' if xnorm < 0.33 else ('right' if xnorm > 0.66 else 'center')
            locs.append(f"{n} on the {pos}")
        text = ', '.join(locs)
        narrate(text)

    # Debug window
    cv2.imshow('debug', img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
