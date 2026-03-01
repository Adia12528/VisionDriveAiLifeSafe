import random
import time

class RadarSimulator:
    
    def __init__(self):
        
        print("Radar Simulator Initialized")
        
        self.last_detection_time = time.time()
    
    
    def get_detection(self):
        
        current_time = time.time()
        
        if current_time - self.last_detection_time > 2:
            
            self.last_detection_time = current_time
            
            return {
                "distance": round(random.uniform(2, 20), 2),
                "speed": round(random.uniform(0, 15), 2),
                "angle": round(random.uniform(-45, 45), 2),
                "source": "radar"
            }
        
        return None
