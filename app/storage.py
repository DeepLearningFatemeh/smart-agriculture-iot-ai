import csv
import json
from pathlib import Path

EVENT_FIELDS = ["timestamp_utc", "image_path", "detections_json", "temperature_c",
                "relative_humidity_pct", "soil_moisture_pct", "light_lux",
                "gps_valid", "latitude", "longitude", "water_stress_status"]
REVIEW_FIELDS = ["created_at_utc", "status", "gps_quality_ok", "latitude", "longitude",
                 "gps_hdop", "detections_json", "warning"]


class EventStore:
    def __init__(self, config):
        self.jsonl_path = Path(config["events_jsonl"])
        self.csv_path = Path(config["events_csv"])
        self.review_path = Path(config["spray_review_csv"])
        for path in (self.jsonl_path, self.csv_path, self.review_path):
            path.parent.mkdir(parents=True, exist_ok=True)

    def append_event(self, event):
        with self.jsonl_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(event, ensure_ascii=False) + "\n")
        sensors = event.get("sensors", {})
        gps = sensors.get("gps", {})
        row = {
            "timestamp_utc": event.get("timestamp_utc"),
            "image_path": event.get("image_path"),
            "detections_json": json.dumps(event.get("detections", []), ensure_ascii=False),
            "temperature_c": sensors.get("temperature_c"),
            "relative_humidity_pct": sensors.get("relative_humidity_pct"),
            "soil_moisture_pct": sensors.get("soil_moisture_pct"),
            "light_lux": sensors.get("light_lux"),
            "gps_valid": gps.get("valid"),
            "latitude": gps.get("latitude"),
            "longitude": gps.get("longitude"),
            "water_stress_status": event.get("water_stress_advisory", {}).get("status")
        }
        self._append_csv(self.csv_path, EVENT_FIELDS, row)

    def append_review(self, review):
        row = {
            "created_at_utc": review.get("created_at_utc"),
            "status": review.get("status"),
            "gps_quality_ok": review.get("gps_quality_ok"),
            "latitude": review.get("latitude"),
            "longitude": review.get("longitude"),
            "gps_hdop": review.get("gps_hdop"),
            "detections_json": json.dumps(review.get("detections", []), ensure_ascii=False),
            "warning": review.get("warning")
        }
        self._append_csv(self.review_path, REVIEW_FIELDS, row)

    @staticmethod
    def _append_csv(path, fields, row):
        exists = path.exists() and path.stat().st_size > 0
        with path.open("a", newline="", encoding="utf-8-sig") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            if not exists:
                writer.writeheader()
            writer.writerow(row)
