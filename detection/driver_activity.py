import cv2
from ultralytics import YOLO


class DriverActivityMonitor:

    def __init__(
        self,
        model_path,
        enable_mobile_detection=True,
        eye_closed_frames_threshold=20,
        distraction_frames_threshold=18,
        mobile_frames_threshold=10,
        phone_near_face_margin=0.35,
        mobile_detection_interval=3,
    ):
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )
        self.eye_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_eye.xml"
        )

        self.enable_mobile_detection = enable_mobile_detection
        self.phone_detector = None
        self.mobile_detection_interval = max(1, int(mobile_detection_interval))
        self.frame_index = 0
        self.last_phone_boxes = []

        if self.enable_mobile_detection:
            try:
                self.phone_detector = YOLO(model_path)
            except Exception:
                self.enable_mobile_detection = False

        self.eye_closed_frames_threshold = eye_closed_frames_threshold
        self.distraction_frames_threshold = distraction_frames_threshold
        self.mobile_frames_threshold = mobile_frames_threshold
        self.phone_near_face_margin = phone_near_face_margin

        self.eye_closed_count = 0
        self.distraction_count = 0
        self.mobile_count = 0

    def _largest_face(self, faces):
        if len(faces) == 0:
            return None
        return max(faces, key=lambda face: face[2] * face[3])

    def _detect_phone_boxes(self, frame):
        self.frame_index += 1

        if not self.enable_mobile_detection or self.phone_detector is None:
            return []

        if self.frame_index % self.mobile_detection_interval != 0:
            return self.last_phone_boxes

        phone_boxes = []
        try:
            results = self.phone_detector(frame, verbose=False)
            for result in results:
                for box in result.boxes:
                    cls = int(box.cls[0])
                    confidence = float(box.conf[0])
                    if cls == 67 and confidence >= 0.35:
                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        phone_boxes.append((x1, y1, x2, y2))
        except Exception:
            return self.last_phone_boxes

        self.last_phone_boxes = phone_boxes
        return phone_boxes

    def analyze(self, frame):
        height, width, _ = frame.shape
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(80, 80),
        )

        face = self._largest_face(faces)
        phone_boxes = self._detect_phone_boxes(frame)

        drowsy = False
        distracted = False
        using_mobile = False
        face_box = None

        if face is not None:
            x, y, w, h = face
            face_box = (int(x), int(y), int(x + w), int(y + h))

            roi_gray = gray[y:y + h, x:x + w]
            eyes = self.eye_cascade.detectMultiScale(
                roi_gray,
                scaleFactor=1.1,
                minNeighbors=6,
                minSize=(20, 20),
            )

            if len(eyes) == 0:
                self.eye_closed_count += 1
            else:
                self.eye_closed_count = 0

            drowsy = self.eye_closed_count >= self.eye_closed_frames_threshold

            face_center_x = x + (w / 2)
            center_offset = abs(face_center_x - (width / 2)) / max(width, 1)

            if center_offset > 0.22:
                self.distraction_count += 1
            else:
                self.distraction_count = 0

            distracted = self.distraction_count >= self.distraction_frames_threshold

            margin_x = int(w * self.phone_near_face_margin)
            margin_y = int(h * self.phone_near_face_margin)

            face_zone = (
                x - margin_x,
                y - margin_y,
                x + w + margin_x,
                y + h + margin_y,
            )

            for px1, py1, px2, py2 in phone_boxes:
                intersects = not (
                    px2 < face_zone[0]
                    or px1 > face_zone[2]
                    or py2 < face_zone[1]
                    or py1 > face_zone[3]
                )
                if intersects:
                    using_mobile = True
                    break

        if using_mobile:
            self.mobile_count += 1
        else:
            self.mobile_count = 0

        using_mobile = self.mobile_count >= self.mobile_frames_threshold

        risk_score = 0
        alerts = []

        if drowsy:
            risk_score += 50
            alerts.append("drowsiness")

        if distracted:
            risk_score += 30
            alerts.append("driver distraction")

        if using_mobile:
            risk_score += 45
            alerts.append("mobile usage")

        risk_score = min(risk_score, 100)

        voice_message = ""
        if alerts:
            voice_message = "Driver warning: " + ", and ".join(alerts)

        return {
            "risk_score": risk_score,
            "drowsy": drowsy,
            "distracted": distracted,
            "using_mobile": using_mobile,
            "alerts": alerts,
            "voice_message": voice_message,
            "face_box": face_box,
            "phone_boxes": phone_boxes,
        }
