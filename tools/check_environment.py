# -*- coding: utf-8 -*-
"""Check selected Python/runtime modules; compatible with Python 3.7."""
import platform
import sys

MODULES = ["cv2", "numpy", "smbus2", "serial", "pynmea2", "Adafruit_DHT", "picamera"]

print("Python:", sys.version.replace("\n", " "))
print("Platform:", platform.platform())
for name in MODULES:
    try:
        module = __import__(name)
        version = getattr(module, "__version__", "version-not-exposed")
        print("OK   {} {}".format(name, version))
    except Exception as exc:
        print("MISS {}: {}".format(name, exc))

try:
    import cv2
    print("OpenCV DNN readNetFromDarknet:", hasattr(cv2.dnn, "readNetFromDarknet"))
except Exception:
    pass
