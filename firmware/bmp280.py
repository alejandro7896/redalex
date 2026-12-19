import time


class BMP280:
    _REG_CALIB = 0x88
    _REG_CONTROL = 0xF4
    _REG_CONFIG = 0xF5
    _REG_DATA = 0xF7

    def __init__(self, i2c, address=0x76):
        self.i2c = i2c
        self.address = address
        calibration = i2c.readfrom_mem(address, self._REG_CALIB, 24)
        self.dig_t1 = _u16(calibration, 0)
        self.dig_t2 = _s16(calibration, 2)
        self.dig_t3 = _s16(calibration, 4)
        self.dig_p1 = _u16(calibration, 6)
        self.dig_p2 = _s16(calibration, 8)
        self.dig_p3 = _s16(calibration, 10)
        self.dig_p4 = _s16(calibration, 12)
        self.dig_p5 = _s16(calibration, 14)
        self.dig_p6 = _s16(calibration, 16)
        self.dig_p7 = _s16(calibration, 18)
        self.dig_p8 = _s16(calibration, 20)
        self.dig_p9 = _s16(calibration, 22)
        i2c.writeto_mem(address, self._REG_CONFIG, b"\x00")
        i2c.writeto_mem(address, self._REG_CONTROL, b"\x27")
        time.sleep_ms(5)

    def read(self):
        data = self.i2c.readfrom_mem(self.address, self._REG_DATA, 6)
        raw_pressure = (data[0] << 12) | (data[1] << 4) | (data[2] >> 4)
        raw_temperature = (data[3] << 12) | (data[4] << 4) | (data[5] >> 4)

        var1 = (((raw_temperature / 16384.0) - (self.dig_t1 / 1024.0)) * self.dig_t2)
        var2 = (((raw_temperature / 131072.0) - (self.dig_t1 / 8192.0)) ** 2) * self.dig_t3
        fine_temperature = var1 + var2
        temperature = fine_temperature / 5120.0

        var1 = fine_temperature / 2.0 - 64000.0
        var2 = var1 * var1 * self.dig_p6 / 32768.0
        var2 = var2 + var1 * self.dig_p5 * 2.0
        var2 = var2 / 4.0 + self.dig_p4 * 65536.0
        var1 = (self.dig_p3 * var1 * var1 / 524288.0 + self.dig_p2 * var1) / 524288.0
        var1 = (1.0 + var1 / 32768.0) * self.dig_p1
        if var1 == 0:
            pressure = None
        else:
            pressure = 1048576.0 - raw_pressure
            pressure = ((pressure - var2 / 4096.0) * 6250.0) / var1
            var1 = self.dig_p9 * pressure * pressure / 2147483648.0
            var2 = pressure * self.dig_p8 / 32768.0
            pressure = pressure + (var1 + var2 + self.dig_p7) / 16.0

        return temperature, pressure / 100.0 if pressure is not None else None


def _u16(data, offset):
    return data[offset] | (data[offset + 1] << 8)


def _s16(data, offset):
    value = _u16(data, offset)
    return value - 65536 if value & 0x8000 else value
