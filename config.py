# VisionDrive AI Configuration File

# Camera settings
CAMERA_INDEX = 0

# Risk thresholds
RISK_THRESHOLD_HIGH = 70
RISK_THRESHOLD_MEDIUM = 40

# Event saving threshold
EVENT_SAVE_THRESHOLD = 70

# AI Model path
MODEL_PATH = "yolov8n.pt"

# Display settings
WINDOW_NAME = "VisionDrive AI Prototype"

# Hardware deployment mode
SYSTEM_MODE = "development"
STRICT_HARDWARE_CHECKS = False

# Radar backend
RADAR_BACKEND = "simulator"

# Main camera requirements
REQUIRE_MAIN_CAMERA = True

# Driver monitoring settings
ENABLE_DRIVER_MONITORING = True
USE_SEPARATE_DRIVER_CAMERA = False
DRIVER_CAMERA_INDEX = 1
REQUIRE_DRIVER_CAMERA = False

# Driver alert behavior
DRIVER_ALERT_THRESHOLD = 45

# Driver activity thresholds
EYE_CLOSED_FRAMES_THRESHOLD = 20
DISTRACTION_FRAMES_THRESHOLD = 18
MOBILE_FRAMES_THRESHOLD = 10

# Mobile detection controls
# Keep disabled for smoother laptop testing; enable when needed.
ENABLE_MOBILE_DETECTION = False
MOBILE_DETECTION_INTERVAL = 3
