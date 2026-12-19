import time

import dht
import machine
import network
import ntptime

from api_client import post_reading
from bmp280 import BMP280
import config


def log(message):
    print("[Red Alex] " + message)


def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        log("Conectando a WiFi...")
        wlan.connect(config.WIFI_SSID, config.WIFI_PASSWORD)
        deadline = time.ticks_add(time.ticks_ms(), config.WIFI_TIMEOUT_SECONDS * 1000)
        while not wlan.isconnected() and time.ticks_diff(deadline, time.ticks_ms()) > 0:
            time.sleep_ms(250)
    if not wlan.isconnected():
        raise RuntimeError("No se pudo conectar a WiFi")
    log("WiFi conectado: " + str(wlan.ifconfig()[0]))
    return wlan


def sync_clock():
    try:
        ntptime.settime()
        log("Reloj sincronizado")
    except Exception as exc:
        log("NTP no disponible: " + str(exc))


def iso_now():
    now = time.localtime()
    return "%04d-%02d-%02dT%02d:%02d:%02dZ" % now[:6]


def read_sensors():
    dht_sensor = dht.DHT22(machine.Pin(config.DHT_PIN))
    dht_sensor.measure()
    temperature = dht_sensor.temperature()
    humidity = dht_sensor.humidity()

    i2c = machine.I2C(0, scl=machine.Pin(config.I2C_SCL_PIN), sda=machine.Pin(config.I2C_SDA_PIN), freq=400000)
    bmp = BMP280(i2c, config.BMP280_ADDRESS)
    bmp_temperature, pressure = bmp.read()

    payload = {
        "temperature": temperature,
        "humidity": humidity,
        "pressure": pressure,
        "firmware_version": config.FIRMWARE_VERSION,
        "measured_at": iso_now(),
    }
    if config.BATTERY_ADC_PIN is not None:
        adc = machine.ADC(machine.Pin(config.BATTERY_ADC_PIN))
        adc.atten(machine.ADC.ATTN_11DB)
        payload["battery_voltage"] = round(adc.read_uv() / 1000000 * config.BATTERY_DIVIDER_RATIO, 3)
    if bmp_temperature is not None and temperature is None:
        payload["temperature"] = bmp_temperature
    return payload


def send_once():
    connect_wifi()
    sync_clock()
    payload = read_sensors()
    log("Lectura: " + str(payload))
    status, _ = post_reading(config.API_BASE_URL, config.API_KEY, payload, config.HTTP_TIMEOUT_SECONDS)
    if status < 200 or status >= 300:
        raise RuntimeError("API respondió HTTP " + str(status))
    log("Lectura enviada")


try:
    send_once()
    sleep_seconds = config.MEASUREMENT_INTERVAL_SECONDS
except Exception as exc:
    log("Error: " + str(exc))
    sleep_seconds = config.RETRY_INTERVAL_SECONDS

log("Deep sleep por " + str(sleep_seconds) + " segundos")
machine.deepsleep(sleep_seconds * 1000)
