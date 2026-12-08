from pathlib import Path
import cv2
import numpy as np


class WaterStressTFLite:
    """طبقه‌بندی اختیاری تصویر گیاه؛ مدل باید با داده برچسب‌خورده مستقل آموزش داده شود."""
    def __init__(self, model_path, labels=None, input_size=224):
        model_path = Path(model_path)
        if not model_path.exists():
            raise FileNotFoundError("مدل TFLite تنش آبی پیدا نشد: {}".format(model_path))
        try:
            from tflite_runtime.interpreter import Interpreter
        except Exception:
            try:
                from tensorflow.lite import Interpreter
            except Exception as exc:
                raise RuntimeError("tflite_runtime یا TensorFlow Lite نصب نیست: {}".format(exc))
        self.interpreter = Interpreter(model_path=str(model_path), num_threads=2)
        self.interpreter.allocate_tensors()
        self.input_details = self.interpreter.get_input_details()[0]
        self.output_details = self.interpreter.get_output_details()[0]
        self.labels = labels or ["healthy", "water_stressed"]
        self.input_size = int(input_size)

    def predict(self, bgr_image):
        rgb = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2RGB)
        resized = cv2.resize(rgb, (self.input_size, self.input_size))
        dtype = self.input_details["dtype"]
        if dtype == np.uint8:
            tensor = resized.astype(np.uint8)
        else:
            tensor = resized.astype(np.float32) / 127.5 - 1.0
        tensor = np.expand_dims(tensor, axis=0)
        self.interpreter.set_tensor(self.input_details["index"], tensor)
        self.interpreter.invoke()
        output = self.interpreter.get_tensor(self.output_details["index"])[0]
        # مدل آموزشی این پروژه خروجی sigmoid با یک احتمال برای water_stressed دارد.
        if len(output) == 1:
            stressed_probability = float(output[0])
        else:
            stressed_index = self.labels.index("water_stressed") if "water_stressed" in self.labels else 1
            stressed_probability = float(output[stressed_index])
        stressed_probability = max(0.0, min(1.0, stressed_probability))
        label = "water_stressed" if stressed_probability >= 0.5 else "healthy"
        confidence = stressed_probability if label == "water_stressed" else 1.0 - stressed_probability
        return {"class_name": label, "confidence": confidence,
                "water_stressed_probability": stressed_probability}
