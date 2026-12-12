"""Laptop webcam motion detector for the crosswalk timing prototype.

Runs on Windows. It detects movement in a configurable region and sends one
single-character X request over USB serial for each motion event. With
SERIAL_ENABLED=False it runs in dry-run mode and needs no ESP32 connection.

This is motion detection only. It does not identify people, age, wheelchairs,
canes, or blindness.
"""

import time

import cv2

try:
    import serial
except ImportError:
    serial = None


# ---------- Settings to adjust ----------
CAMERA_INDEX = 0

# Set this True only after the USB-to-TTL adapter is wired and tested.
SERIAL_ENABLED = False
SERIAL_PORT = "COM5"  # Replace with the actual Windows COM port later.
SERIAL_BAUD = 115200

# Region of interest as fractions of the webcam image (0.0 through 1.0).
ROI_LEFT = 0.20
ROI_RIGHT = 0.80
ROI_TOP = 0.35
ROI_BOTTOM = 0.95

# Motion sensitivity. Raise these values if lighting changes trigger events;
# lower them slightly if ordinary hand/person movement is missed.
MOTION_THRESHOLD = 0.025
MIN_CHANGED_PIXELS = 500

# Require motion to persist before an event, then wait for quiet before rearm.
MOTION_HOLD_SECONDS = 0.15
QUIET_TO_REARM_SECONDS = 1.5
# ----------------------------------------


def main():
    board = None
    camera = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)

    if not camera.isOpened():
        raise SystemExit(
            "Could not open webcam. Close other camera apps and check Windows camera permissions."
        )

    if SERIAL_ENABLED:
        if serial is None:
            camera.release()
            raise SystemExit(
                "pySerial is missing. Install it with: py -m pip install pyserial"
            )
        try:
            board = serial.Serial(
                SERIAL_PORT,
                SERIAL_BAUD,
                timeout=0.1,
                write_timeout=1,
            )
            # Some USB-to-TTL adapters reset the board when the COM port opens.
            time.sleep(2)
            board.reset_input_buffer()
            print(f"Serial connected on {SERIAL_PORT} at {SERIAL_BAUD} baud.")
        except serial.SerialException as exc:
            camera.release()
            raise SystemExit(f"Could not open {SERIAL_PORT}: {exc}")
    else:
        print("DRY RUN: no serial commands will be sent to the ESP32-CAM.")

    previous_gray = None
    motion_started_at = None
    quiet_started_at = None
    event_latched = False
    event_count = 0

    print("Motion detector running. Press Q in the video window to quit.")

    try:
        while True:
            success, frame = camera.read()
            if not success:
                print("Could not read a webcam frame.")
                break

            height, width = frame.shape[:2]
            left = int(width * ROI_LEFT)
            right = int(width * ROI_RIGHT)
            top = int(height * ROI_TOP)
            bottom = int(height * ROI_BOTTOM)

            roi = frame[top:bottom, left:right]
            gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (9, 9), 0)

            motion_pixels = 0
            if previous_gray is not None:
                difference = cv2.absdiff(previous_gray, gray)
                _, motion_mask = cv2.threshold(
                    difference, 25, 255, cv2.THRESH_BINARY
                )
                motion_pixels = cv2.countNonZero(motion_mask)
            previous_gray = gray

            roi_pixels = max(roi.shape[0] * roi.shape[1], 1)
            motion_fraction = motion_pixels / roi_pixels
            moving_now = (
                motion_pixels >= MIN_CHANGED_PIXELS
                and motion_fraction >= MOTION_THRESHOLD
            )

            now = time.monotonic()

            if moving_now:
                quiet_started_at = None
                if motion_started_at is None:
                    motion_started_at = now

                if (
                    not event_latched
                    and now - motion_started_at >= MOTION_HOLD_SECONDS
                ):
                    event_latched = True
                    event_count += 1
                    print(f"Motion event {event_count}")

                    if board is not None:
                        board.write(b"X")
                        board.flush()
                        print("Sent X request to ESP32-CAM.")
                    else:
                        print("Dry run: would send X request to ESP32-CAM.")
            else:
                motion_started_at = None
                if event_latched:
                    if quiet_started_at is None:
                        quiet_started_at = now
                    elif now - quiet_started_at >= QUIET_TO_REARM_SECONDS:
                        event_latched = False
                        quiet_started_at = None
                        print("Area clear; detector rearmed.")

            if event_latched:
                label = f"Event {event_count} active"
                color = (0, 0, 255)
            elif moving_now:
                label = "Checking movement..."
                color = (0, 165, 255)
            else:
                label = "Ready"
                color = (0, 255, 0)

            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.putText(
                frame,
                f"{label} | changed pixels: {motion_pixels}",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                color,
                2,
            )
            cv2.imshow("Crosswalk motion detector", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        camera.release()
        if board is not None:
            board.close()
        cv2.destroyAllWindows()
        print("Motion detector stopped.")


if __name__ == "__main__":
    main()