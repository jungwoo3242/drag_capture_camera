# drag_capture_camera
Capture any region of a live webcam feed by mouse drag (Python, OpenCV)
<img width="640" height="575" alt="demo" src="https://github.com/user-attachments/assets/3a8fba93-e23a-48dc-b294-c02b4c1ddd38" />
## Features
- Live webcam view
- Drag with the mouse to select a region (yellow box while dragging)
- On release, the region is captured, shown in a separate window, and saved as capture_0.png, capture_1.png, ...

## Usage
pip install opencv-python numpy
python drag_capture_camera.py

- Mouse drag: capture region
- ESC: quit
