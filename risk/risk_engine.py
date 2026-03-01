import time
import math

previous_positions = {}

def calculate_camera_risk(object_id, x1, y1, x2, y2):
    
    current_time = time.time()
    
    center_x = (x1 + x2) / 2
    center_y = (y1 + y2) / 2
    
    object_height = y2 - y1
    
    if object_height <= 0:
        object_height = 1
    
    distance = 1000 / object_height
    
    speed = 0
    
    if object_id in previous_positions:
        
        px, py, pt, pd = previous_positions[object_id]
        
        dx = center_x - px
        dy = center_y - py
        
        dt = current_time - pt
        
        if dt > 0:
            speed = math.sqrt(dx*dx + dy*dy) / dt
    
    previous_positions[object_id] = (
        center_x,
        center_y,
        current_time,
        distance
    )
    
    
    risk_score = int((100 / distance) + (speed * 0.5))
    
    risk_score = max(0, min(100, risk_score))
    
    
    return {
        "risk_score": risk_score,
        "distance": distance,
        "speed": speed,
        "source": "camera"
    }


def calculate_radar_risk(distance, speed):
    
    if distance < 3:
        return 100
    
    elif distance < 6:
        return 80
    
    elif distance < 10:
        return 60
    
    else:
        return 30
