import cv2

# 0 usually means the laptop's built-in webcam.
camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not camera.isOpened():
    print("Could not open camera 0.")
    print("Close apps that may be using the camera, then try again.")
    raise SystemExit

print("Webcam is working. Press Q in the video window to close it.")

while True:
    success, frame = camera.read()
    frame = cv2.flip(frame, 1)

    if not success:
        print("The camera opened, but no video frame was received.")
        break

    cv2.imshow("Laptop webcam test", frame)

    # Press Q while the video window is selected to stop.
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
print("Webcam test finished.")