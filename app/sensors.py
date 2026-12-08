import time


class SensorHub:
    """خواندن سنسورها به‌صورت best-effort؛ خطای یک سنسور کل برنامه را متوقف نمی‌کند."""
    def __init__(self, config):
        self.cfg = config
        self.bus = None
        self.gps_serial = None
        self.dht_module = None
        self.pynmea2 = None
        self._setup_errors = {}

        if config.get("enable_ads1115") or config.get("enable_bh1750"):
            try:
                from smbus2 import SMBus
                self.bus = SMBus(int(config.get("i2c_bus", 1)))
            except Exception as exc:
                self._setup_errors["i2c"] = str(exc)

        if config.get("enable_dht22"):
            try:
                import Adafruit_DHT
                self.dht_module = Adafruit_DHT
            except Exception as exc:
                self._setup_errors["dht22"] = str(exc)

        if config.get("enable_gps"):
            try:
                import serial
                import pynmea2
                self.pynmea2 = pynmea2
                self.gps_serial = serial.Serial(
                    config.get("gps_device", "/dev/serial0"),
                    int(config.get("gps_baud", 9600)), timeout=0.05
                )
            except Exception as exc:
                self._setup_errors["gps"] = str(exc)

        if self.bus is not None and config.get("enable_bh1750"):
            try:
                self.bus.write_byte(int(config.get("bh1750_address", 0x23)), 0x01)
                self.bus.write_byte(int(config.get("bh1750_address", 0x23)), 0x10)
                time.sleep(0.18)
            except Exception as exc:
                self._setup_errors["bh1750"] = str(exc)

    def read_all(self):
        data = {
            "temperature_c": None,
            "relative_humidity_pct": None,
            "soil_adc_raw": None,
            "soil_voltage_v": None,
            "soil_moisture_pct": None,
            "light_lux": None,
            "gps": {"valid": False, "latitude": None, "longitude": None,
                    "hdop": None, "fix_quality": 0, "altitude_m": None},
            "sensor_errors": dict(self._setup_errors)
        }
        if self.cfg.get("enable_dht22"):
            self._read_dht22(data)
        if self.cfg.get("enable_ads1115"):
            self._read_soil(data)
        if self.cfg.get("enable_bh1750"):
            self._read_light(data)
        if self.cfg.get("enable_gps"):
            self._read_gps(data)
        return data

    def _read_dht22(self, data):
        if self.dht_module is None:
            return
        try:
            humidity, temperature = self.dht_module.read_retry(
                self.dht_module.DHT22, int(self.cfg.get("dht_pin_bcm", 4)),
                retries=2, delay_seconds=1
            )
            if humidity is not None:
                data["relative_humidity_pct"] = round(float(humidity), 2)
            if temperature is not None:
                data["temperature_c"] = round(float(temperature), 2)
        except Exception as exc:
            data["sensor_errors"]["dht22"] = str(exc)

    def _read_ads1115_single(self, channel):
        if self.bus is None:
            raise RuntimeError("I2C در دسترس نیست.")
        address = int(self.cfg.get("ads_address", 0x48))
        if channel not in (0, 1, 2, 3):
            raise ValueError("کانال ADS1115 باید بین صفر تا سه باشد.")
        # Single-ended AINx نسبت به GND، PGA=+/-4.096V، single-shot، 128 SPS
        mux_bits = {0: 0x4000, 1: 0x5000, 2: 0x6000, 3: 0x7000}[channel]
        config_word = 0x8000 | mux_bits | 0x0200 | 0x0100 | 0x0080 | 0x0003
        self.bus.write_i2c_block_data(address, 0x01,
                                      [(config_word >> 8) & 0xFF, config_word & 0xFF])
        time.sleep(0.012)
        raw_bytes = self.bus.read_i2c_block_data(address, 0x00, 2)
        raw = (raw_bytes[0] << 8) | raw_bytes[1]
        if raw & 0x8000:
            raw -= 65536
        voltage = raw * (4.096 / 32768.0)
        return raw, voltage

    def _read_soil(self, data):
        try:
            raw, voltage = self._read_ads1115_single(int(self.cfg.get("soil_channel", 0)))
            data["soil_adc_raw"] = int(raw)
            data["soil_voltage_v"] = round(float(voltage), 4)
            dry = self.cfg.get("soil_dry_raw")
            wet = self.cfg.get("soil_wet_raw")
            if dry is not None and wet is not None and float(wet) != float(dry):
                pct = (float(raw) - float(dry)) / (float(wet) - float(dry)) * 100.0
                data["soil_moisture_pct"] = round(max(0.0, min(100.0, pct)), 1)
        except Exception as exc:
            data["sensor_errors"]["ads1115_soil"] = str(exc)

    def _read_light(self, data):
        try:
            if self.bus is None:
                raise RuntimeError("I2C در دسترس نیست.")
            address = int(self.cfg.get("bh1750_address", 0x23))
            values = self.bus.read_i2c_block_data(address, 0x00, 2)
            raw = (values[0] << 8) | values[1]
            data["light_lux"] = round(raw / 1.2, 1)
        except Exception as exc:
            data["sensor_errors"]["bh1750"] = str(exc)

    def _read_gps(self, data):
        if self.gps_serial is None or self.pynmea2 is None:
            return
        try:
            # چند خط موجود در بافر خوانده می‌شود؛ آخرین fix معتبر نگه داشته می‌شود.
            for _ in range(10):
                line = self.gps_serial.readline().decode("ascii", errors="ignore").strip()
                if not line.startswith("$"):
                    continue
                try:
                    msg = self.pynmea2.parse(line)
                    if msg.sentence_type == "GGA" and msg.gps_qual:
                        if int(msg.gps_qual) > 0:
                            data["gps"] = {
                                "valid": True,
                                "latitude": float(msg.latitude),
                                "longitude": float(msg.longitude),
                                "hdop": float(msg.horizontal_dil) if msg.horizontal_dil else None,
                                "fix_quality": int(msg.gps_qual),
                                "altitude_m": float(msg.altitude) if msg.altitude else None
                            }
                except Exception:
                    continue
        except Exception as exc:
            data["sensor_errors"]["gps"] = str(exc)

    def close(self):
        if self.gps_serial is not None:
            self.gps_serial.close()
        if self.bus is not None:
            self.bus.close()
