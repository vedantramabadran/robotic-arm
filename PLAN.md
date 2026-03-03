# Robotic Arm — Project Plan

---

## Phase 1: Finger Detection (Current)
**Goal:** Use a webcam + OpenCV + Roboflow to detect and display how many fingers are held up in real time.

### Stack
- Python
- OpenCV (webcam feed, frame display)
- Roboflow Inference (hand/finger detection model)

### Tasks
- [ ] Set up Python environment (`requirements.txt`)
- [ ] Connect to webcam via OpenCV
- [ ] Run Roboflow hand landmark or finger-count model on each frame
- [ ] Parse model output → integer finger count (0–5)
- [ ] Overlay finger count on live video feed
- [ ] Print count to terminal in real time

### Deliverable
A single script (`finger_detect.py`) that opens a webcam window and shows "Fingers: N" on screen.

---

## Phase 2: Arduino Motor Control (Next)
**Goal:** Feed the finger count from Phase 1 into an Arduino Uno to drive a motor. N fingers = N rotations.

### Stack
- Phase 1 stack
- Arduino Uno
- Stepper or servo motor + driver board
- `pyserial` (Python → Arduino serial communication)

### Tasks
- [ ] Write Arduino sketch to receive integer over serial and rotate motor N steps/rotations
- [ ] Connect Python script to Arduino via `pyserial`
- [ ] On each stable finger-count reading, send command to Arduino
- [ ] Add debounce / hold logic so a count must be stable for ~0.5s before sending
- [ ] Test: hold up 3 fingers → motor rotates 3 times

### Deliverable
`finger_detect.py` updated to send serial commands + `motor_control.ino` Arduino sketch.

---

## Phase 3: Full Robotic Arm (Future)
**Goal:** Use computer vision to identify objects in scene, then command a multi-joint robotic arm to pick them up.

### Stack
- Phase 2 stack
- Multi-servo robotic arm (mounted on base)
- Object detection model via Roboflow (trained on target objects)
- Inverse kinematics (IK) solver for arm joint angles
- Arduino Uno (or Mega for more pins) driving multiple servos

### Tasks
- [ ] Build / assemble robotic arm with N joints (base rotate, shoulder, elbow, wrist, gripper)
- [ ] Train or source Roboflow object detection model for target object classes
- [ ] Detect object in frame → get bounding box → estimate 3D position (depth camera or geometry)
- [ ] Run IK solver: 3D target position → joint angles
- [ ] Send joint angles to Arduino → move arm to position
- [ ] Close gripper to pick up object
- [ ] Add place/drop logic for full pick-and-place cycle

### Deliverable
End-to-end pipeline: camera sees object → arm picks it up autonomously.

---

## Notes
- Arduino Uno has limited serial buffer; keep commands simple (e.g., single byte or short ASCII string).
- Roboflow hosted inference works out of the box; switch to local `inference` server if latency is an issue.
- For Phase 3 depth estimation, consider an Intel RealSense or stereo camera setup.
