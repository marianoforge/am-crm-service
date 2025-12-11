# CRM Service API

API REST para gestión de clientes construida con FastAPI, PostgreSQL y OAuth2/JWT.

## 🚀 Inicio Rápido

### Requisitos

- Docker y Docker Compose

### 1. Levantar el Proyecto

```bash
# Clonar el repositorio
git clone <repository-url>
cd am-crm-service

# Iniciar los servicios
docker-compose up -d

# Ejecutar migraciones de base de datos
docker-compose exec api alembic upgrade head
```

### 2. Verificar que Funciona

```bash
# Health check
curl http://localhost:8000/health
# Respuesta: {"status":"healthy"}
```

Abre en tu navegador: **http://localhost:8000/docs**

---

## 📝 Cómo Usar la API

### Paso 1: Registrar un Usuario

1. En Swagger UI (http://localhost:8000/docs), ve al endpoint **`POST /api/v1/auth/register`**
2. Haz clic en **"Try it out"**
3. Completa el formulario:

```json
{
  "email": "tu-email@example.com",
  "password": "tu-password-segura",
  "full_name": "Tu Nombre"
}
```

4. Haz clic en **"Execute"**
5. Deberías ver **Status: 201 Created** con los datos del usuario

### Paso 2: Autenticarte con el Botón "Authorize"

1. Haz clic en el botón verde **"Authorize"** 🔒 (arriba a la derecha en Swagger)
2. Se abrirá un modal con el formulario de login
3. Completa:
   - **username**: `tu-email@example.com`
   - **password**: `tu-password-segura`
   - (Deja `client_id` y `client_secret` vacíos)
4. Haz clic en **"Authorize"**
5. Haz clic en **"Close"**

¡Listo! Ahora todos los endpoints protegidos funcionarán automáticamente. El candado aparecerá desbloqueado 🔓.

### Paso 3: Probar los Endpoints

Ya autenticado, puedes probar:

#### Crear un Cliente

- Endpoint: **`POST /api/v1/customers/`**
- Body:

```json
{
  "customer_id": "CUST001",
  "name": "John",
  "surname": "Doe"
}
```

#### Listar Clientes

- Endpoint: **`GET /api/v1/customers/`**

#### Ver un Cliente

- Endpoint: **`GET /api/v1/customers/{id}`**

#### Actualizar Cliente

- Endpoint: **`PUT /api/v1/customers/{id}`**
- Body:

```json
{
  "name": "Jane",
  "surname": "Smith"
}
```

#### Subir Foto de Cliente

- Endpoint: **`POST /api/v1/customers/{id}/photo`**
- Selecciona un archivo de imagen

#### Eliminar Cliente

- Endpoint: **`DELETE /api/v1/customers/{id}`**

---

## 🏗️ Arquitectura

```
am-crm-service/
├── app/
│   ├── api/v1/endpoints/    # Endpoints REST
│   ├── core/                # Configuración y seguridad
│   ├── db/                  # Base de datos
│   ├── models/              # Modelos SQLAlchemy
│   ├── schemas/             # Schemas Pydantic
│   ├── services/            # Lógica de negocio
│   └── main.py              # Aplicación principal
├── alembic/                 # Migraciones
├── tests/                   # Tests
├── docker-compose.yml       # Configuración Docker
└── requirements.txt         # Dependencias
```

---

## 🔧 Comandos Útiles

### Gestión de Contenedores

```bash
# Ver logs
docker-compose logs -f api

# Reiniciar servicios
docker-compose restart

# Detener todo
docker-compose down

# Reconstruir (después de cambios en requirements.txt)
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Migraciones de Base de Datos

```bash
# Ver estado actual
docker-compose exec api alembic current

# Aplicar migraciones
docker-compose exec api alembic upgrade head

# Crear nueva migración
docker-compose exec api alembic revision --autogenerate -m "descripcion"

# Revertir última migración
docker-compose exec api alembic downgrade -1
```

### Tests

```bash
# Ejecutar todos los tests
docker-compose exec api pytest

# Con cobertura
docker-compose exec api pytest --cov=app

# Test específico
docker-compose exec api pytest tests/test_auth.py
```

### Base de Datos

```bash
# Acceder a PostgreSQL
docker-compose exec db psql -U crm_user -d crm_db

# Ver tablas
docker-compose exec db psql -U crm_user -d crm_db -c "\dt"

# Backup
docker-compose exec db pg_dump -U crm_user crm_db > backup.sql

# Restore
docker-compose exec -T db psql -U crm_user crm_db < backup.sql
```

---

## 🔒 Seguridad

### Características de Seguridad Implementadas

- ✅ **Autenticación OAuth2 con JWT**: Tokens seguros con expiración
- ✅ **Hash de contraseñas**: bcrypt para almacenamiento seguro
- ✅ **Prevención SQL Injection**: SQLAlchemy ORM
- ✅ **Validación de datos**: Pydantic schemas
- ✅ **Validación de imágenes**: Tipo y tamaño de archivo
- ✅ **CORS configurado**: Controlado por middleware

### Variables de Entorno (Producción)

```bash
# Copiar archivo de ejemplo
cp env.example .env

# Editar .env con valores de producción
# IMPORTANTE: Cambiar SECRET_KEY en producción
```

Variables importantes:

- `SECRET_KEY`: Clave secreta para JWT (cambiar en producción)
- `DATABASE_URL`: URL de conexión a PostgreSQL
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Duración del token (default: 30 min)
- `MAX_UPLOAD_SIZE_MB`: Tamaño máximo de imágenes (default: 5MB)

---

## 📚 Documentación API

### Swagger UI (Interactivo)

http://localhost:8000/docs

### ReDoc (Documentación)

http://localhost:8000/redoc

### Endpoints Disponibles

#### Autenticación

- `POST /api/v1/auth/register` - Registrar usuario
- `POST /api/v1/auth/login` - Iniciar sesión
- `GET /api/v1/auth/me` - Obtener usuario actual

#### Clientes (Requieren autenticación)

- `GET /api/v1/customers/` - Listar clientes
- `GET /api/v1/customers/{id}` - Obtener cliente
- `POST /api/v1/customers/` - Crear cliente
- `PUT /api/v1/customers/{id}` - Actualizar cliente
- `DELETE /api/v1/customers/{id}` - Eliminar cliente
- `POST /api/v1/customers/{id}/photo` - Subir foto

---

## 🧪 Testing

El proyecto incluye tests unitarios e integración:

```bash
# Ejecutar todos los tests
docker-compose exec api pytest

# Con detalle
docker-compose exec api pytest -v

# Con cobertura
docker-compose exec api pytest --cov=app --cov-report=html
```

---

## 🐛 Solución de Problemas

### Puerto 5432 ocupado

Si ya tienes PostgreSQL corriendo localmente:

```yaml
# En docker-compose.yml, cambiar:
ports:
  - "5433:5432" # Usar puerto 5433 en lugar de 5432
```

### Error al conectar a la base de datos

```bash
# Verificar que PostgreSQL esté listo
docker-compose exec db pg_isready -U crm_user

# Ver logs de la base de datos
docker-compose logs db
```

### Reinicio completo

```bash
# Eliminar todo (¡cuidado! Borra la base de datos)
docker-compose down -v

# Reconstruir desde cero
docker-compose up -d --build
docker-compose exec api alembic upgrade head
```

---

## 📦 Stack Tecnológico

- **Framework**: FastAPI 0.109.0
- **Base de datos**: PostgreSQL 15
- **ORM**: SQLAlchemy 2.0
- **Migraciones**: Alembic
- **Autenticación**: OAuth2 + JWT (python-jose)
- **Hash de contraseñas**: bcrypt (passlib)
- **Validación**: Pydantic 2.5
- **Testing**: pytest
- **Contenedores**: Docker + Docker Compose

---

## 🎯 Principios de Diseño

### Clean Architecture

- **Separación de responsabilidades**: Models, Services, Schemas, Endpoints
- **Dependency Injection**: Sistema de dependencias de FastAPI
- **Repository Pattern**: Services abstraen operaciones de BD

### 12-Factor App

- ✅ Configuración via variables de entorno
- ✅ Dependencias explícitas (requirements.txt)
- ✅ Procesos stateless
- ✅ Puerto asignado via variable de entorno
- ✅ Logs a stdout

### Security Best Practices

- Passwords nunca en texto plano
- Tokens JWT con expiración
- Validación de inputs
- Prevención de inyecciones SQL
- CORS configurado

---

## 🚢 Deployment

### Variables de Entorno para Producción

```bash
DATABASE_URL=postgresql://user:password@host:5432/dbname
SECRET_KEY=<generar-clave-segura-aquí>
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DEBUG=False
```

### Generar SECRET_KEY segura

```python
import secrets
print(secrets.token_urlsafe(32))
```

### Consideraciones de Producción

- [ ] Usar HTTPS siempre
- [ ] Configurar CORS con orígenes específicos
- [ ] Usar base de datos managed (AWS RDS, etc.)
- [ ] Implementar rate limiting
- [ ] Configurar logs y monitoring
- [ ] Usar almacenamiento en la nube para imágenes (S3)
- [ ] Configurar backups automáticos
- [ ] Implementar health checks
- [ ] Usar secretos seguros (no hardcodeados)

---

## 📄 Licencia

Este proyecto es parte del proceso de reclutamiento de The Agile Monkeys.

---

## 🤝 Contacto

Para preguntas o issues, contactar al equipo via Slack.

---

## 📝 Notas

### Crear Usuario para Probar

Para crear un usuario y empezar a usar la API:

1. Abre Swagger UI: http://localhost:8000/docs
2. Ve al endpoint **`POST /api/v1/auth/register`**
3. Haz clic en **"Try it out"**
4. Completa el formulario con tus datos
5. Haz clic en **"Execute"**

¡Listo! Ya tienes un usuario registrado y puedes usar el botón **"Authorize"** para autenticarte.
