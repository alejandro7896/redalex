# Arquitectura de Red Alex

## Arquitectura actual

La primera versión de Red Alex utiliza una arquitectura deliberadamente simple:

ESP32 → WiFi → HTTPS → Flask → SQLAlchemy → SQLite

El primer nodo será RA-GDL-001.

## Principios

1. Mantener la infraestructura simple.
2. Evitar dependencias innecesarias.
3. Separar hardware, firmware y backend.
4. No almacenar secretos en el repositorio.
5. Diseñar la API independientemente del transporte.
6. Agregar infraestructura únicamente cuando exista una necesidad real.

## Evolución prevista

SQLite podrá ser sustituido posteriormente por MySQL o PostgreSQL.

WiFi será el primer mecanismo de comunicación.

LoRa será incorporado después de validar el funcionamiento de múltiples nodos WiFi.