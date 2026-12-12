"""Laptop webcam detector and serial client for the crosswalk signal model.

Generic pretrained weights can detect people and support the slow-crossing
speed proxy. Wheelchair and white-cane recognition require the trained custom
model produced by train_detector.py.
"""

from collections import deque
from pathlib import Path
import math
import time

import cv2
from ultralytics import YOLO

try:
    import serial
except ImportError:
    serial = None


PROJECT_DIR = Path(__file__).resolve().parent

# ---------- User settings ----------
CAMERA_INDEX = 0
SERIAL_ENABLED = False
SERIAL_PORT = "COM5"       # Change to the adapter's port when available.
SERIAL_BAUD = 115200

CUSTOM_MODEL = PROJECT_DIR / "models" / "accessibility_best.pt"
USE_GENERIC_PERSON_MODEL_IF_CUSTOM_MISSING = True
GENERIC_MODEL = "yolo26n.pt"

CONFIDENCE = 0.35
ROI_LEFT = 0.20
ROI_RIGHT = 0.80
ROI_TOP = 0.25
ROI_BOTTOM = 0.95

# Crosswalk is viewed top-to-bottom or bottom-to-top in the webcam image.
LINE_1_RATIO = 0.28
LINE_2_RATIO = 0.82
CROSSWALK_DISTANCE_METERS = 3.0  # Physical distance between the two lines.
SLOW_SPEED_MPS = 0.70           # Adjustable project threshold.

# ---------- End settings ----------


def get_name(names, class_id):
    if isinstance(names, dict):
        return str(names.get(class_id, class_id)).strip().lower()
    if 0 <= class_id < len(names):
        return str(names[class_id]).strip().lower()
    return str(class_id).lower()


class SignalLink:
    """Reads ESP32 status/ack lines and sends unique-person requests."""

    def __init__(self, enabled, port, baud):
        self.enabled = enabled
        self.port = None
        self.buffer = bytearray()
        self.phase = "DISCONNECTED"
        self.remaining_ms = None
        self.extensions = 0
        self.red_cycle = None
        self.last_message = "Serial disabled (dry run)"
        # Keep handled tracker keys for this Python run, even across red phases.
        # This prevents the same live tracker ID from requesting another
        # extension in a later signal cycle.
        self.handled_keys = set()
        self.ack_log = deque(maxlen=4)
        self.simulation_end = None

        if not enabled:
            self.phase = "GREEN"
            self.remaining_ms = 15000
            self.extensions = 0
            self.red_cycle = 0
            self.simulation_end = time.monotonic() + 15.0
            self.last_message = "SIMULATION ONLY: ESP32 not connected"
            return
        if serial is None:
            raise RuntimeError("pySerial missing. Run: py -m pip install pyserial")

        self.port = serial.Serial(port, baud, timeout=0, write_timeout=1)
        time.sleep(2)
        self.port.reset_input_buffer()
        self.phase = "WAITING"
        self.last_message = f"Connected to {port}; waiting for ESP32 status"

    def poll(self):
        if self.port is None:
            now = time.monotonic()
            if now >= self.simulation_end:
                if self.phase == "GREEN":
                    self.phase = "RED"
                    self.extensions = 0
                    self.red_cycle += 1
                    self.simulation_end = now + 10.0
                else:
                    self.phase = "GREEN"
                    self.extensions = 0
                    self.simulation_end = now + 15.0
            self.remaining_ms = max(
                0, int((self.simulation_end - now) * 1000)
            )
            return
        waiting = self.port.in_waiting
        if waiting:
            self.buffer.extend(self.port.read(waiting))
        while b"\n" in self.buffer:
            raw_line, _, rest = self.buffer.partition(b"\n")
            self.buffer = bytearray(rest)
            line = raw_line.decode("utf-8", errors="ignore").strip()
            self._handle_line(line)

    def _handle_line(self, line):
        parts = line.split(",")
        if parts[0] == "STATUS" and len(parts) >= 5:
            self.phase = parts[1]
            try:
                self.remaining_ms = int(parts[2])
                self.extensions = int(parts[3])
                self.red_cycle = int(parts[4])
            except ValueError:
                return
            return

        if parts[0] == "ACK":
            self.last_message = line.replace(",", " ")
            self.ack_log.append(self.last_message)
            print(self.last_message)

    def request_extension(self, person_key):
        if self.phase != "RED" or person_key in self.handled_keys:
            return False

        if self.port is None:
            self.handled_keys.add(person_key)
            if self.extensions >= 2:
                self.last_message = "SIMULATION: extension limit reached"
                return False
            self.extensions += 1
            self.simulation_end += 6.0
            self.last_message = (
                f"SIMULATION: +6 seconds for {person_key} "
                f"({self.extensions}/2 this red phase)"
            )
            print(self.last_message)
            return True

        message = f"REQ,{person_key}\n".encode("ascii", errors="ignore")
        self.port.write(message)
        self.port.flush()
        self.handled_keys.add(person_key)
        self.last_message = f"Request sent for {person_key}"
        return True

    def close(self):
        if self.port is not None:
            self.port.close()


def main():
    if CUSTOM_MODEL.exists():
        model_path = str(CUSTOM_MODEL)
        print(f"Using custom accessibility model: {model_path}")
    elif USE_GENERIC_PERSON_MODEL_IF_CUSTOM_MISSING:
        model_path = GENERIC_MODEL
        print(
            "Custom weights are not installed. Using a generic pretrained model: "
            "person-speed detection may work, but wheelchair/white-cane detection "
            "will not work until the custom model is trained."
        )
    else:
        raise SystemExit(
            f"Custom model not found: {CUSTOM_MODEL}. Train it first or enable the generic model fallback."
        )

    model = YOLO(model_path)
    signal = SignalLink(SERIAL_ENABLED, SERIAL_PORT, SERIAL_BAUD)
    camera = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)
    if not camera.isOpened():
        signal.close()
        raise SystemExit("Could not open webcam. Close other camera apps and check privacy settings.")

    track_memory = {}
    slow_until = {}
    print("Press Q in the video window to quit.")

    try:
        while True:
            success, frame = camera.read()
            if not success:
                print("Could not read a webcam frame.")
                break

            signal.poll()
            now = time.monotonic()
            height, width = frame.shape[:2]
            left = int(width * ROI_LEFT)
            right = int(width * ROI_RIGHT)
            top = int(height * ROI_TOP)
            bottom = int(height * ROI_BOTTOM)
            line_1_y = int(top + (bottom - top) * LINE_1_RATIO)
            line_2_y = int(top + (bottom - top) * LINE_2_RATIO)

            result = model.track(
                frame,
                persist=True,
                tracker="bytetrack.yaml",
                verbose=False,
                conf=CONFIDENCE,
            )[0]

            people = []
            aids = []
            display_items = []
            names = model.names

            if result.boxes is not None and result.boxes.id is not None:
                boxes = result.boxes
                track_ids = boxes.id.int().cpu().tolist()
                coords = boxes.xyxy.cpu().tolist()
                class_ids = boxes.cls.int().cpu().tolist()
                confidences = boxes.conf.cpu().tolist()

                for track_id, xyxy, class_id, confidence in zip(
                    track_ids, coords, class_ids, confidences
                ):
                    x1, y1, x2, y2 = map(int, xyxy)
                    class_name = get_name(names, class_id)
                    foot_x = (x1 + x2) // 2
                    foot_y = y2
                    inside_roi = (
                        left <= foot_x <= right and top <= foot_y <= bottom
                    )
                    if not inside_roi:
                        continue

                    item = {
                        "id": int(track_id),
                        "name": class_name,
                        "box": (x1, y1, x2, y2),
                        "point": (foot_x, foot_y),
                        "confidence": confidence,
                    }
                    display_items.append(item)

                    if class_name == "person":
                        people.append(item)
                    elif class_name in {
                        "wheelchair",
                        "white_cane",
                        "cane",
                        "walking_stick",
                    }:
                        aids.append(item)

            eligible_person_keys = set()
            current_person_ids = set()

            # Estimate walking speed from the time a tracked person's footpoint
            # takes to travel between the two calibrated image lines.
            for person in people:
                track_id = person["id"]
                current_person_ids.add(track_id)
                key = f"P{track_id}"
                y = person["point"][1]
                memory = track_memory.get(track_id)

                if memory is None:
                    track_memory[track_id] = {
                        "last_y": y,
                        "direction": 0,
                        "start_time": None,
                        "last_seen": now,
                    }
                    continue

                previous_y = memory["last_y"]
                direction = memory["direction"]

                if direction == 0:
                    if previous_y < line_1_y <= y:
                        memory["direction"] = 1
                        memory["start_time"] = now
                    elif previous_y > line_2_y >= y:
                        memory["direction"] = -1
                        memory["start_time"] = now
                elif direction == 1 and previous_y < line_2_y <= y:
                    elapsed = now - memory["start_time"]
                    speed = CROSSWALK_DISTANCE_METERS / max(elapsed, 0.001)
                    memory["direction"] = 0
                    memory["start_time"] = None
                    if speed <= SLOW_SPEED_MPS:
                        slow_until[track_id] = now + 5.0
                        print(f"Slow crossing detected for track {track_id}: {speed:.2f} m/s")
                elif direction == -1 and previous_y > line_1_y >= y:
                    elapsed = now - memory["start_time"]
                    speed = CROSSWALK_DISTANCE_METERS / max(elapsed, 0.001)
                    memory["direction"] = 0
                    memory["start_time"] = None
                    if speed <= SLOW_SPEED_MPS:
                        slow_until[track_id] = now + 5.0
                        print(f"Slow crossing detected for track {track_id}: {speed:.2f} m/s")

                memory["last_y"] = y
                memory["last_seen"] = now
                if slow_until.get(track_id, 0) >= now:
                    eligible_person_keys.add(key)

            # Associate a cane/wheelchair box with the nearest overlapping
            # person box so one pedestrian does not produce two separate keys.
            for aid in aids:
                ax1, ay1, ax2, ay2 = aid["box"]
                best_person = None
                best_distance = float("inf")
                aid_cx = (ax1 + ax2) / 2
                aid_cy = (ay1 + ay2) / 2
                for person in people:
                    px1, py1, px2, py2 = person["box"]
                    overlaps = not (
                        ax2 < px1 or ax1 > px2 or ay2 < py1 or ay1 > py2
                    )
                    pcx = (px1 + px2) / 2
                    pcy = (py1 + py2) / 2
                    distance = math.hypot(aid_cx - pcx, aid_cy - pcy)
                    if overlaps and distance < best_distance:
                        best_person = person
                        best_distance = distance

                if best_person is not None:
                    eligible_person_keys.add(f"P{best_person['id']}")
                else:
                    eligible_person_keys.add(f"A{aid['name']}{aid['id']}")

            # Requests are sent only while the controller reports vehicle red.
            for person_key in sorted(eligible_person_keys):
                signal.request_extension(person_key)

            for item in display_items:
                x1, y1, x2, y2 = item["box"]
                label = f"{item['name']} #{item['id']} {item['confidence']:.2f}"
                color = (255, 180, 0) if item["name"] in {
                    "wheelchair", "white_cane", "cane", "walking_stick"
                } else (0, 220, 0)
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                cv2.putText(
                    frame, label, (x1, max(20, y1 - 7)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2
                )

            for track_id in list(track_memory):
                if now - track_memory[track_id]["last_seen"] > 10:
                    del track_memory[track_id]
            for track_id in list(slow_until):
                if slow_until[track_id] < now:
                    del slow_until[track_id]

            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 255), 2)
            cv2.line(frame, (left, line_1_y), (right, line_1_y), (255, 0, 255), 2)
            cv2.line(frame, (left, line_2_y), (right, line_2_y), (255, 0, 255), 2)

            if signal.remaining_ms is None:
                countdown = "--"
            else:
                countdown = str(math.ceil(signal.remaining_ms / 1000))
            extension_text = f"{signal.extensions}/2"
            cv2.putText(
                frame,
                f"Signal: {signal.phase}  Remaining: {countdown}s  Extensions: {extension_text}",
                (10, 28),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                (255, 255, 255),
                2,
            )
            cv2.putText(
                frame,
                signal.last_message[:90],
                (10, 56),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (255, 255, 255),
                1,
            )
            cv2.imshow("Crosswalk accessibility prototype", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        camera.release()
        signal.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()