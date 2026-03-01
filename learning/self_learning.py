import os
import cv2
import time
from config import EVENT_SAVE_THRESHOLD


# Folder where events will be saved
EVENT_FOLDER = "events"


# Create folder if it doesn't exist
if not os.path.exists(EVENT_FOLDER):
    
    os.makedirs(EVENT_FOLDER)
    
    print("Created events folder for self-learning.")


def save_event(frame, risk_score):
    
    # Only save high-risk events
    
    if risk_score >= EVENT_SAVE_THRESHOLD:
        
        timestamp = int(time.time())
        
        filename = f"{EVENT_FOLDER}/event_{timestamp}.jpg"
        
        cv2.imwrite(filename, frame)
        
        print(f"Self-learning event saved: {filename}")

def save_curve_event(radar_data):
    
    filename = f"events/curve_event_{int(time.time())}.txt"
    
    with open(filename, "w") as f:
        
        f.write(str(radar_data))

