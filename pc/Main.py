import torch
import cv2
from ultralytics import YOLO

"""placeholder - see serial.py"""
# from .serial import *

source = 0
device = "cuda" if torch.cuda.is_available() else "cpu"

# Load a pretrained Nano model (fastest, lightest version)
model = YOLO("yolo26n.pt").to(device)
print(
    f"Running inference on {device}: {torch.cuda.get_device_name(0) if device == 'cuda' else 'CPU'}"
)

capture = cv2.VideoCapture(source, cv2.CAP_DSHOW)
capture.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
capture.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)
capture.set(cv2.CAP_PROP_FPS, 60)

print(
    "Requested webcam settings: "
    f"{int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))}x"
    f"{int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))} @ "
    f"{capture.get(cv2.CAP_PROP_FPS):.1f} FPS"
)

try:
    while True:
        success, frame = capture.read()
        if not success:
            print("Unable to read from the webcam.")
            break

        results = model(frame, device=device, verbose=False, max_det=1)
        boxes = results[0].boxes

        if len(boxes) > 0:
            x1, y1, x2, y2 = boxes.xyxy[0].round().int().cpu().tolist()
            x = (x1 + x2) // 2
            y = (y1 + y2) // 2
            print(f"Box center: x={x}, y={y}")
        annotated_frame = results[0].plot()
        cv2.imshow("YOLO Detection", annotated_frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break
finally:
    capture.release()
    cv2.destroyAllWindows()

# C:\ControlsLabVenv\Scripts\python.exe main.p
