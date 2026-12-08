"""نمونه LSTM برای پیش‌بینی عملکرد؛ نیازمند داده واقعی چند چرخه کشت است.
CSV مورد انتظار: site_id,cycle_id,week,soil_moisture_pct,temp_c,humidity_pct,
light_lux,irrigation_mm,rain_mm,flowers_count,fruit_count,yield_kg_m2
yield_kg_m2 باید مقدار نهایی عملکرد همان چرخه باشد و در ردیف‌های آن چرخه تکرار شود.
"""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit
from sklearn.preprocessing import StandardScaler
import joblib

FEATURES = ["soil_moisture_pct", "temp_c", "humidity_pct", "light_lux",
            "irrigation_mm", "rain_mm", "flowers_count", "fruit_count"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", required=True)
    parser.add_argument("--sequence-length", type=int, default=8)
    parser.add_argument("--output", default="yield_model")
    args = parser.parse_args()
    try:
        import tensorflow as tf
        from tensorflow.keras import Sequential
        from tensorflow.keras.layers import LSTM, Dense, Dropout, Masking
        from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
    except Exception as exc:
        raise SystemExit("برای این بخش TensorFlow نصب کنید: {}".format(exc))

    df = pd.read_csv(args.csv)
    required = ["site_id", "cycle_id", "week", "yield_kg_m2"] + FEATURES
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise SystemExit("ستون‌های لازم موجود نیستند: {}".format(missing))
    df = df.dropna(subset=required).copy()
    df["group_id"] = df["site_id"].astype(str) + "_" + df["cycle_id"].astype(str)
    sequences, targets, groups = [], [], []
    for group_id, group in df.groupby("group_id"):
        group = group.sort_values("week")
        if len(group) < args.sequence_length:
            continue
        # فقط آخرین sequence_length هفته برای هدف عملکرد نهایی همان چرخه
        sample = group.tail(args.sequence_length)
        x = sample[FEATURES].astype(float).values
        y_values = sample["yield_kg_m2"].astype(float).values
        if not np.allclose(y_values, y_values[-1]):
            raise SystemExit("yield_kg_m2 باید در هر چرخه مقدار نهایی ثابت باشد: {}".format(group_id))
        sequences.append(x)
        targets.append(float(y_values[-1]))
        groups.append(group_id)
    if len(sequences) < 10:
        raise SystemExit("کمتر از ۱۰ چرخه کامل موجود است؛ برای LSTM داده بیشتری جمع‌آوری کنید.")

    X = np.asarray(sequences, dtype=np.float32)
    y = np.asarray(targets, dtype=np.float32)
    groups = np.asarray(groups)
    # جداسازی براساس چرخه کشت، نه ردیف‌های هفتگی؛ جلوگیری از نشت داده.
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=42)
    train_idx, test_idx = next(splitter.split(X, y, groups))
    X_train_all, X_test = X[train_idx], X[test_idx]
    y_train_all, y_test = y[train_idx], y[test_idx]
    groups_train = groups[train_idx]
    splitter2 = GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=7)
    tr_rel, val_rel = next(splitter2.split(X_train_all, y_train_all, groups_train))
    X_train, X_val = X_train_all[tr_rel], X_train_all[val_rel]
    y_train, y_val = y_train_all[tr_rel], y_train_all[val_rel]

    scaler = StandardScaler()
    scaler.fit(X_train.reshape(-1, X_train.shape[-1]))
    def transform(arr):
        return scaler.transform(arr.reshape(-1, arr.shape[-1])).reshape(arr.shape).astype(np.float32)
    X_train, X_val, X_test = transform(X_train), transform(X_val), transform(X_test)

    model = Sequential([
        Masking(mask_value=0.0, input_shape=(args.sequence_length, len(FEATURES))),
        LSTM(32, return_sequences=False),
        Dropout(0.25),
        Dense(16, activation="relu"),
        Dense(1)
    ])
    model.compile(optimizer="adam", loss="mse", metrics=["mae"])
    callbacks = [
        EarlyStopping(monitor="val_loss", patience=15, restore_best_weights=True),
        ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=6, min_lr=1e-5)
    ]
    model.fit(X_train, y_train, validation_data=(X_val, y_val), epochs=200,
              batch_size=8, callbacks=callbacks, verbose=1)
    print("Test metrics:", model.evaluate(X_test, y_test, verbose=0))
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    model.save(str(out / "yield_lstm.h5"))
    joblib.dump(scaler, str(out / "feature_scaler.joblib"))
    (out / "features.txt").write_text("\n".join(FEATURES), encoding="utf-8")
    print("مدل و scaler ذخیره شدند:", out)


if __name__ == "__main__":
    main()
