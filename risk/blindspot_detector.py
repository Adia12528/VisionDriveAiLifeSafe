def detect_blindspot_threat(radar_data):
    
    threats = []
    
    if radar_data["left"]:
        
        distance = radar_data["left"]["distance"]
        angle = radar_data["left"]["angle"]
        
        if distance < 15 and angle < -10:
            
            threats.append("left_blindspot")
    
    
    if radar_data["right"]:
        
        distance = radar_data["right"]["distance"]
        angle = radar_data["right"]["angle"]
        
        if distance < 15 and angle > 10:
            
            threats.append("right_blindspot")
    
    
    return threats
