import cv2
import numpy as np


def detect_lanes(frame):
    
    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    
    # Apply Gaussian blur
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    
    
    # Edge detection
    edges = cv2.Canny(blur, 50, 150)
    
    
    # Region of Interest
    height, width = edges.shape
    
    mask = np.zeros_like(edges)
    
    polygon = np.array([[
        (0, height),
        (width, height),
        (width, int(height * 0.6)),
        (0, int(height * 0.6))
    ]], np.int32)
    
    cv2.fillPoly(mask, polygon, 255)
    
    cropped_edges = cv2.bitwise_and(edges, mask)
    
    
    # Hough Line detection
    lines = cv2.HoughLinesP(
        cropped_edges,
        rho=1,
        theta=np.pi / 180,
        threshold=50,
        minLineLength=50,
        maxLineGap=150
    )
    
    
    # Draw lane lines
    if lines is not None:
        
        for line in lines:
            
            x1, y1, x2, y2 = line[0]
            
            cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)
    
    
    return frame
