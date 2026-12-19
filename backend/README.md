# Backend de Red Alex

Backend Flask para la landing pública, administración de nodos y recepción de telemetría.

## Estado

Implementado:

- landing pública en `/`;
- dashboard administrativo en `/admin/login`;
- alta y revocación de nodos;
- generación de API keys almacenadas con hash;
- protección CSRF para formularios del dashboard;
- modelos `Node` y `Reading`;
- recepción autenticada en `POST /api/v1/readings`;
- almacenamiento SQLite mediante Flask-SQLAlchemy;
- health check en `GET /api/v1/health`;
- tests de health, dashboard, autenticación y telemetría.

## Desarrollo local en Windows

```powershell
cd backend
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:ADMIN_USERNAME = "admin"
$env:ADMIN_PASSWORD = "elige-una-clave-local"
& .\.venv\Scripts\python.exe run.py
```

URLs:

- `http://127.0.0.1:5000/`
- `http://127.0.0.1:5000/admin/login`
- `http://127.0.0.1:5000/api/v1/health`

## Producción

Configura estas variables en el entorno del proceso o en el `.env` ignorado por Git:

```env
ENVIRONMENT=production
SECRET_KEY=<secreto-largo-y-aleatorio>
DATABASE_URL=sqlite:///redalex.db
ADMIN_USERNAME=admin
ADMIN_PASSWORD_HASH=<hash-de-werkzeug>
SESSION_COOKIE_SECURE=true
```

Genera el hash con:

```powershell
python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('CAMBIA_ESTA_CLAVE'))"
```

En Windows puedes usar Waitress:

```powershell
python -m pip install waitress
waitress-serve --listen=127.0.0.1:8000 run:app
```

En un servidor público usa HTTPS mediante un reverse proxy, configura respaldos de la base de datos y no uses el servidor de desarrollo de Flask.

## API de lecturas

```http
POST /api/v1/readings
Authorization: Bearer rax_...
Content-Type: application/json
```

Payload aceptado:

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

Debe existir al menos una medición numérica. `measured_at` es opcional; si falta, el backend usa la hora de recepción. Las API keys inválidas o revocadas reciben `401`.

## Validación

```powershell
& .\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

La base se crea automáticamente con `db.create_all()` en esta fase inicial. Antes de evolucionar el esquema en producción se deben agregar migraciones.
