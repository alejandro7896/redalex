# Red Alex

**Red Alex** es una red IoT distribuida y de código abierto, diseñada para recopilar, transmitir, almacenar y visualizar datos del mundo físico.

El proyecto comenzó con un único sensor ambiental basado en ESP32 instalado en **El Taller de Alex**, en Guadalajara, México. La visión a largo plazo es convertirlo en una red modular de nodos IoT distribuidos capaces de operar mediante WiFi, LoRa y otras tecnologías de comunicación.

> Un nodo es un sensor.
> Muchos nodos se convierten en una red.

---

## 🚧 Estado del proyecto

**Desarrollo temprano / experimental**

El objetivo actual es deliberadamente simple:

**RA-GDL-001 → WiFi → API REST → Base de datos**

El primer hito es transmitir telemetría ambiental de forma confiable desde el primer nodo físico y almacenarla en el servidor.

Prioridades actuales:

* [ ] API REST con Flask
* [ ] Autenticación de nodos
* [ ] Almacenamiento de telemetría con SQLite
* [ ] Modelos `Node` y `Reading`
* [ ] Endpoint de recepción de telemetría
* [ ] Conectar `RA-GDL-001`
* [ ] Consultar lecturas históricas
* [ ] Dashboard básico
* [ ] Desplegar nodos WiFi adicionales

---

## 🌎 Visión

Red Alex no pretende ser únicamente un proyecto de estación meteorológica.

La visión es construir una **infraestructura IoT distribuida y abierta** capaz de soportar diferentes tipos de sensores y aplicaciones.

Las primeras variables incluyen:

* Temperatura
* Humedad relativa
* Presión atmosférica
* Voltaje de batería

En el futuro podrán existir nodos capaces de medir:

* Calidad del aire
* PM2.5 / PM10
* Precipitación
* Velocidad y dirección del viento
* Radiación UV
* Humedad del suelo
* Ruido ambiental
* Otras variables del entorno

La red ambiental es la primera implementación práctica de la plataforma.

---

## 📍 Primer nodo

### `RA-GDL-001`

El primer nodo de Red Alex está instalado en **El Taller de Alex**, en Guadalajara, México.

Hardware inicial:

* ESP32-C3
* DHT22
* BMP280
* Pantalla OLED de 0.96"
* Batería Li-ion 18650
* Circuitería de administración de batería
* Gabinete impreso en 3D

El primer prototipo nació originalmente como un sensor ambiental IoT independiente y posteriormente se convirtió en la base de Red Alex.

---

## 🏗️ Arquitectura inicial

```text
┌───────────────────┐
│    RA-GDL-001     │
│      ESP32-C3     │
└─────────┬─────────┘
          │
          │ WiFi / HTTPS
          ▼
┌───────────────────┐
│     API Flask     │
│    /api/v1/...    │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│    SQLAlchemy     │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│      SQLite       │
└───────────────────┘
```

Durante la fase inicial se utiliza SQLite.

La capa de base de datos se implementa mediante SQLAlchemy para evitar acoplar la aplicación directamente a un motor específico y facilitar una futura migración a MySQL, PostgreSQL u otra base de datos.

---

## 🧰 Tecnologías

### Backend

* Python
* Flask
* Flask-SQLAlchemy
* SQLAlchemy
* SQLite
* API REST

### Sistemas embebidos

* ESP32
* MicroPython / C++ según las necesidades futuras
* Sensores ambientales

### Infraestructura futura

* LoRa
* Gateways LoRa
* Nodos alimentados por energía solar
* AWS
* MySQL / PostgreSQL
* Dashboard público
* Visualización histórica
* Monitoreo del estado de los dispositivos

---

## 📡 API planeada

Ejemplo de envío de telemetría:

```http
POST /api/v1/readings
Authorization: Bearer <NODE_API_KEY>
Content-Type: application/json
```

Ejemplo de payload:

```json
{
  "temperature": 28.1,
  "humidity": 56.4,
  "pressure": 844.2,
  "battery_voltage": 4.06,
  "firmware_version": "0.1.0"
}
```

Cada nodo tendrá sus propias credenciales.

La API key identificará al nodo que transmite los datos, evitando depender de un `node_id` enviado libremente por el dispositivo.

---

## 🔐 Seguridad

Los secretos y credenciales operativas **nunca deben almacenarse en este repositorio**.

La siguiente información debe permanecer privada:

* API keys
* Contraseñas de base de datos
* Variables de entorno
* Credenciales de infraestructura
* Coordenadas exactas de nodos alojados en domicilios particulares

La configuración sensible deberá almacenarse mediante variables de entorno.

Ejemplo:

```env
SECRET_KEY=change-me
DATABASE_URL=sqlite:///redalex.db
```

Los archivos `.env` y las bases de datos locales deben excluirse de Git.

---

## 📁 Estructura del proyecto

La intención es que el repositorio evolucione hacia un monorepo que contenga el ecosistema completo de Red Alex.

```text
redalex/
│
├── backend/
│   └── API Flask
│
├── firmware/
│   └── Firmware para ESP32
│
├── hardware/
│   └── Esquemáticos, PCB y gabinetes
│
├── docs/
│   └── Arquitectura y documentación
│
└── README.md
```

Se agregarán componentes únicamente cuando el proyecto realmente los necesite.

El objetivo es evitar infraestructura innecesaria y complejidad prematura.

---

## 🗺️ Roadmap

### Fase 1 — Primer nodo conectado

* Backend Flask
* Base de datos
* Autenticación de nodos
* Recepción de telemetría
* `RA-GDL-001` en línea

### Fase 2 — Red WiFi

Desplegar múltiples nodos en Guadalajara utilizando infraestructura WiFi existente.

Objetivos:

* Validar arquitectura multi-nodo
* Medir confiabilidad
* Mejorar firmware
* Monitorear salud de los nodos
* Desarrollar herramientas de visualización

### Fase 3 — Plataforma pública

* Dashboard público
* Datos históricos
* Mapa aproximado de nodos
* Documentación pública
* Registro comunitario de nodos
* API pública

### Fase 4 — LoRa

Desarrollar nodos exteriores autónomos utilizando:

* LoRa
* Batería
* Carga solar
* Deep sleep
* Gateways con conexión a Internet

### Fase 5 — Red ambiental distribuida

Expandir capacidades y cobertura geográfica, mejorando:

* Calidad de los datos
* Calibración
* Confiabilidad
* Eficiencia energética
* Observabilidad de la red
* Análisis ambiental

---

## 🧪 Objetivos de ingeniería

Red Alex también está pensado como un experimento de ingeniería a largo plazo.

Algunos temas que el proyecto puede explorar:

* Sistemas IoT distribuidos
* Sistemas embebidos
* Comunicaciones inalámbricas
* Dispositivos de bajo consumo
* Autenticación de dispositivos
* Infraestructura cloud
* Pipelines de telemetría
* Series temporales
* Sensores ambientales
* Calibración
* Calidad de datos
* Edge computing
* Tolerancia a fallos
* Electrónica para exteriores
* IoT alimentado por energía solar

Los errores, fallas y cambios de diseño forman parte del proyecto y deberán documentarse cuando sea posible.

---

## 📊 Calidad de datos

Tener muchos sensores no significa automáticamente tener buenos datos.

En futuras versiones de Red Alex se podrán desarrollar mecanismos para evaluar la confiabilidad de cada nodo considerando factores como:

* Modelo del sensor
* Condiciones de instalación
* Calibración
* Comportamiento histórico
* Comparación con nodos cercanos
* Versión de firmware
* Estado del sensor
* Exposición ambiental

En el futuro podría implementarse un **Node Quality Score** para distinguir mediciones experimentales de datos con mayor nivel de confianza.

---

## 🤝 Comunidad

La visión a largo plazo es permitir que makers, estudiantes, ingenieros, escuelas e investigadores puedan construir nodos compatibles con Red Alex.

Un flujo futuro podría ser:

```text
Construir nodo
    ↓
Instalar firmware
    ↓
Registrar dispositivo
    ↓
Recibir credenciales
    ↓
Conectarse a Red Alex
    ↓
Compartir datos ambientales
```

La intención es mantener la participación accesible sin abandonar estándares razonables de seguridad y calidad de datos.

---

## 🎓 Educación e investigación

Red Alex también puede convertirse en una plataforma educativa y de investigación para temas como:

* Desarrollo IoT
* Electrónica
* Redes
* Monitoreo ambiental
* Sistemas distribuidos
* Cloud computing
* Programación embebida

La infraestructura podría utilizarse en el futuro para proyectos universitarios, talleres, experimentos de estudiantes, datasets y trabajos de investigación.

---

## 📜 Licencia

El software publicado como parte de Red Alex está pensado para ser de código abierto.

Licencia propuesta:

**MIT**

Los diseños de hardware y datasets podrán utilizar licencias distintas cuando sean publicados.

---

## 👨‍💻 Autor

**Alex**

Ingeniero en Sistemas Computacionales, entusiasta de la electrónica, educador, maker y creador de **El Taller de Alex**.

Red Alex se desarrolla públicamente como un proyecto de ingeniería a largo plazo, plataforma de aprendizaje e infraestructura IoT experimental.

---

## ⚡ Filosofía

Red Alex sigue un principio simple:

**Construir primero la versión útil más pequeña.**

Sin microservicios innecesarios.
Sin arquitectura distribuida prematura.
Sin infraestructura agregada únicamente porque se ve impresionante.

Primero:

**hacer que un nodo funcione de forma confiable.**

Después hacer que funcionen dos.

Y luego construir la red.
