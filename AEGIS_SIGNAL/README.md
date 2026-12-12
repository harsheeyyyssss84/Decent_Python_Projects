## Accessible Crosswalk Timing Prototype

This folder contains the full source-code pipeline for a tabletop prototype:

1. A laptop webcam captures the crossing area.
2. A YOLO detector tracks people and, after custom training, wheelchairs and
   white canes.
3. The program estimates a person's crossing speed between two marked lines.
4. Python sends a unique track key to the ESP32-CAM over USB-to-TTL serial.
5. The ESP32-CAM controls red/green LEDs, accepts at most two six-second
   extensions during each vehicle-red phase, and reports its countdown.

This is a learning prototype. It does not control a real traffic signal. It
does not infer age or blindness. Slow crossing speed is used as a configurable
proxy for needing extra time; a white-cane detection means only that the model
detected a cane-like object.

## Files

- vision_controller.py — webcam, object tracking, speed estimate, serial
  requests, and signal/countdown display.
- train_detector.py — fine-tunes a small pretrained YOLO detector.
- dataset.yaml.example — required three-class training data configuration.
- requirements.txt — Python dependencies.
- CrosswalkController/CrosswalkController.ino — ESP32-CAM firmware.

## A. Python setup

In VS Code, open this folder. Open **Terminal → New Terminal** and run:

- powershell
py -m pip install -r requirements.txt

Ultralytics documents custom training through a dataset YAML and a pretrained
YOLO model. A trained model is not included here because its weights must be
learned from labeled examples of your target objects.

## B. Prepare and train the custom detector

The generic pretrained fallback can detect people and is useful for trying the
slow-speed feature. It does not have the project-specific wheelchair and
white-cane classes. Those features require training:

1. Prepare varied images from the intended camera angle and lighting. Include
   examples of people, wheelchairs, white canes, and scenes with none of these.
   Use images you have permission to use.
2. Annotate each bounding box in YOLO detection format. Each object line in a
   label text file is:

   class_id x_center y_center width height

   Coordinates are normalized from 0 to 1. Class IDs must be exactly:
   0=person, 1=wheelchair, 2=white_cane.
3. Arrange files like this:

   - text
   dataset/
     images/
       train/
       val/
     labels/
       train/
       val/

   Each image must have a same-named .txt annotation file in the matching
   labels folder. Images with no target objects should have an empty label file.
4. Copy the example config and edit the dataset root path:

   - powershell
   Copy-Item dataset.yaml.example dataset.yaml
   notepad dataset.yaml

5. From this project folder, start training:

   - powershell
   py train_detector.py

   CPU training may take a long time. When it succeeds, the script copies the
   trained weights to models/accessibility_best.pt.

Training code alone cannot make these classes accurate; the resulting model
must be evaluated with test images from the actual camera setup.

## C. Run the camera and simulated signal

The project defaults to a safe, hardware-free simulation. In
vision_controller.py, leave:

- python
SERIAL_ENABLED = False

Run:

powershell
py vision_controller.py

With no custom weights present, it downloads/uses the generic pretrained
person model. The Python window simulates the LED timing, displays a countdown,
and reports a simulated +6-second extension when an eligible event occurs
during simulated red. It cannot demonstrate wheelchair or white-cane
recognition until the custom weights have been trained.

### Speed calibration

Place the camera so the crossing path goes from top to bottom or bottom to top
in the image. The two magenta lines are the virtual timing lines. Measure the
real distance between those lines along the walking path and set
CROSSWALK_DISTANCE_METERS accordingly. Set SLOW_SPEED_MPS to the project's
chosen threshold. The code computes distance divided by time between lines.
Perspective and camera angle affect accuracy, so keep the camera fixed and
validate with known walking times.

The code uses track IDs for deduplication, not facial recognition. It requests
at most once per track ID during a Python run, associates a detected cane or
wheelchair with a nearby person when possible, and the controller rejects a
duplicate key within each red phase. If a person is fully occluded, leaves and
returns, the tracker can assign a new ID; exact real-person deduplication is
not guaranteed by this non-biometric design. Python's de-duplication lasts for
the current program run; restarting Python resets its tracker IDs and memory.

## D. Compile and upload the ESP32-CAM sketch

1. In Arduino IDE, open CrosswalkController/CrosswalkController.ino.
2. Select **AI Thinker ESP32-CAM** in **Tools → Board**.
3. Click **Verify** to compile. This does not require the board to be connected.
4. Upload only after obtaining a compatible USB-to-TTL adapter and verifying
   its markings and voltage levels.

The firmware expects Python lines in the form REQ,P42 at 115200 baud. It
reports lines such as STATUS,RED,9800,1,3; Python displays the current
vehicle-signal phase, remaining seconds, and accepted-extension count. When
hardware is connected, the red LED remains on for the base red time plus any
accepted extensions.

## E. Connect hardware later

The sketch assigns GPIO13 to the red LED and GPIO14 to the green LED, with a
series resistor for each LED. It assumes the microSD slot is unused. Confirm
the exact board pin labels before wiring.

The USB-to-TTL adapter must use 3.3 V UART logic for TX/RX and provide a
separate suitable 5 V supply path for the ESP32-CAM. Never connect a 5 V UART
signal to an ESP32 input. After wiring and uploading, set SERIAL_ENABLED=True
in vision_controller.py and replace COM5 with the adapter's COM port.
Close Arduino IDE's Serial Monitor while Python uses that COM port.
