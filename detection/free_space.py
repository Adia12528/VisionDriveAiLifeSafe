import cv2
import numpy as np

def detect_free_space(frame):
    
    height, width, _ = frame.shape
    
    roi = frame[int(height*0.6):height, 0:width]
    
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    
    _, thresh = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY_INV)
    
    free_pixels = cv2.countNonZero(thresh)
    
    total_pixels = thresh.size
    
    free_ratio = free_pixels / total_pixels
    
    return free_ratio
