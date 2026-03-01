def detect_curve_collision_risk(radar_data):
    
    warnings = []
    
    for side in ["left", "right"]:
        
        radar = radar_data.get(side)
        
        if radar:
            
            distance = radar["distance"]
            speed = radar["speed"]
            
            # Time-to-arrival calculation
            if speed > 0:
                
                time_to_arrival = distance / speed
                
                if time_to_arrival < 3:
                    
                    warnings.append(f"{side}_curve_danger")
    
    return warnings
