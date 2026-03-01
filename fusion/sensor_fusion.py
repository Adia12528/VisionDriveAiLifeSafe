def fuse_camera_radar(camera_detections, radar_detection):
    
    fused_objects = []
    
    # Add camera detections
    for obj in camera_detections:
        
        fused_objects.append({
            "source": "camera",
            "distance": obj.get("distance", None),
            "risk": obj.get("risk_score", 0)
        })
    
    # Add radar detection
    if radar_detection is not None:
        
        fused_objects.append({
            "source": "radar",
            "distance": radar_detection["distance"],
            "speed": radar_detection["speed"],
            "risk": calculate_radar_risk(radar_detection)
        })
    
    return fused_objects


def calculate_radar_risk(radar_data):
    
    distance = radar_data["distance"]
    
    if distance < 2:
        return 100
    
    elif distance < 5:
        return 80
    
    elif distance < 10:
        return 50
    
    else:
        return 20
