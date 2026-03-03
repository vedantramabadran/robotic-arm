#!/usr/bin/env python3
"""
Phase 1 (YOLOv8 variant): General object detection via OpenCV + YOLOv8
Uses pretrained YOLOv8s (COCO, 80 classes) — downloads weights automatically on first run.
No API key or Docker server needed.
"""

import cv2
import sys
from ultralytics import YOLO

CONFIDENCE_THRESHOLD = 0.5


def draw_detections(frame, boxes, names):
    for box in boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        conf = float(box.conf[0])
        cls_id = int(box.cls[0])
        label = f"{names[cls_id]} {conf:.0%}"

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 200, 255), 2)
        cv2.putText(frame, label, (x1, y1 - 6),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 200, 255), 2, cv2.LINE_AA)


def main():
    print("Loading YOLOv8s (downloads on first run) ...")
    model = YOLO("yolov8s.pt")
    print("Model loaded. Press Q to quit.\n")

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        sys.exit("Error: Could not open webcam.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame.")
            break

        results = model(frame, conf=CONFIDENCE_THRESHOLD, verbose=False)
        boxes = results[0].boxes
        names = results[0].names

        draw_detections(frame, boxes, names)

        detected = [names[int(b.cls[0])] for b in boxes]
        summary = f"{len(boxes)} object(s): {', '.join(set(detected))}" if detected else "No objects"

        cv2.putText(frame, summary, (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2, cv2.LINE_AA)

        print(f"\r{summary}   ", end="", flush=True)

        cv2.imshow("YOLOv8 Object Detection — Q to quit", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    print()
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
