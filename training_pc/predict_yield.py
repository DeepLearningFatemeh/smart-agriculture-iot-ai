"""پیش‌بینی عملکرد از آخرین پنجره داده هفتگی یک چرخه کشت."""
import argparse
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from tensorflow.keras.models import load_model

FEATURES = ["soil_moisture_pct", "temp_c", "humidity_pct", "light_lux",
            "irrigation_mm", "rain_mm", "flowers_count", "fruit_count"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", required=True, help="CSV یک چرخه/قطعه با حداقل ۸ هفته داده")
    parser.add_argument("--model", default="yield_model/yield_lstm.h5")
    parser.add_argument("--scaler", default="yield_model/feature_scaler.joblib")
    parser.add_argument("--sequence-length", type=int, default=8)
    args = parser.parse_args()
    df = pd.read_csv(args.csv)
    required = ["week"] + FEATURES
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise SystemExit("ستون‌های لازم موجود نیستند: {}".format(missing))
    df = df.sort_values("week").dropna(subset=FEATURES).tail(args.sequence_length)
    if len(df) != args.sequence_length:
        raise SystemExit("داده باید {} هفته کامل داشته باشد.".format(args.sequence_length))
    model = load_model(args.model)
    scaler = joblib.load(args.scaler)
    values = df[FEATURES].astype(float).values
    scaled = scaler.transform(values).astype(np.float32)
    prediction = float(model.predict(np.expand_dims(scaled, axis=0), verbose=0)[0][0])
    print("پیش‌بینی عملکرد نهایی:", round(prediction, 3), "کیلوگرم بر مترمربع")
    print("این پیش‌بینی فقط در دامنه داده و شرایطی معتبر است که مدل با آن آموزش دیده است.")


if __name__ == "__main__":
    main()
