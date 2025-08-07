import cv2
import numpy as np
import mediapipe as mp
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from comtypes import CLSCTX_ALL
from ctypes import cast, POINTER
import time

class HandVolumeController:
    def __init__(self):
        # Initialize MediaPipe hands
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.5
        )
        self.mp_draw = mp.solutions.drawing_utils
        
        # Initialize volume control for Windows
        self.devices = AudioUtilities.GetSpeakers()
        self.interface = self.devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        self.volume = cast(self.interface, POINTER(IAudioEndpointVolume))
        
        # Get volume range
        self.vol_range = self.volume.GetVolumeRange()
        self.min_vol = self.vol_range[0]
        self.max_vol = self.vol_range[1]
        
        # Gesture control variables
        self.last_gesture_time = 0
        self.gesture_interval = 0.5  # 0.5 seconds between volume changes
        self.volume_increment = 5  # 5% volume change per gesture
        self.current_gesture = "none"
        self.gesture_hold_time = 0.3  # Hold gesture for 0.3 seconds to activate
        self.gesture_start_time = 0
        
        print(f"Volume range: {self.min_vol} to {self.max_vol}")
        
    def map_range(self, value, in_min, in_max, out_min, out_max):
        """Map a value from one range to another"""
        return (value - in_min) * (out_max - out_min) / (in_max - in_min) + out_min
    
    def detect_finger_gesture(self, landmarks):
        """Detect if index finger is pointing up or down"""
        if len(landmarks) < 21:
            return "none"
        
        # Index finger landmarks
        index_mcp = landmarks[5][1:]   # Index finger MCP (base)
        index_tip = landmarks[8][1:]   # Index finger tip
        
        # Middle finger landmarks for comparison
        middle_mcp = landmarks[9][1:]  # Middle finger MCP
        middle_tip = landmarks[12][1:] # Middle finger tip
        
        # Ring finger landmarks for comparison
        ring_mcp = landmarks[13][1:]   # Ring finger MCP
        ring_tip = landmarks[16][1:]   # Ring finger tip
        
        # Pinky finger landmarks for comparison
        pinky_mcp = landmarks[17][1:]  # Pinky finger MCP
        pinky_tip = landmarks[20][1:]  # Pinky finger tip
        
        # Calculate distances from MCP to tip for each finger
        index_length = abs(index_tip[1] - index_mcp[1])
        middle_length = abs(middle_tip[1] - middle_mcp[1])
        ring_length = abs(ring_tip[1] - ring_mcp[1])
        pinky_length = abs(pinky_tip[1] - pinky_mcp[1])
        
        # Check if index finger is the most extended
        index_most_extended = (index_length > middle_length + 15 and 
                              index_length > ring_length + 15 and 
                              index_length > pinky_length + 15)
        
        # Check if other fingers are folded (tips closer to MCP than extended)
        middle_folded = middle_length < index_length * 0.6
        ring_folded = ring_length < index_length * 0.6
        pinky_folded = pinky_length < index_length * 0.6
        
        # Check if index finger is significantly extended
        index_extended = index_length > 40
        
        if index_most_extended and middle_folded and ring_folded and pinky_folded and index_extended:
            # Index finger is pointing - check direction
            finger_vector_y = index_tip[1] - index_mcp[1]
            
            if finger_vector_y < -25:  # Pointing up (tip above MCP)
                return "up"
            elif finger_vector_y > 25:  # Pointing down (tip below MCP)
                return "down"
        
        return "none"
    
    def get_current_volume_percentage(self):
        """Get current volume as percentage"""
        current_vol = self.volume.GetMasterVolumeLevel()
        return self.map_range(current_vol, self.min_vol, self.max_vol, 0, 100)
    
    def set_volume_percentage(self, percentage):
        """Set volume by percentage"""
        percentage = max(0, min(100, percentage))  # Clamp to 0-100
        volume_level = self.map_range(percentage, 0, 100, self.min_vol, self.max_vol)
        self.volume.SetMasterVolumeLevel(volume_level, None)
    
    def process_frame(self, frame):
        """Process video frame for hand detection and gesture-based volume control"""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        
        h, w, c = frame.shape
        current_time = time.time()
        current_volume = self.get_current_volume_percentage()
        
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Draw hand landmarks
                self.mp_draw.draw_landmarks(frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                
                # Get landmark positions
                landmarks = []
                for id, lm in enumerate(hand_landmarks.landmark):
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    landmarks.append([id, cx, cy])
                
                if len(landmarks) >= 21:
                    # Detect gesture
                    detected_gesture = self.detect_finger_gesture(landmarks)
                    
                    # Handle gesture state and timing
                    if detected_gesture != "none":
                        if self.current_gesture != detected_gesture:
                            # New gesture detected
                            self.current_gesture = detected_gesture
                            self.gesture_start_time = current_time
                        elif current_time - self.gesture_start_time >= self.gesture_hold_time:
                            # Gesture held long enough, check if it's time to adjust volume
                            if current_time - self.last_gesture_time >= self.gesture_interval:
                                if detected_gesture == "up":
                                    new_volume = current_volume + self.volume_increment
                                    self.set_volume_percentage(new_volume)
                                    self.last_gesture_time = current_time
                                    print(f"Volume UP: {new_volume:.1f}%")
                                elif detected_gesture == "down":
                                    new_volume = current_volume - self.volume_increment
                                    self.set_volume_percentage(new_volume)
                                    self.last_gesture_time = current_time
                                    print(f"Volume DOWN: {new_volume:.1f}%")
                                
                                # Update current volume for display
                                current_volume = self.get_current_volume_percentage()
                    else:
                        # No gesture detected, reset state
                        self.current_gesture = "none"
                        self.gesture_start_time = 0
                    
                    # Draw gesture indicators
                    index_tip = landmarks[8][1:]  # Index finger tip
                    cv2.circle(frame, tuple(index_tip), 15, (0, 255, 0), cv2.FILLED)
                    
                    # Draw gesture status
                    gesture_color = (0, 255, 0) if detected_gesture != "none" else (255, 255, 255)
                    cv2.putText(frame, f'Gesture: {detected_gesture.upper()}', (50, 50), 
                               cv2.FONT_HERSHEY_SIMPLEX, 1, gesture_color, 2)
                    
                    # Show gesture hold progress
                    if detected_gesture != "none" and self.current_gesture == detected_gesture:
                        hold_progress = min(1.0, (current_time - self.gesture_start_time) / self.gesture_hold_time)
                        progress_width = int(200 * hold_progress)
                        cv2.rectangle(frame, (50, 80), (250, 100), (255, 255, 255), 2)
                        cv2.rectangle(frame, (50, 80), (50 + progress_width, 100), (0, 255, 0), cv2.FILLED)
                        cv2.putText(frame, 'Hold Progress', (50, 75), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        else:
            # No hand detected, reset gesture state
            self.current_gesture = "none"
            self.gesture_start_time = 0
        
        # Always display current volume
        cv2.putText(frame, f'Volume: {current_volume:.1f}%', (50, 130), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        # Draw volume bar
        bar_x, bar_y = 50, 150
        bar_width, bar_height = 200, 20
        filled_width = int(bar_width * current_volume / 100)
        
        cv2.rectangle(frame, (bar_x, bar_y), (bar_x + bar_width, bar_y + bar_height), (255, 255, 255), 2)
        cv2.rectangle(frame, (bar_x, bar_y), (bar_x + filled_width, bar_y + bar_height), (0, 255, 0), cv2.FILLED)
        
        return frame
    
    def run(self):
        """Main loop for video capture and processing"""
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open camera")
            return
        
        print("Hand Gesture Volume Controller Started!")
        print("Instructions:")
        print("- Show your hand to the camera")
        print("- Point index finger UP to increase volume (+5% every 0.5s)")
        print("- Point index finger DOWN to decrease volume (-5% every 0.5s)")
        print("- Keep other fingers folded when pointing")
        print("- Hold gesture for 0.3 seconds to activate")
        print("- Press 'q' to quit")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: Could not read frame")
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Process frame
            frame = self.process_frame(frame)
            
            # Add instructions text
            cv2.putText(frame, "Gesture Volume Control", (250, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(frame, "Point finger UP/DOWN", (300, 400), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
            cv2.putText(frame, "Press 'q' to quit", (320, 450), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            
            # Display frame
            cv2.imshow('Hand Gesture Volume Controller', frame)
            
            # Check for quit
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        # Cleanup
        cap.release()
        cv2.destroyAllWindows()

def main():
    try:
        controller = HandVolumeController()
        controller.run()
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure you have installed all required packages:")
        print("pip install opencv-python mediapipe pycaw comtypes")

if __name__ == "__main__":
    main()