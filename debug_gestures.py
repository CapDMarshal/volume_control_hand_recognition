"""
Debug script to analyze gesture detection in detail
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def debug_gesture_detection():
    from handrecognition import HandVolumeController
    
    controller = HandVolumeController()
    
    # Simple test data for pointing down
    pointing_down_landmarks = [
        [0, 100, 200],   # Wrist
        [1, 110, 190], [2, 120, 180], [3, 130, 170], [4, 140, 160],  # Thumb
        [5, 105, 180],   # Index MCP (base)
        [6, 105, 200],   # Index PIP
        [7, 105, 220],   # Index DIP
        [8, 105, 250],   # Index tip (pointing down - much lower than MCP)
        [9, 115, 180],   # Middle MCP
        [10, 115, 175], [11, 115, 173], [12, 115, 170],  # Middle folded
        [13, 125, 180],  # Ring MCP
        [14, 125, 175], [15, 125, 173], [16, 125, 170],  # Ring folded
        [17, 135, 180],  # Pinky MCP
        [18, 135, 175], [19, 135, 173], [20, 135, 170],  # Pinky folded
    ]
    
    # Manual calculation to debug
    index_mcp = pointing_down_landmarks[5][1:]   # [105, 180]
    index_tip = pointing_down_landmarks[8][1:]   # [105, 250]
    middle_mcp = pointing_down_landmarks[9][1:]  # [115, 180]
    middle_tip = pointing_down_landmarks[12][1:] # [115, 170]
    ring_mcp = pointing_down_landmarks[13][1:]   # [125, 180]
    ring_tip = pointing_down_landmarks[16][1:]   # [125, 170]
    pinky_mcp = pointing_down_landmarks[17][1:]  # [135, 180]
    pinky_tip = pointing_down_landmarks[20][1:]  # [135, 170]
    
    # Calculate lengths
    index_length = abs(index_tip[1] - index_mcp[1])  # abs(250 - 180) = 70
    middle_length = abs(middle_tip[1] - middle_mcp[1])  # abs(170 - 180) = 10
    ring_length = abs(ring_tip[1] - ring_mcp[1])    # abs(170 - 180) = 10
    pinky_length = abs(pinky_tip[1] - pinky_mcp[1]) # abs(170 - 180) = 10
    
    print("Debug Analysis for Pointing DOWN gesture:")
    print("=" * 50)
    print(f"Index finger length: {index_length}")
    print(f"Middle finger length: {middle_length}")
    print(f"Ring finger length: {ring_length}")
    print(f"Pinky finger length: {pinky_length}")
    
    # Check conditions
    index_most_extended = (index_length > middle_length + 15 and 
                          index_length > ring_length + 15 and 
                          index_length > pinky_length + 15)
    print(f"Index most extended: {index_most_extended}")
    
    middle_folded = middle_length < index_length * 0.6
    ring_folded = ring_length < index_length * 0.6
    pinky_folded = pinky_length < index_length * 0.6
    print(f"Middle folded: {middle_folded} ({middle_length} < {index_length * 0.6})")
    print(f"Ring folded: {ring_folded} ({ring_length} < {index_length * 0.6})")
    print(f"Pinky folded: {pinky_folded} ({pinky_length} < {index_length * 0.6})")
    
    index_extended = index_length > 40
    print(f"Index extended: {index_extended} ({index_length} > 40)")
    
    finger_vector_y = index_tip[1] - index_mcp[1]  # 250 - 180 = 70
    print(f"Finger vector Y: {finger_vector_y}")
    
    pointing_down = finger_vector_y > 25
    print(f"Pointing down: {pointing_down} ({finger_vector_y} > 25)")
    
    # Test the actual function
    result = controller.detect_finger_gesture(pointing_down_landmarks)
    print(f"\nActual function result: {result}")
    
    all_conditions = index_most_extended and middle_folded and ring_folded and pinky_folded and index_extended
    print(f"All conditions met: {all_conditions}")
    
    if all_conditions and pointing_down:
        print("Should return: down")
    elif all_conditions and finger_vector_y < -25:
        print("Should return: up")
    else:
        print("Should return: none")

if __name__ == "__main__":
    debug_gesture_detection()
