def is_safe_to_overtake(risk_score, distance, speed):
    
    if risk_score < 40 and distance > 30:
        
        return True
    
    return False
