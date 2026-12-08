import json
from pathlib import Path

DEFAULT_CONFIG = {
    "camera": {
        "backend": "picamera",  # 2020-era legacy PiCamera or OpenCV USB camera
        "width": 1280,
        "height": 720,
        "device": 0,
        "warmup_seconds": 2.0
    },
    "detector": {
        "cfg": "darknet/yolov3-tiny-tomato.cfg",
        "weights": "weights/yolov3-tiny-tomato_best.weights",
        "names": "classes/obj.names",
        "input_size": 416,
        "confidence_threshold": 0.25,
        "nms_threshold": 0.45
    },
    "sensors": {
        "enable_dht22": True,
        "dht_pin_bcm": 4,
        "enable_ads1115": True,
        "ads_address": 72,
        "soil_channel": 0,
        "soil_dry_raw": 25000,
        "soil_wet_raw": 12000,
        "enable_bh1750": True,
        "bh1750_address": 35,
        "enable_gps": True,
        "gps_device": "/dev/serial0",
        "gps_baud": 9600,
        "i2c_bus": 1
    },
    "decision": {
        "class_confidence_thresholds": {
            "aphid": 0.40,
            "whitefly": 0.40,
            "caterpillar": 0.40
        },
        "min_detections_for_review": 1,
        "require_gps_fix_for_geo_review": False,
        "max_hdop_for_geo_review": 5.0,
        "soil_stress_threshold_pct": 20.0
    },
    "mqtt": {
        "enabled": False,
        "host": "127.0.0.1",
        "port": 1883,
        "topic": "smart-agriculture/tomato/events",
        "client_id": "raspberry-pi4-tomato"
    },
    "runtime": {
        "capture_interval_seconds": 5.0,
        "save_all_frames": False,
        "save_frames_with_detections": True,
        "images_dir": "runs/images",
        "events_jsonl": "runs/events.jsonl",
        "events_csv": "runs/events.csv",
        "spray_review_csv": "runs/spray_review.csv",
        "annotated_dir": "runs/annotated"
    }
}


def load_config(path="configs/config.json"):
    """Load JSON configuration, merging user values with safe defaults."""
    cfg = json.loads(json.dumps(DEFAULT_CONFIG))
    config_path = Path(path)
    if config_path.exists():
        user_cfg = json.loads(config_path.read_text(encoding="utf-8"))
        _deep_update(cfg, user_cfg)
    else:
        config_path.parent.mkdir(parents=True, exist_ok=True)
        config_path.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    return cfg


def _deep_update(base, update):
    for key, value in update.items():
        if isinstance(value, dict) and isinstance(base.get(key), dict):
            _deep_update(base[key], value)
        else:
            base[key] = value
