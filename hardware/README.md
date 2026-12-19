# Hardware

Documentación del hardware de los nodos Red Alex.

## Primer nodo

`RA-GDL-001` está pensado para:

- ESP32-C3;
- DHT22;
- BMP280;
- pantalla OLED de 0.96 pulgadas;
- batería Li-ion 18650;
- circuito de administración de batería;
- gabinete impreso en 3D.

## Estado actual

El firmware ya define una primera integración para DHT22 y BMP280, pero todavía falta consolidar y publicar el cableado definitivo del nodo.

Pendientes:

- [ ] Diagrama de conexiones.
- [ ] Lista de materiales.
- [ ] Pines definitivos del ESP32-C3.
- [ ] Dirección I2C confirmada del BMP280.
- [ ] Esquemático de alimentación y batería.
- [ ] Diseño del gabinete.
- [ ] Archivos STL/STEP.
- [ ] Pruebas de consumo y autonomía.
