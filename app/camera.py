import time

import cv2
import numpy as np


class Camera:
    """Camera wrapper: legacy PiCamera (2020-era) or USB/OpenCV."""
    def __init__(self, config):
        self.config = config
        self.backend = config.get("backend", "picamera").lower()
        self.camera = None
        self.capture = None
        self.width = int(config.get("width", 1280))
        self.height = int(config.get("height", 720))

        if self.backend == "picamera":
            from picamera import PiCamera
            self.camera = PiCamera()
            self.camera.resolution = (self.width, self.height)
            time.sleep(float(config.get("warmup_seconds", 2.0)))
        elif self.backend == "opencv":
            self.capture = cv2.VideoCapture(int(config.get("device", 0)))
            self.capture.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
            self.capture.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
            if not self.capture.isOpened():
                raise RuntimeError("دوربین OpenCV باز نشد؛ شماره device را بررسی کنید.")
        else:
            raise ValueError("camera.backend باید picamera یا opencv باشد.")

    def read(self):
        if self.backend == "picamera":
            frame = np.empty((self.height, self.width, 3), dtype=np.uint8)
            self.camera.capture(frame, format="bgr", use_video_port=True)
            return frame
        ok, frame = self.capture.read()
        if not ok:
            raise RuntimeError("دریافت فریم از دوربین ناموفق بود.")
        return frame

    def close(self):
        if self.backend == "picamera" and self.camera is not None:
            self.camera.close()
        elif self.backend == "opencv" and self.capture is not None:
            self.capture.release()
