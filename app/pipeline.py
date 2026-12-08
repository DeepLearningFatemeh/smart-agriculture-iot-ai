import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import cv2

from app.camera import Camera
from app.config import load_config
from app.detector import YoloTinyDetector
from app.policy import build_spray_review, water_stress_advisory
from app.sensors import SensorHub
from app.storage import EventStore
from app.mqtt_publisher import MQTTPublisher
from app.water_stress import WaterStressTFLite


def main():
    parser = argparse.ArgumentParser(description="اجرای یکپارچه پایش هوشمند گوجه‌فرنگی")
    parser.add_argument("--config", default="configs/config.json")
    args = parser.parse_args()
    cfg = load_config(args.config)

    camera = None
    sensors = None
    mqtt_publisher = None
    try:
        detector_cfg = cfg["detector"]
        camera = Camera(cfg["camera"])
        sensors = SensorHub(cfg["sensors"])
        detector = YoloTinyDetector(
            detector_cfg["cfg"], detector_cfg["weights"], detector_cfg["names"],
            detector_cfg.get("input_size", 416),
            detector_cfg.get("confidence_threshold", 0.25),
            detector_cfg.get("nms_threshold", 0.45)
        )
        water_cfg = cfg.get("water_stress_cnn", {})
        water_classifier = None
        if water_cfg.get("enabled", False):
            water_classifier = WaterStressTFLite(
                water_cfg.get("model_path", "weights/water_stress_mobilenetv2.tflite"),
                labels=water_cfg.get("labels", ["healthy", "water_stressed"])
            )

        runtime = cfg["runtime"]
        images_dir = Path(runtime["images_dir"])
        annotated_dir = Path(runtime["annotated_dir"])
        images_dir.mkdir(parents=True, exist_ok=True)
        annotated_dir.mkdir(parents=True, exist_ok=True)
        store = EventStore(runtime)
        mqtt_publisher = MQTTPublisher(cfg.get("mqtt", {}))

        print("سامانه شروع شد. برای توقف Ctrl+C را بزنید.")
        while True:
            loop_start = time.time()
            frame = camera.read()
            sensor_data = sensors.read_all()
            detections = detector.detect(frame)
            timestamp = datetime.now(timezone.utc)
            stamp = timestamp.strftime("%Y%m%dT%H%M%S_%fZ")

            image_path = None
            should_save = bool(runtime.get("save_all_frames", False)) or (
                bool(detections) and bool(runtime.get("save_frames_with_detections", True))
            )
            if should_save:
                image_file = images_dir / (stamp + ".jpg")
                if cv2.imwrite(str(image_file), frame):
                    image_path = str(image_file)

            annotated = frame.copy()
            for det in detections:
                x, y = int(det["x"]), int(det["y"])
                w, h = int(det["width"]), int(det["height"])
                label = "{} {:.2f}".format(det["class_name"], det["confidence"])
                cv2.rectangle(annotated, (x, y), (x + w, y + h), (0, 220, 0), 2)
                cv2.putText(annotated, label, (x, max(20, y - 7)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 220, 0), 2)
            if detections:
                cv2.imwrite(str(annotated_dir / (stamp + "_det.jpg")), annotated)

            visual_stress = water_classifier.predict(frame) if water_classifier is not None else None
            water_advisory = water_stress_advisory(
                sensor_data,
                cfg["decision"].get("soil_stress_threshold_pct", 20.0),
                visual_prediction=visual_stress,
                visual_threshold=water_cfg.get("threshold", 0.75)
            )
            event = {
                "timestamp_utc": timestamp.isoformat(),
                "image_path": image_path,
                "detections": detections,
                "sensors": sensor_data,
                "water_stress_advisory": water_advisory
            }
            store.append_event(event)
            if mqtt_publisher is not None:
                mqtt_publisher.publish(event)
            review = build_spray_review(detections, sensor_data, cfg["decision"])
            if review is not None:
                store.append_review(review)

            print("{} | detections={} | soil={} | GPS={}".format(
                stamp, len(detections), sensor_data.get("soil_moisture_pct"),
                sensor_data.get("gps", {}).get("valid")
            ))
            elapsed = time.time() - loop_start
            wait = max(0.0, float(runtime.get("capture_interval_seconds", 5.0)) - elapsed)
            time.sleep(wait)
    except KeyboardInterrupt:
        print("توقف توسط کاربر.")
    finally:
        if camera is not None:
            camera.close()
        if sensors is not None:
            sensors.close()
        if mqtt_publisher is not None:
            mqtt_publisher.close()


if __name__ == "__main__":
    main()
