from ultralytics import YOLO
import torch
from config import MODEL_PATH


class VehicleDetector:
    
    def __init__(self):
        
        print("Loading YOLO model...")
        
        # Use GPU if available
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        
        print(f"Using device: {self.device}")
        
        # Load model
        self.model = YOLO(MODEL_PATH)
        
        self.model.to(self.device)
        
        print("YOLO model loaded successfully.")
    
    
    def detect(self, frame):
        
        results = self.model(frame, device=self.device)
        
        detections = []
        
        for result in results:
            
            for box in result.boxes:
                
                cls = int(box.cls[0])
                
                # Vehicle class IDs in YOLO
                # 2 = car
                # 3 = motorcycle
                # 5 = bus
                # 7 = truck
                
                if cls in [2, 3, 5, 7]:
                    
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    
                    confidence = float(box.conf[0])
                    
                    detections.append({
                        "class": cls,
                        "x1": x1,
                        "y1": y1,
                        "x2": x2,
                        "y2": y2,
                        "confidence": confidence
                    })
        
        return detections
    

    def detect_blind_spot(self, frame, detections):
        
        height, width, _ = frame.shape
        
        blind_spot_detected = False
        
        for d in detections:
            
            if d["x1"] < width*0.1 or d["x2"] > width*0.9:
                
                blind_spot_detected = True
        
        return blind_spot_detected

