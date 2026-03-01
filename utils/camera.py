import cv2
from config import CAMERA_INDEX

def initialize_camera():
    
    print("Initializing camera...")
    
    cap = cv2.VideoCapture(CAMERA_INDEX)
    
    if not cap.isOpened():
        
        raise Exception("ERROR: Camera not found or cannot be opened.")
    
    # Set camera resolution (optional but recommended)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    
    print("Camera initialized successfully.")
    
    return cap
