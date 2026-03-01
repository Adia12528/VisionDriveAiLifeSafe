import cv2

def draw_box(frame, x1, y1, x2, y2, label, risk_score):
    
    # Choose color based on risk level
    
    if risk_score >= 70:
        color = (0, 0, 255)  # Red (High Risk)
        
    elif risk_score >= 40:
        color = (0, 165, 255)  # Orange (Medium Risk)
        
    else:
        color = (0, 255, 0)  # Green (Safe)
    
    
    # Draw rectangle
    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
    
    
    # Draw label background
    cv2.rectangle(frame, (x1, y1 - 30), (x2, y1), color, -1)
    
    
    # Draw text
    cv2.putText(
        frame,
        label,
        (x1 + 5, y1 - 8),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (255, 255, 255),
        2
    )


def draw_system_status(frame, text):
    
    cv2.putText(
        frame,
        text,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )


def draw_curve_warning(frame, warning_text):
    
    import cv2
    
    cv2.putText(
        frame,
        warning_text,
        (50, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 0, 255),
        3
    )


def draw_driver_status(frame, driver_data):

    risk_score = driver_data.get("risk_score", 0)

    if risk_score >= 70:
        color = (0, 0, 255)
    elif risk_score >= 40:
        color = (0, 165, 255)
    else:
        color = (0, 255, 0)

    status_text = f"Driver Risk: {risk_score}"

    cv2.putText(
        frame,
        status_text,
        (20, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        color,
        2
    )

    alerts = driver_data.get("alerts", [])

    if alerts:
        cv2.putText(
            frame,
            "Driver Alerts: " + ", ".join(alerts),
            (20, 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 255),
            2
        )
