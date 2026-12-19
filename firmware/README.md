# Firmware MicroPython

Firmware inicial para `RA-GDL-001` sobre ESP32-C3.

## Qué hace

1. Conecta el ESP32 a WiFi.
2. Sincroniza el reloj por NTP cuando es posible.
3. Lee temperatura/humedad desde DHT22.
4. Lee presión desde BMP280.
5. Envía JSON al backend con `Authorization: Bearer <API_KEY>`.
6. Reintenta con un intervalo corto si falla y entra en deep sleep después de cada ciclo.

## Archivos que se copian al ESP32

- `main.py`
- `config.py`
- `secrets.py` (copia `secrets.py.example` y completa los valores)
- `api_client.py`
- `bmp280.py`

No copies `secrets.py.example` como credencial final. `secrets.py` está ignorado por Git.

## Configuración

Edita `secrets.py`:

```python
WIFI_SSID = "tu-red"
WIFI_PASSWORD = "tu-password"
API_BASE_URL = "http://192.168.1.10:8000"
API_KEY = "rax_..."
```

Para producción, usa HTTPS en `API_BASE_URL`. Para pruebas locales, el ESP32 no puede usar `127.0.0.1`; debe usar la IP LAN de la PC que sirve el backend.

Revisa los pines en `config.py`. Los pines del I2C y del DHT22 dependen del cableado real del nodo.

## Carga

Con `mpremote`:

```powershell
mpremote connect COM5 fs cp main.py :main.py
mpremote connect COM5 fs cp config.py :config.py
mpremote connect COM5 fs cp secrets.py :secrets.py
mpremote connect COM5 fs cp api_client.py :api_client.py
mpremote connect COM5 fs cp bmp280.py :bmp280.py
mpremote connect COM5 reset
```

Instala `mpremote` en la PC con Python si todavía no lo tienes:

```powershell
py -m pip install mpremote
```

## Contrato de telemetría

El firmware no envía `node_id` en el payload: el backend identifica al nodo usando la API key.
