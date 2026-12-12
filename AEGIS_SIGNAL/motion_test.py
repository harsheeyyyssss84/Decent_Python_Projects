# import cv2

# CAMERA_INDEX = 0

# # This first test region covers the middle/lower portion of the image.
# # We will adjust it to match your model's crosswalk in the next step.
# ROI_LEFT = 0.20
# ROI_RIGHT = 0.80
# ROI_TOP = 0.35
# ROI_BOTTOM = 0.95

# # Minimum proportion of changed pixels needed to show "MOTION".
# MOTION_THRESHOLD = 0.025
# MIN_CHANGED_PIXELS = 500

# camera = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)

# if not camera.isOpened():
#     raise SystemExit(
#         "Could not open camera. Close other camera apps and check Windows camera privacy settings."
#     )

# previous_gray = None

# print("Motion test running. Move through the green box.")
# print("Press Q in the video window to quit.")

# while True:
#     success, frame = camera.read()
#     frame = cv2.flip(frame, 1)

#     if not success:
#         print("Could not read a frame from the camera.")
#         break

#     height, width = frame.shape[:2]

#     left = int(width * ROI_LEFT)
#     right = int(width * ROI_RIGHT)
#     top = int(height * ROI_TOP)
#     bottom = int(height * ROI_BOTTOM)

#     roi = frame[top:bottom, left:right]
#     gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
#     gray = cv2.GaussianBlur(gray, (9, 9), 0)

#     motion_pixels = 0

#     if previous_gray is not None:
#         difference = cv2.absdiff(previous_gray, gray)
#         _, motion_mask = cv2.threshold(
#             difference, 25, 255, cv2.THRESH_BINARY
#         )
#         motion_pixels = cv2.countNonZero(motion_mask)

#     previous_gray = gray

#     roi_pixel_count = roi.shape[0] * roi.shape[1]
#     motion_fraction = motion_pixels / max(roi_pixel_count, 1)

#     moving = (
#         motion_pixels >= MIN_CHANGED_PIXELS
#         and motion_fraction >= MOTION_THRESHOLD
#     )

#     # Green box means the area being checked.
#     box_color = (0, 0, 255) if moving else (0, 255, 0)
#     cv2.rectangle(frame, (left, top), (right, bottom), box_color, 2)

#     label = "MOTION" if moving else "No motion"
#     cv2.putText(
#         frame,
#         f"{label} | changed pixels: {motion_pixels}",
#         (10, 30),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         0.7,
#         box_color,
#         2,
#     )

#     cv2.imshow("Crosswalk motion test", frame)

#     if cv2.waitKey(1) & 0xFF == ord("q"):
#         break

# camera.release()
# cv2.destroyAllWindows()
# print("Motion test finished.")

# --------------------------------------------------------------------------------------------

import cv2

CAMERA_INDEX = 0

# The rectangle to monitor, expressed as a fraction of the image size.
# Adjust these values to cover your model's crosswalk in the preview.
ROI_LEFT = 0.20
ROI_RIGHT = 0.80
ROI_TOP = 0.35
ROI_BOTTOM = 0.95

# Tune these after observing the preview.
MOTION_THRESHOLD = 0.025
MIN_CHANGED_PIXELS = 500

# Number of consecutive moving frames before reporting an event.
MOVING_FRAMES_TO_TRIGGER = 3

# At 30 frames per second, 45 quiet frames is about 1.5 seconds.
# The detector must be quiet this long before another event can be reported.
QUIET_FRAMES_TO_REARM = 45

camera = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)

if not camera.isOpened():
    raise SystemExit(
        "Could not open camera. Close other camera apps and check Windows camera privacy settings."
    )

previous_gray = None
moving_frames = 0
quiet_frames = 0
event_latched = False
event_count = 0

print("Motion event test running.")
print("Move through the rectangle; press Q in the video window to quit.")

while True:
    success, frame = camera.read()

    if not success:
        print("Could not read a frame from the camera.")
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

    roi_pixel_count = roi.shape[0] * roi.shape[1]
    motion_fraction = motion_pixels / max(roi_pixel_count, 1)

    moving_now = (
        motion_pixels >= MIN_CHANGED_PIXELS
        and motion_fraction >= MOTION_THRESHOLD
    )

    if moving_now:
        moving_frames += 1
        quiet_frames = 0
    else:
        moving_frames = 0
        if event_latched:
            quiet_frames += 1

    # Report once after movement is detected for several frames.
    if not event_latched and moving_frames >= MOVING_FRAMES_TO_TRIGGER:
        event_latched = True
        event_count += 1
        print(f"Motion event {event_count}")

    # Rearm only after a sustained quiet period.
    if event_latched and quiet_frames >= QUIET_FRAMES_TO_REARM:
        event_latched = False
        quiet_frames = 0
        print("Area is clear; ready for another motion event.")

    if event_latched:
        label = f"Event {event_count} active"
        box_color = (0, 0, 255)
    elif moving_now:
        label = "Checking movement..."
        box_color = (0, 165, 255)
    else:
        label = "Ready"
        box_color = (0, 255, 0)

    cv2.rectangle(frame, (left, top), (right, bottom), box_color, 2)
    cv2.putText(
        frame,
        f"{label} | changed pixels: {motion_pixels}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        box_color,
        2,
    )

    cv2.imshow("Crosswalk motion event test", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
print("Motion event test finished.")