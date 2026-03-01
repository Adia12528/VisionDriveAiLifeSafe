from sensors.radar_simulator import RadarSimulator


class RadarManager:
    
    def __init__(self, backend="simulator"):

        self.backend = backend.lower()

        if self.backend != "simulator":
            print(
                f"Radar backend '{self.backend}' not implemented. Falling back to simulator."
            )
            self.backend = "simulator"

        self.left_radar = RadarSimulator()
        self.right_radar = RadarSimulator()
    
    
    def get_all_detections(self):
        
        left = self.left_radar.get_detection()
        right = self.right_radar.get_detection()
        
        return {
            "left": left,
            "right": right
        }
