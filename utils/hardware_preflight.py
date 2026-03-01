import cv2


def _camera_available(index):
    cap = cv2.VideoCapture(index)
    available = cap.isOpened()
    if available:
        cap.release()
    return available


def run_hardware_preflight(config):
    summary = {
        "ok": True,
        "issues": [],
        "warnings": [],
    }

    main_camera_ok = _camera_available(config["camera_index"])

    if config["require_main_camera"] and not main_camera_ok:
        summary["ok"] = False
        summary["issues"].append(
            f"Main camera index {config['camera_index']} not available"
        )

    if config["use_separate_driver_camera"]:
        driver_camera_ok = _camera_available(config["driver_camera_index"])
        if config["require_driver_camera"] and not driver_camera_ok:
            summary["ok"] = False
            summary["issues"].append(
                f"Driver camera index {config['driver_camera_index']} not available"
            )
        elif not driver_camera_ok:
            summary["warnings"].append(
                f"Driver camera index {config['driver_camera_index']} not available, fallback to main camera"
            )

    radar_backend = config["radar_backend"].lower()
    if radar_backend != "simulator":
        summary["warnings"].append(
            f"Radar backend '{radar_backend}' selected, but only simulator backend is currently implemented"
        )

    return summary
