"""
Test script to verify that all required packages are installed correctly
"""

def test_imports():
    """Test if all required packages can be imported"""
    try:
        import cv2
        print("✓ OpenCV imported successfully")
        print(f"  OpenCV version: {cv2.__version__}")
    except ImportError as e:
        print("✗ OpenCV import failed:", e)
        return False
    
    try:
        import numpy as np
        print("✓ NumPy imported successfully")
        print(f"  NumPy version: {np.__version__}")
    except ImportError as e:
        print("✗ NumPy import failed:", e)
        return False
    
    try:
        import mediapipe as mp
        print("✓ MediaPipe imported successfully")
        print(f"  MediaPipe version: {mp.__version__}")
    except ImportError as e:
        print("✗ MediaPipe import failed:", e)
        return False
    
    try:
        from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
        print("✓ Pycaw imported successfully")
    except ImportError as e:
        print("✗ Pycaw import failed:", e)
        return False
    
    try:
        from comtypes import CLSCTX_ALL
        print("✓ Comtypes imported successfully")
    except ImportError as e:
        print("✗ Comtypes import failed:", e)
        return False
    
    return True

def test_camera():
    """Test if camera is accessible"""
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print("✓ Camera is working")
                cap.release()
                return True
            else:
                print("✗ Camera opened but cannot read frames")
                cap.release()
                return False
        else:
            print("✗ Cannot open camera")
            return False
    except Exception as e:
        print("✗ Camera test failed:", e)
        return False

def test_audio():
    """Test if audio system is accessible"""
    try:
        from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
        from comtypes import CLSCTX_ALL
        from ctypes import cast, POINTER
        
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = cast(interface, POINTER(IAudioEndpointVolume))
        
        # Test getting current volume
        current_volume = volume.GetMasterVolumeLevel()
        vol_range = volume.GetVolumeRange()
        
        print("✓ Audio system is accessible")
        print(f"  Current volume level: {current_volume:.2f}")
        print(f"  Volume range: {vol_range[0]:.2f} to {vol_range[1]:.2f}")
        return True
    except Exception as e:
        print("✗ Audio system test failed:", e)
        return False

def main():
    print("Hand Recognition Volume Controller - System Test")
    print("=" * 50)
    
    print("\n1. Testing package imports...")
    imports_ok = test_imports()
    
    print("\n2. Testing camera access...")
    camera_ok = test_camera()
    
    print("\n3. Testing audio system access...")
    audio_ok = test_audio()
    
    print("\n" + "=" * 50)
    if imports_ok and camera_ok and audio_ok:
        print("✓ All tests passed! You can run the main application.")
    else:
        print("✗ Some tests failed. Please check the errors above.")
        if not imports_ok:
            print("  - Install missing packages: pip install -r requirements.txt")
        if not camera_ok:
            print("  - Check camera connection and permissions")
        if not audio_ok:
            print("  - Try running as administrator or check audio permissions")

if __name__ == "__main__":
    main()
