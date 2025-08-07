# Hand Gesture Volume Controller

A Python application that uses hand gesture recognition to control system volume on Windows 11 through OpenCV and MediaPipe.

## Features

- Real-time hand detection using MediaPipe
- Gesture-based volume control using finger pointing
- **Index finger UP** = Increase volume (+5% every 0.5 seconds)
- **Index finger DOWN** = Decrease volume (-5% every 0.5 seconds)
- Visual feedback with volume bar, percentage, and gesture status
- Works with Windows 11 audio system

## Requirements

- Python 3.7+
- Windows 11 (or Windows 10)
- Webcam
- Required Python packages (see requirements.txt)

## Installation

1. Clone or download this project
2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```bash
   python main.py
   ```

2. Position your hand in front of the camera
3. Control volume with gestures:
   - **Point index finger UP** (other fingers folded) = Increase volume
   - **Point index finger DOWN** (other fingers folded) = Decrease volume
   - **Hold gesture for 0.3 seconds** to activate volume change
   - **Volume changes by 5%** every 0.5 seconds while holding gesture

4. Press 'q' to quit the application

## How it Works

1. **Hand Detection**: Uses MediaPipe to detect hand landmarks in real-time
2. **Gesture Recognition**: Analyzes finger positions to detect pointing gestures
3. **Gesture Validation**: Ensures index finger is extended while other fingers are folded
4. **Hold Detection**: Requires gesture to be held for 0.3 seconds before activation
5. **Timed Volume Changes**: Adjusts volume by 5% every 0.5 seconds while gesture is maintained
6. **Visual Feedback**: Displays gesture status, hold progress, and current volume

## Gesture Guide

### Volume UP Gesture
- Extend index finger pointing upward
- Keep middle, ring, and pinky fingers folded
- Hold position for 0.3 seconds to start volume increase
- Volume increases by 5% every 0.5 seconds while held

### Volume DOWN Gesture  
- Extend index finger pointing downward
- Keep middle, ring, and pinky fingers folded
- Hold position for 0.3 seconds to start volume decrease
- Volume decreases by 5% every 0.5 seconds while held

## Troubleshooting

### Camera Issues
- Ensure your webcam is connected and not being used by another application
- Try changing the camera index in `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)` or `cv2.VideoCapture(2)`

### Permission Issues
- Run the script as administrator if you encounter audio device access issues
- Make sure Windows allows the application to access your microphone/camera

### Package Installation Issues
- Try upgrading pip: `python -m pip install --upgrade pip`
- Install packages individually if bulk installation fails
- For MediaPipe issues on older systems, try: `pip install mediapipe-silicon` (for Apple Silicon) or check MediaPipe documentation

## Customization

You can adjust the following parameters in the code:

- **Distance Range**: Modify `min_distance` and `max_distance` in the `process_frame` method
- **Detection Confidence**: Adjust `min_detection_confidence` and `min_tracking_confidence` in the constructor
- **Hand Count**: Change `max_num_hands` to detect multiple hands
- **Visual Elements**: Customize colors, text positions, and UI elements

## Dependencies

- **opencv-python**: Computer vision and camera handling
- **numpy**: Numerical computations
- **mediapipe**: Hand detection and tracking
- **pycaw**: Windows audio control
- **comtypes**: COM interface for Windows APIs

## License

This project is open source and available under the MIT License.
