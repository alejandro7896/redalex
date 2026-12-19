# Red Alex

Red Alex es una red IoT ambiental abierta para recopilar, transmitir, almacenar y visualizar datos del mundo físico.

> Un nodo es un sensor. Muchos nodos se convierten en una red.

## Estado actual

**MVP funcional / experimental.** El primer flujo completo ya está implementado:

```text
ESP32-C3 + sensores
        ↓ WiFi / HTTPS
API Flask + autenticación por API key
        ↓
SQLAlchemy + SQLite
        ↓
Dashboard público y administración de nodos
```

Actualmente el proyecto permite:

- servir una landing pública en `/`;
- administrar nodos desde `/admin/login`;
- generar y revocar API keys por nodo;
- almacenar las API keys hasheadas;
- recibir telemetría en `POST /api/v1/readings`;
- mostrar estado de red y últimas lecturas en el dashboard;
- ejecutar un firmware MicroPython para ESP32-C3 con DHT22 y BMP280;
- validar el backend con tests automatizados.

El firmware está preparado para el primer nodo `RA-GDL-001`, pero la validación física final depende del cableado, pines y placa concretos.

## Primer nodo

`RA-GDL-001` está diseñado alrededor de:

- ESP32-C3;
- DHT22;
- BMP280;
- pantalla OLED de 0.96 pulgadas;
- batería Li-ion 18650 y circuito de administración;
- gabinete impreso en 3D.

El firmware actual lee DHT22 y BMP280. La pantalla OLED y la medición de batería son componentes configurables y requieren validar el hardware conectado.

## Inicio rápido del backend en Windows

```powershell
cd backend
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:ADMIN_USERNAME = "admin"
$env:ADMIN_PASSWORD = "elige-una-clave-local"
& .\.venv\Scripts\python.exe run.py
```

Abre:

- Landing: `http://127.0.0.1:5000/`
- Administración: `http://127.0.0.1:5000/admin/login`
- Health check: `http://127.0.0.1:5000/api/v1/health`

Para producción, configura `SECRET_KEY`, `ADMIN_PASSWORD_HASH`, `ENVIRONMENT=production` y `SESSION_COOKIE_SECURE=true`. Sirve la aplicación con un servidor WSGI detrás de HTTPS.

## API de telemetría

Cada nodo recibe una API key desde el dashboard. El dispositivo se identifica por la key; no debe enviar un `node_id` libremente en el payload.

```http
POST /api/v1/readings
Authorization: Bearer rax_...
Content-Type: application/json
```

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

## Firmware

El firmware vive en [`firmware/`](./firmware/) y se carga con `mpremote`. Antes de cargarlo hay que copiar `secrets.py.example` como `secrets.py`, completar WiFi/API key y revisar los pines del ESP32-C3.

## Estructura

```text
redalex/
├── backend/    API Flask, dashboard y persistencia
├── firmware/   Firmware MicroPython para ESP32-C3
├── hardware/   Documentación de hardware y cableado
└── docs/       Arquitectura y sistema de diseño
```

## Próximos pasos

- [ ] Probar el firmware con el ESP32-C3 físico.
- [ ] Confirmar pines y dirección I2C del BMP280.
- [ ] Añadir migraciones de base de datos.
- [ ] Añadir observabilidad y alertas de nodos.
- [ ] Mejorar el historial de lecturas.
- [ ] Integrar la pantalla OLED.
- [ ] Validar operación de múltiples nodos WiFi.
- [ ] Investigar LoRa después de validar WiFi.

## Principios

Mantener la infraestructura simple, separar hardware/firmware/backend, no versionar secretos y agregar complejidad únicamente cuando exista una necesidad real.
