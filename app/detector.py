from pathlib import Path
import cv2
import numpy as np


class YoloTinyDetector:
    """YOLOv3-Tiny inference with OpenCV DNN; cfg/weights must match each other."""
    def __init__(self, cfg_path, weights_path, names_path,
                 input_size=416, confidence_threshold=0.25, nms_threshold=0.45):
        for path in (cfg_path, weights_path, names_path):
            if not Path(path).exists():
                raise FileNotFoundError("فایل مدل پیدا نشد: {}".format(path))
        self.names = [x.strip() for x in Path(names_path).read_text(encoding="utf-8").splitlines() if x.strip()]
        if not self.names:
            raise ValueError("فایل نام کلاس‌ها خالی است.")
        self.input_size = int(input_size)
        self.conf_threshold = float(confidence_threshold)
        self.nms_threshold = float(nms_threshold)
        self.net = cv2.dnn.readNetFromDarknet(str(cfg_path), str(weights_path))
        self.net.setPreferableBackend(cv2.dnn.DNN_BACKEND_OPENCV)
        self.net.setPreferableTarget(cv2.dnn.DNN_TARGET_CPU)
        layer_names = self.net.getLayerNames()
        output_ids = self.net.getUnconnectedOutLayers()
        output_ids = np.array(output_ids).reshape(-1).tolist()
        self.output_names = [layer_names[int(i) - 1] for i in output_ids]

    def _letterbox(self, image):
        h, w = image.shape[:2]
        size = self.input_size
        scale = min(float(size) / w, float(size) / h)
        new_w, new_h = int(round(w * scale)), int(round(h * scale))
        resized = cv2.resize(image, (new_w, new_h), interpolation=cv2.INTER_LINEAR)
        canvas = np.full((size, size, 3), 114, dtype=np.uint8)
        pad_x = (size - new_w) // 2
        pad_y = (size - new_h) // 2
        canvas[pad_y:pad_y + new_h, pad_x:pad_x + new_w] = resized
        return canvas, scale, pad_x, pad_y

    def detect(self, image):
        if image is None or image.size == 0:
            return []
        h, w = image.shape[:2]
        padded, scale, pad_x, pad_y = self._letterbox(image)
        blob = cv2.dnn.blobFromImage(padded, 1.0 / 255.0,
                                     (self.input_size, self.input_size),
                                     swapRB=True, crop=False)
        self.net.setInput(blob)
        outputs = self.net.forward(self.output_names)
        candidates = []
        for output in outputs:
            for row in output:
                scores = row[5:]
                if len(scores) != len(self.names):
                    continue
                class_id = int(np.argmax(scores))
                confidence = float(row[4] * scores[class_id])
                if confidence < self.conf_threshold:
                    continue
                cx = float(row[0]) * self.input_size
                cy = float(row[1]) * self.input_size
                bw = float(row[2]) * self.input_size
                bh = float(row[3]) * self.input_size
                x1 = int(round((cx - bw / 2.0 - pad_x) / scale))
                y1 = int(round((cy - bh / 2.0 - pad_y) / scale))
                x2 = int(round((cx + bw / 2.0 - pad_x) / scale))
                y2 = int(round((cy + bh / 2.0 - pad_y) / scale))
                x1, y1 = max(0, x1), max(0, y1)
                x2, y2 = min(w - 1, x2), min(h - 1, y2)
                if x2 <= x1 or y2 <= y1:
                    continue
                candidates.append({
                    "class_id": class_id,
                    "class_name": self.names[class_id],
                    "confidence": confidence,
                    "x": x1, "y": y1, "width": x2 - x1, "height": y2 - y1
                })

        # NMS به تفکیک کلاس؛ کادر دو کلاس متفاوت بی‌دلیل یکدیگر را حذف نکنند.
        final = []
        for class_id in range(len(self.names)):
            group = [d for d in candidates if d["class_id"] == class_id]
            if not group:
                continue
            boxes = [[d["x"], d["y"], d["width"], d["height"]] for d in group]
            scores = [float(d["confidence"]) for d in group]
            indices = cv2.dnn.NMSBoxes(boxes, scores, self.conf_threshold, self.nms_threshold)
            if len(indices):
                for idx in np.array(indices).reshape(-1):
                    final.append(group[int(idx)])
        return sorted(final, key=lambda x: x["confidence"], reverse=True)
