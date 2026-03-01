# VisionDrive AI Hardware Requirements

## Minimum Hardware
- Host: Windows 10/11 laptop or embedded PC
- CPU: 4 cores or higher
- RAM: 8 GB minimum, 16 GB recommended
- Storage: 5 GB free space
- Camera: 1 USB/UVC camera (front road view)

## Recommended Hardware
- GPU: NVIDIA GPU for faster YOLO inference
- Camera setup:
  - Main camera: road-facing
  - Optional second camera: driver-facing (for drowsiness/distraction)
- Radar:
  - Current software backend supports simulator only
  - Real radar backend needs implementation before production vehicle use

## Connection Requirements
- Main camera connected and accessible at configured `CAMERA_INDEX`
- Optional driver camera connected and accessible at `DRIVER_CAMERA_INDEX`
- Stable power source for all sensors and host machine
- Cable mounting that prevents vibration disconnects

## Software-Hardware Mapping
- `SYSTEM_MODE = "development"` allows non-strict startup with warnings
- `SYSTEM_MODE = "vehicle"` should be used for vehicle testing
- `STRICT_HARDWARE_CHECKS = True` enforces required hardware at startup
- `REQUIRE_MAIN_CAMERA = True` enforces main camera presence
- `REQUIRE_DRIVER_CAMERA = True` enforces separate driver camera when enabled
- `RADAR_BACKEND` currently falls back to simulator if set to non-simulator value

## Current Project Status
- Driver monitoring: implemented (drowsiness, distraction, mobile usage)
- Camera perception: implemented
- Radar integration: simulator implemented, real hardware integration pending

## Before Vehicle Testing
1. Set `SYSTEM_MODE = "vehicle"`
2. Set `STRICT_HARDWARE_CHECKS = True`
3. Verify camera indices match actual hardware
4. Ensure alert audio output is clearly audible in cabin
5. Validate all warnings in controlled environment before public-road use
