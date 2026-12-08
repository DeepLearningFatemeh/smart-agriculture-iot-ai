"""آموزش MobileNetV2 برای طبقه‌بندی تصویر: healthy / water_stressed.
ساختار پوشه‌ها:
data/water_stress/train/healthy, data/water_stress/train/water_stressed
 data/water_stress/val/healthy,   data/water_stress/val/water_stressed
تصاویر باید از آزمایش کنترل‌شده کم‌آبی/آبیاری کافی و با برچسب معتبر باشند.
"""
import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/water_stress")
    parser.add_argument("--output", default="weights/water_stress_mobilenetv2")
    parser.add_argument("--epochs", type=int, default=30)
    args = parser.parse_args()
    try:
        import tensorflow as tf
        from tensorflow.keras.applications import MobileNetV2
        from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
        from tensorflow.keras.preprocessing.image import ImageDataGenerator
        from tensorflow.keras.layers import GlobalAveragePooling2D, Dense, Dropout
        from tensorflow.keras.models import Model
        from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
    except Exception as exc:
        raise SystemExit("TensorFlow با نسخه سازگار روی PC نصب کنید: {}".format(exc))

    tf.random.set_seed(42)
    data = Path(args.data)
    train_dir, val_dir = data / "train", data / "val"
    if not train_dir.exists() or not val_dir.exists():
        raise SystemExit("پوشه‌های train و val باید موجود باشند.")
    image_size = (224, 224)
    batch_size = 16
    train_gen = ImageDataGenerator(
        preprocessing_function=preprocess_input,
        rotation_range=10,
        width_shift_range=0.08,
        height_shift_range=0.08,
        zoom_range=0.10,
        brightness_range=(0.85, 1.15),
        horizontal_flip=True
    ).flow_from_directory(str(train_dir), target_size=image_size,
                          batch_size=batch_size, class_mode="binary", shuffle=True)
    val_gen = ImageDataGenerator(
        preprocessing_function=preprocess_input
    ).flow_from_directory(str(val_dir), target_size=image_size,
                          batch_size=batch_size, class_mode="binary", shuffle=False)
    expected = {"healthy", "water_stressed"}
    if set(train_gen.class_indices.keys()) != expected or set(val_gen.class_indices.keys()) != expected:
        raise SystemExit("نام دو پوشه کلاس باید دقیقاً healthy و water_stressed باشد.")
    if train_gen.samples < 50 or val_gen.samples < 10:
        print("هشدار: تعداد تصاویر کم است؛ معیارهای اعتبارسنجی ممکن است ناپایدار باشند.")

    base = MobileNetV2(weights="imagenet", include_top=False,
                       input_shape=(224, 224, 3))
    base.trainable = False
    x = GlobalAveragePooling2D()(base.output)
    x = Dropout(0.30)(x)
    output = Dense(1, activation="sigmoid")(x)
    model = Model(inputs=base.input, outputs=output)
    model.compile(optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
                  loss="binary_crossentropy", metrics=["accuracy", tf.keras.metrics.AUC(name="auc")])
    callbacks = [
        EarlyStopping(monitor="val_loss", patience=6, restore_best_weights=True),
        ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=3, min_lr=1e-6)
    ]
    model.fit(train_gen, validation_data=val_gen, epochs=args.epochs,
              callbacks=callbacks, verbose=1)

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    model.save(str(out) + ".h5")
    Path(str(out) + "_classes.json").write_text(
        json.dumps(train_gen.class_indices, indent=2), encoding="utf-8"
    )
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    tflite_model = converter.convert()
    Path(str(out) + ".tflite").write_bytes(tflite_model)
    print("Keras model:", str(out) + ".h5")
    print("TFLite model:", str(out) + ".tflite")
    print("class indices:", train_gen.class_indices)
    print("در config.json مقدار enabled را پس از آزمون میدانی true کنید.")


if __name__ == "__main__":
    main()
