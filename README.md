# Tello Drone Control (Python)

This project demonstrates basic control of a DJI Tello drone using **Python**
and the **djitellopy** library.  
It includes examples for takeoff and landing, camera streaming, and real-time
keyboard-based movement control.

---

## Requirements

- Python 3.8+
- DJI Tello drone
- djitellopy
- pygame
- opencv-python

Install the required packages:

```bash
pip install djitellopy pygame opencv-python
```
---
# Script Overview
### Takeoff Test Script

This script performs a simple functionality test of the drone.

Behavior:
- Connects to the Tello drone
- Reads and prints the battery level
- Takes off
- Waits for 3 seconds
- Lands safely

### Stream.py
This script is useful for confirming that communication with the drone works
correctly before attempting more complex control.
Camera Streaming Script

This script is responsible for displaying the live camera feed from the drone.
Behavior:
- Connects to the drone 
- Enables the video stream 
- Continuously reads camera frames 
- Displays the video feed in a window

This script is useful for testing video transmission and camera performance.
Movement and Streaming Controller

### move.py
This script combines keyboard control and live video streaming.
Behavior:
- Connects to the drone 
- Starts the video stream 
- Reads keyboard input using pygame 
- Sends continuous RC (remote control) commands to the drone 
- Displays the live camera feed 
- Allows safe takeoff and landing

Keyboard Controls:
- Arrow Keys – Move forward, backward, left, right 
- W / S – Move up / down 
- A / D – Rotate left / right 
- SPACE – Takeoff 
- L – Land
 ---
### Safety Notes

- Always fly in an open and obstacle-free area 
- Keep the drone within line of sight 
- Ensure the battery level is above 20% 
- Be prepared to land immediately if unexpected behavior occurs

### Disclaimer

You are responsible for operating the drone safely and legally.
Use this project at your own risk.