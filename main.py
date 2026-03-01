import cv2
import time

# Camera and drawing
from utils.camera import initialize_camera
from utils.drawing import draw_box, draw_system_status, draw_curve_warning, draw_driver_status

# Detection modules
from detection.vehicle_detection import VehicleDetector
from detection.lane_detection import detect_lanes
from detection.driver_activity import DriverActivityMonitor

# Risk engine
from risk.risk_engine import calculate_camera_risk

# Learning module
from learning.self_learning import save_event, save_curve_event

# Alert system
from alert.alert_system import voice_alert, blindspot_alert, curve_alert

# Radar manager (simulation or real radar)
from sensors.radar_manager import RadarManager
from utils.hardware_preflight import run_hardware_preflight

# Blind spot and curve prediction
from risk.blindspot_detector import detect_blindspot_threat
from risk.curve_predictor import detect_curve_collision_risk

# Sensor fusion
from fusion.sensor_fusion import fuse_camera_radar

# Config
from config import (
    WINDOW_NAME,
    RISK_THRESHOLD_HIGH,
    MODEL_PATH,
    CAMERA_INDEX,
    SYSTEM_MODE,
    STRICT_HARDWARE_CHECKS,
    RADAR_BACKEND,
    REQUIRE_MAIN_CAMERA,
    ENABLE_DRIVER_MONITORING,
    USE_SEPARATE_DRIVER_CAMERA,
    DRIVER_CAMERA_INDEX,
    REQUIRE_DRIVER_CAMERA,
    DRIVER_ALERT_THRESHOLD,
    EYE_CLOSED_FRAMES_THRESHOLD,
    DISTRACTION_FRAMES_THRESHOLD,
    MOBILE_FRAMES_THRESHOLD,
    ENABLE_MOBILE_DETECTION,
    MOBILE_DETECTION_INTERVAL,
)


def main():

    print("\n===== VisionDrive AI Enhanced System Starting =====\n")

    preflight = run_hardware_preflight({
        "camera_index": CAMERA_INDEX,
        "require_main_camera": REQUIRE_MAIN_CAMERA,
        "use_separate_driver_camera": USE_SEPARATE_DRIVER_CAMERA,
        "driver_camera_index": DRIVER_CAMERA_INDEX,
        "require_driver_camera": REQUIRE_DRIVER_CAMERA,
        "radar_backend": RADAR_BACKEND,
    })

    for warning in preflight["warnings"]:
        print(f"[Hardware Warning] {warning}")

    if not preflight["ok"]:
        for issue in preflight["issues"]:
            print(f"[Hardware Error] {issue}")
        if STRICT_HARDWARE_CHECKS or SYSTEM_MODE.lower() == "vehicle":
            raise RuntimeError("Hardware preflight failed. Resolve hardware issues and restart.")
        print("Continuing in non-strict mode.")

    # Initialize camera
    cap = initialize_camera()

    # Initialize vehicle detector
    detector = VehicleDetector()

    # Initialize radar manager (left and right radar)
    radar_manager = RadarManager(backend=RADAR_BACKEND)

    driver_monitor = None
    driver_cap = None

    if ENABLE_DRIVER_MONITORING:
        driver_monitor = DriverActivityMonitor(
            model_path=MODEL_PATH,
            enable_mobile_detection=ENABLE_MOBILE_DETECTION,
            eye_closed_frames_threshold=EYE_CLOSED_FRAMES_THRESHOLD,
            distraction_frames_threshold=DISTRACTION_FRAMES_THRESHOLD,
            mobile_frames_threshold=MOBILE_FRAMES_THRESHOLD,
            mobile_detection_interval=MOBILE_DETECTION_INTERVAL,
        )

        if USE_SEPARATE_DRIVER_CAMERA:
            driver_cap = cv2.VideoCapture(DRIVER_CAMERA_INDEX)
            if not driver_cap.isOpened():
                if REQUIRE_DRIVER_CAMERA:
                    raise RuntimeError("Required driver camera is not available.")
                print("Driver camera not available. Falling back to main camera.")
                driver_cap = None

    print("All systems initialized successfully.\n")

    last_voice_time = 0
    VOICE_DELAY = 3  # seconds between voice alerts

    while True:

        ret, frame = cap.read()

        if not ret:
            print("Camera frame capture failed.")
            break

        # Lane detection
        frame = detect_lanes(frame)

        if ENABLE_DRIVER_MONITORING and driver_monitor is not None:
            driver_frame = frame

            if driver_cap is not None:
                ret_driver, captured_driver_frame = driver_cap.read()
                if ret_driver:
                    driver_frame = captured_driver_frame

            driver_data = driver_monitor.analyze(driver_frame)

            draw_driver_status(frame, driver_data)

            if (
                driver_data["risk_score"] >= DRIVER_ALERT_THRESHOLD
                and driver_data["voice_message"]
                and time.time() - last_voice_time > VOICE_DELAY
            ):
                voice_alert(driver_data["voice_message"])
                last_voice_time = time.time()

        # Camera vehicle detection
        camera_detections = detector.detect(frame)

        processed_camera_objects = []

        # Process camera detections
        for i, detection in enumerate(camera_detections):

            x1 = detection["x1"]
            y1 = detection["y1"]
            x2 = detection["x2"]
            y2 = detection["y2"]

            risk_data = calculate_camera_risk(i, x1, y1, x2, y2)

            risk_score = risk_data["risk_score"]
            distance = risk_data["distance"]

            label = f"CAM Risk:{risk_score}"

            draw_box(frame, x1, y1, x2, y2, label, risk_score)

            save_event(frame, risk_score)

            processed_camera_objects.append({
                "x1": x1,
                "y1": y1,
                "x2": x2,
                "y2": y2,
                "risk_score": risk_score,
                "distance": distance
            })

            # Camera collision alert
            if risk_score >= RISK_THRESHOLD_HIGH:

                if time.time() - last_voice_time > VOICE_DELAY:

                    voice_alert("Warning front collision risk")

                    last_voice_time = time.time()

        # Radar detection (left and right)
        radar_data = radar_manager.get_all_detections()

        # Blind spot detection
        blindspot_threats = detect_blindspot_threat(radar_data)

        # Curve detection
        curve_threats = detect_curve_collision_risk(radar_data)

        # Process blind spot threats
        for threat in blindspot_threats:

            draw_curve_warning(frame, f"Blind Spot Alert: {threat}")

            if time.time() - last_voice_time > VOICE_DELAY:

                blindspot_alert(threat)

                last_voice_time = time.time()

        # Process curve threats
        for threat in curve_threats:

            draw_curve_warning(frame, f"Curve Danger: {threat}")

            save_curve_event(radar_data)

            if time.time() - last_voice_time > VOICE_DELAY:

                curve_alert(threat)

                last_voice_time = time.time()

        # Sensor fusion (camera + radar)
        fused_environment = fuse_camera_radar(
            processed_camera_objects,
            radar_data.get("left")
        )

        # System status overlay
        draw_system_status(frame, "VisionDrive AI Enhanced Active")

        # Display
        cv2.imshow(WINDOW_NAME, frame)

        # Exit on ESC key
        if cv2.waitKey(1) == 27:
            break

    cap.release()

    if driver_cap is not None:
        driver_cap.release()

    cv2.destroyAllWindows()

    print("\nVisionDrive AI stopped.\n")


if __name__ == "__main__":

    main()
