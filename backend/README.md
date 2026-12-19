# Backend de Red Alex

## Desarrollo local

```powershell
.\.venv\Scripts\Activate.ps1
$env:ADMIN_PASSWORD = "elige-una-clave-local"
python run.py
```

Dashboard: `http://127.0.0.1:5000/admin/login`

## Configuración de producción

Genera un hash de contraseña y configura las variables en el entorno del proceso (o en el `.env` ignorado por Git):

```powershell
python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('CAMBIA_ESTA_CLAVE'))"
```

Variables requeridas:

```env
ENVIRONMENT=production
SECRET_KEY=<secreto-largo-y-aleatorio>
DATABASE_URL=sqlite:///redalex.db
ADMIN_USERNAME=admin
ADMIN_PASSWORD_HASH=<hash-generado>
SESSION_COOKIE_SECURE=true
```

En producción sirve `run:app` con un servidor WSGI detrás de HTTPS y configura respaldos de la base de datos. No uses `python run.py` como servidor público.

## Alta y telemetría

1. Entra al dashboard y crea un nodo con su `Node ID`.
2. Copia la API key; se muestra una sola vez.
3. Envía lecturas con `Authorization: Bearer <API_KEY>`:

```http
POST /api/v1/readings
Content-Type: application/json
Authorization: Bearer rax_...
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

La API identifica el nodo por la key, no por un `node_id` enviado por el dispositivo. Las keys se almacenan hasheadas y pueden revocarse desde el dashboard.

## Validación

```powershell
python -m unittest discover -s tests -v
```
