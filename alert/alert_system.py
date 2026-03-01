import pyttsx3


# Initialize voice engine
engine = pyttsx3.init()


# Configure voice properties
engine.setProperty('rate', 150)   # Speed of speech
engine.setProperty('volume', 1.0) # Max volume


def voice_alert(message):
    
    print(f"VOICE ALERT: {message}")
    
    engine.say(message)
    
    engine.runAndWait()

def curve_alert(side):
    
    if side == "left_curve_danger":
        
        voice_alert("Warning vehicle approaching from left curve")
    
    
    if side == "right_curve_danger":
        
        voice_alert("Warning vehicle approaching from right curve")


def blindspot_alert(side):
    
    if side == "left_blindspot":
        
        voice_alert("Vehicle in left blind spot")
    
    
    if side == "right_blindspot":
        
        voice_alert("Vehicle in right blind spot")

def evaluate_environment(camera_data, radar_data):
    
    environment = {
        
        "visible_objects": camera_data,
        
        "hidden_objects_left": radar_data["left"],
        
        "hidden_objects_right": radar_data["right"]
    }
    
    return environment
