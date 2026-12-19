# Firmware MicroPython

Firmware inicial para `RA-GDL-001` sobre ESP32-C3.

## Estado

El flujo del firmware está implementado, pero requiere validación física con la placa y el cableado reales.

En cada ciclo el dispositivo:

1. conecta a WiFi;
2. sincroniza el reloj por NTP cuando es posible;
3. lee temperatura y humedad desde DHT22;
4. lee presión desde BMP280;
5. envía la telemetría autenticada al backend;
6. reintenta después de 30 segundos si hay un error;
7. entra en deep sleep durante 5 minutos después de un envío exitoso.

## Archivos que se cargan al ESP32

- `main.py` — ciclo principal;
- `config.py` — nodo, pines e intervalos;
- `secrets.py` — WiFi, URL del backend y API key;
- `api_client.py` — cliente HTTP/HTTPS mínimo;
- `bmp280.py` — driver del sensor BMP280.

`secrets.py` no se versiona. Créalo desde el ejemplo:

```powershell
Copy-Item firmware\secrets.py.example firmware\secrets.py
```

Completa:

```python
WIFI_SSID = "tu-red"
WIFI_PASSWORD = "tu-password"
API_BASE_URL = "http://192.168.1.10:8000"
API_KEY = "rax_..."
```

Para pruebas desde la red local, usa la IP LAN de la PC; el ESP32 no puede usar `127.0.0.1`. Para producción, usa una URL HTTPS.

## Pines configurables

Los valores iniciales en `config.py` son:

```python
DHT_PIN = 4
I2C_SDA_PIN = 8
I2C_SCL_PIN = 9
BMP280_ADDRESS = 0x76
```

Confirma estos valores con el cableado real. Algunos módulos BMP280 usan `0x77`.

## Carga con mpremote

```powershell
py -m pip install mpremote
mpremote connect COM5 fs cp firmware\main.py :main.py
mpremote connect COM5 fs cp firmware\config.py :config.py
mpremote connect COM5 fs cp firmware\secrets.py :secrets.py
mpremote connect COM5 fs cp firmware\api_client.py :api_client.py
mpremote connect COM5 fs cp firmware\bmp280.py :bmp280.py
mpremote connect COM5 reset
```

Cambia `COM5` por el puerto de tu ESP32-C3.

## Contrato de telemetría

El firmware no envía `node_id` en el payload. El backend identifica el nodo por la API key:

```json
{
  "temperature": 28.1,
  "humidity": 56.4,
  "pressure": 844.2,
  "battery_voltage": 4.06,
  "firmware_version": "0.1.0",
  "measured_at": "2026-12-19T18:30:00Z"
}
```

## Pendientes de hardware

- [ ] Confirmar pines definitivos.
- [ ] Probar dirección I2C del BMP280.
- [ ] Integrar pantalla OLED.
- [ ] Conectar y calibrar medición de batería.
- [ ] Validar consumo y comportamiento de deep sleep.
