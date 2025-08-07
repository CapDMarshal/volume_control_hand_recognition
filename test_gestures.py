"""
Demo script to test gesture detection logic
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Mock landmarks for testing gesture detection
def test_gesture_detection():
    # Import the main class
    from handrecognition import HandVolumeController
    
    controller = HandVolumeController()
    
    # Test landmarks for pointing up gesture
    # These represent a hand with index finger pointing up
    pointing_up_landmarks = [
        [0, 100, 200],   # Wrist
        [1, 110, 190],   # Thumb CMC
        [2, 120, 180],   # Thumb MCP  
        [3, 130, 170],   # Thumb IP
        [4, 140, 160],   # Thumb tip
        [5, 105, 180],   # Index MCP (base)
        [6, 105, 160],   # Index PIP
        [7, 105, 140],   # Index DIP
        [8, 105, 110],   # Index tip (pointing up - much higher than MCP)
        [9, 115, 180],   # Middle MCP
        [10, 115, 185],  # Middle PIP (folded)
        [11, 115, 187],  # Middle DIP (folded)
        [12, 115, 190],  # Middle tip (folded - close to MCP)
        [13, 125, 180],  # Ring MCP
        [14, 125, 185],  # Ring PIP (folded)
        [15, 125, 187],  # Ring DIP (folded)
        [16, 125, 190],  # Ring tip (folded - close to MCP)
        [17, 135, 180],  # Pinky MCP
        [18, 135, 185],  # Pinky PIP (folded)
        [19, 135, 187],  # Pinky DIP (folded)
        [20, 135, 190],  # Pinky tip (folded - close to MCP)
    ]
    
    # Test landmarks for pointing down gesture
    pointing_down_landmarks = [
        [0, 100, 200],   # Wrist
        [1, 110, 190],   # Thumb CMC
        [2, 120, 180],   # Thumb MCP  
        [3, 130, 170],   # Thumb IP
        [4, 140, 160],   # Thumb tip
        [5, 105, 180],   # Index MCP (base)
        [6, 105, 200],   # Index PIP
        [7, 105, 220],   # Index DIP
        [8, 105, 250],   # Index tip (pointing down - much lower than MCP)
        [9, 115, 180],   # Middle MCP
        [10, 115, 175],  # Middle PIP (folded)
        [11, 115, 173],  # Middle DIP (folded)
        [12, 115, 170],  # Middle tip (folded - close to MCP)
        [13, 125, 180],  # Ring MCP
        [14, 125, 175],  # Ring PIP (folded)
        [15, 125, 173],  # Ring DIP (folded)
        [16, 125, 170],  # Ring tip (folded - close to MCP)
        [17, 135, 180],  # Pinky MCP
        [18, 135, 175],  # Pinky PIP (folded)
        [19, 135, 173],  # Pinky DIP (folded)
        [20, 135, 170],  # Pinky tip (folded - close to MCP)
    ]
    
    # Test landmarks for no gesture (neutral hand - all fingers partially extended)
    neutral_landmarks = [
        [0, 100, 200],   # Wrist
        [1, 110, 190],   # Thumb CMC
        [2, 120, 180],   # Thumb MCP  
        [3, 130, 170],   # Thumb IP
        [4, 140, 160],   # Thumb tip
        [5, 105, 180],   # Index MCP
        [6, 105, 175],   # Index PIP
        [7, 105, 170],   # Index DIP
        [8, 105, 165],   # Index tip (only slightly extended)
        [9, 115, 180],   # Middle MCP
        [10, 115, 175],  # Middle PIP
        [11, 115, 170],  # Middle DIP
        [12, 115, 165],  # Middle tip (similar extension to index)
        [13, 125, 180],  # Ring MCP
        [14, 125, 175],  # Ring PIP
        [15, 125, 170],  # Ring DIP
        [16, 125, 165],  # Ring tip (similar extension)
        [17, 135, 180],  # Pinky MCP
        [18, 135, 175],  # Pinky PIP
        [19, 135, 170],  # Pinky DIP
        [20, 135, 165],  # Pinky tip (similar extension)
    ]
    
    print("Testing Gesture Detection:")
    print("=" * 40)
    
    # Test each gesture with debug info
    print("\n1. Testing POINTING UP gesture:")
    result1 = controller.detect_finger_gesture(pointing_up_landmarks)
    print(f"   Result: {result1}")
    
    print("\n2. Testing POINTING DOWN gesture:")
    result2 = controller.detect_finger_gesture(pointing_down_landmarks)
    print(f"   Result: {result2}")
    
    print("\n3. Testing NEUTRAL hand gesture:")
    result3 = controller.detect_finger_gesture(neutral_landmarks)
    print(f"   Result: {result3}")
    
    print("\n" + "=" * 40)
    print("Expected results: up, down, none")
    print(f"Actual results:   {result1}, {result2}, {result3}")
    
    if result1 == "up" and result2 == "down" and result3 == "none":
        print("✓ All gesture tests passed!")
    else:
        print("✗ Some gesture tests failed")
        
        # Debug information
        print("\nDebug Information:")
        if result1 != "up":
            print(f"  - UP gesture failed: expected 'up', got '{result1}'")
        if result2 != "down":
            print(f"  - DOWN gesture failed: expected 'down', got '{result2}'")
        if result3 != "none":
            print(f"  - NEUTRAL gesture failed: expected 'none', got '{result3}'")

if __name__ == "__main__":
    test_gesture_detection()
