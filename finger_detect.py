#!/usr/bin/env python3
"""
Phase 1: Finger counting via OpenCV + Roboflow Inference (local server)
Model: imgml/finger_counter-akp1e/3 (object detection — detects individual fingers)
Finger count = number of detected fingers in frame.

Setup (one-time):
    inference server start --dev
    # server runs at http://localhost:9001
"""

import cv2
import os
import sys
from dotenv import load_dotenv
from inference_sdk import InferenceHTTPClient

load_dotenv()

ROBOFLOW_API_KEY = os.getenv("ROBOFLOW_API_KEY")
if not ROBOFLOW_API_KEY:
    sys.exit("Error: ROBOFLOW_API_KEY not set. Copy .env.example to .env and add your key.")

MODEL_ID = "finger_counter-akp1e/3"
CONFIDENCE_THRESHOLD = 0.5
LOCAL_SERVER = "http://localhost:9001"


def draw_detections(frame, predictions):
    """Draw bounding boxes around each detected finger."""
    for pred in predictions:
        if pred.get("confidence", 0) < CONFIDENCE_THRESHOLD:
            continue

        x, y, w, h = pred["x"], pred["y"], pred["width"], pred["height"]
        x1, y1 = int(x - w / 2), int(y - h / 2)
        x2, y2 = int(x + w / 2), int(y + h / 2)

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 200, 255), 2)
        cv2.putText(frame, f"{pred['confidence']:.0%}", (x1, y1 - 6),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 200, 255), 1, cv2.LINE_AA)


def main():
    client = InferenceHTTPClient(api_url=LOCAL_SERVER, api_key=ROBOFLOW_API_KEY)

    print(f"Connecting to local inference server at {LOCAL_SERVER} ...")
    print("Press Q to quit.\n")

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        sys.exit("Error: Could not open webcam.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame.")
            break

        result = client.infer(frame, model_id=MODEL_ID)
        predictions = result.get("predictions", [])

        finger_count = sum(
            1 for p in predictions if p.get("confidence", 0) >= CONFIDENCE_THRESHOLD
        )

        draw_detections(frame, predictions)

        label = f"Fingers: {finger_count}"
        cv2.putText(frame, label, (20, 70),
                    cv2.FONT_HERSHEY_SIMPLEX, 2.5, (0, 255, 0), 5, cv2.LINE_AA)

        print(f"\r{label}   ", end="", flush=True)

        cv2.imshow("Finger Counter — Q to quit", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    print()
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
