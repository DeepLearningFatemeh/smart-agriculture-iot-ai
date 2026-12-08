# -*- coding: utf-8 -*-
"""Optional MQTT publisher for Python 3.7 / paho-mqtt 1.5.x."""
import json


class MQTTPublisher(object):
    def __init__(self, config):
        self.client = None
        self.topic = config.get("topic", "smart-agriculture/tomato/events")
        if not config.get("enabled", False):
            return
        try:
            import paho.mqtt.client as mqtt
        except Exception as exc:
            raise RuntimeError("MQTT فعال است اما paho-mqtt نصب نیست: {}".format(exc))
        self.client = mqtt.Client(client_id=config.get("client_id", "raspberry-pi4-tomato"))
        self.client.connect(config.get("host", "127.0.0.1"), int(config.get("port", 1883)), 30)
        self.client.loop_start()

    def publish(self, event):
        if self.client is None:
            return
        payload = json.dumps(event, ensure_ascii=False)
        result = self.client.publish(self.topic, payload, qos=0, retain=False)
        if result.rc != 0:
            raise RuntimeError("ارسال MQTT انجام نشد؛ rc={}".format(result.rc))

    def close(self):
        if self.client is not None:
            self.client.loop_stop()
            self.client.disconnect()
            self.client = None
