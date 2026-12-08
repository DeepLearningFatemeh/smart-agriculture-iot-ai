from datetime import datetime, timezone


def water_stress_advisory(sensor_data, threshold_pct, visual_prediction=None, visual_threshold=0.75):
    """هشدار ترکیبی؛ نه تشخیص قطعی تنش فیزیولوژیک گیاه."""
    value = sensor_data.get("soil_moisture_pct")
    soil_low = value is not None and float(value) < float(threshold_pct)
    visual_suspected = (
        visual_prediction is not None
        and visual_prediction.get("class_name") == "water_stressed"
        and float(visual_prediction.get("confidence", 0.0)) >= float(visual_threshold)
    )
    result = {
        "soil_moisture_pct": value,
        "soil_low_flag": soil_low,
        "visual_prediction": visual_prediction,
        "visual_stress_flag": visual_suspected
    }
    if soil_low and visual_suspected:
        result.update({"status": "corroborated_stress_suspected",
                       "message": "رطوبت خاک پایین و مدل تصویری نیز تنش احتمالی را علامت زده است؛ بازدید میدانی لازم است."})
    elif visual_suspected:
        result.update({"status": "visual_stress_review",
                       "message": "مدل تصویری تنش احتمالی را علامت زده؛ با سنجش خاک و بازدید میدانی بررسی شود."})
    elif soil_low:
        result.update({"status": "soil_moisture_low_review",
                       "message": "رطوبت خاک از آستانه تنظیم‌شده کمتر است؛ وضعیت گیاه و سیستم آبیاری بررسی شود."})
    elif value is None and visual_prediction is None:
        result.update({"status": "unknown", "message": "داده معتبر رطوبت خاک یا مدل تصویری موجود نیست."})
    else:
        result.update({"status": "no_flag_from_available_inputs",
                       "message": "بر اساس ورودی‌های موجود هشدار تنش ثبت نشد؛ این به معنی اثبات سلامت گیاه نیست."})
    return result


def build_spray_review(detections, sensor_data, decision_cfg):
    """فقط صف بازبینی انسانی می‌سازد؛ هیچ پمپ یا شیر برقی را فعال نمی‌کند."""
    thresholds = decision_cfg.get("class_confidence_thresholds", {})
    accepted = []
    for detection in detections:
        name = detection["class_name"]
        threshold = float(thresholds.get(name, 0.40))
        if float(detection["confidence"]) >= threshold:
            accepted.append(detection)
    if len(accepted) < int(decision_cfg.get("min_detections_for_review", 1)):
        return None

    gps = sensor_data.get("gps", {})
    gps_valid = bool(gps.get("valid"))
    hdop = gps.get("hdop")
    max_hdop = float(decision_cfg.get("max_hdop_for_geo_review", 5.0))
    gps_quality_ok = gps_valid and (hdop is None or float(hdop) <= max_hdop)
    require_gps = bool(decision_cfg.get("require_gps_fix_for_geo_review", False))
    if require_gps and not gps_quality_ok:
        return None

    return {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "review_required": True,
        "status": "needs_human_verification",
        "gps_quality_ok": gps_quality_ok,
        "latitude": gps.get("latitude") if gps_quality_ok else None,
        "longitude": gps.get("longitude") if gps_quality_ok else None,
        "gps_hdop": hdop,
        "detections": accepted,
        "warning": "این رکورد پیشنهاد بررسی است، نه فرمان سم‌پاشی یا توصیه دوز ماده شیمیایی. پیش از هر اقدام، آفت و موقعیت باید توسط فرد مسئول تأیید شود."
    }
