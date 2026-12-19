try:
    import secrets
except ImportError:
    raise RuntimeError("Copia secrets.py.example como secrets.py y completa sus valores")


NODE_ID = "RA-GDL-001"
FIRMWARE_VERSION = "0.1.0"

WIFI_SSID = secrets.WIFI_SSID
WIFI_PASSWORD = secrets.WIFI_PASSWORD
API_BASE_URL = secrets.API_BASE_URL.rstrip("/")
API_KEY = secrets.API_KEY

# Ajusta estos pines al cableado real de tu ESP32-C3.
DHT_PIN = 4
I2C_SDA_PIN = 8
I2C_SCL_PIN = 9
BMP280_ADDRESS = 0x76

# Pon un número de GPIO si el nodo tiene divisor de voltaje conectado.
BATTERY_ADC_PIN = None
BATTERY_DIVIDER_RATIO = 2.0

MEASUREMENT_INTERVAL_SECONDS = 300
RETRY_INTERVAL_SECONDS = 30
WIFI_TIMEOUT_SECONDS = 30
HTTP_TIMEOUT_SECONDS = 15
