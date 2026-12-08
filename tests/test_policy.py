import unittest
from app.policy import build_spray_review, water_stress_advisory


class PolicyTests(unittest.TestCase):
    def test_low_soil_generates_advisory(self):
        result = water_stress_advisory({"soil_moisture_pct": 10}, 20)
        self.assertEqual(result["status"], "soil_moisture_low_review")

    def test_review_queue_is_not_actuation(self):
        detections = [{"class_id": 0, "class_name": "aphid", "confidence": 0.9,
                       "x": 1, "y": 2, "width": 10, "height": 12}]
        cfg = {"class_confidence_thresholds": {"aphid": 0.4},
               "min_detections_for_review": 1, "require_gps_fix_for_geo_review": False,
               "max_hdop_for_geo_review": 5.0}
        review = build_spray_review(detections, {"gps": {"valid": False}}, cfg)
        self.assertIsNotNone(review)
        self.assertEqual(review["status"], "needs_human_verification")
        self.assertFalse(review["gps_quality_ok"])
        self.assertIn("پیشنهاد بررسی", review["warning"])

    def test_visual_and_soil_confirmed_flag(self):
        visual = {"class_name": "water_stressed", "confidence": 0.9}
        result = water_stress_advisory({"soil_moisture_pct": 10}, 20, visual, 0.75)
        self.assertEqual(result["status"], "corroborated_stress_suspected")


if __name__ == "__main__":
    unittest.main()
