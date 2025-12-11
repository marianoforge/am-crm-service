# 🗄️ Explicación: Base de Datos y Migraciones

## ❓ Pregunta: ¿Qué pasa cuando clonan el repo?

**Respuesta corta**:

- ✅ **NO** tendrán tus usuarios ni clientes (base de datos vacía)
- ✅ **SÍ** se crearán las tablas automáticamente (migraciones)
- ✅ Tendrán que crear usuarios manualmente o usar el script

---

## 📋 Cómo Funciona

### 1. **Lo que SÍ se sube al repo** ✅

**Migraciones (estructura de tablas)**:

```
alembic/versions/001_initial_migration.py  ← ✅ Se sube al repo
```

Esto contiene la **estructura** de las tablas (CREATE TABLE), pero **NO los datos**.

**Scripts de utilidad**:

```
scripts/  ← ✅ Directorio para scripts futuros (actualmente vacío)
```

---

### 2. **Lo que NO se sube al repo** ❌

**Base de datos (datos)**:

```yaml
# docker-compose.yml
volumes:
  - postgres_data:/var/lib/postgresql/data  ← ❌ Volumen de Docker (local)
```

- La base de datos está en un **volumen de Docker**
- Los volúmenes de Docker **NO se suben a Git**
- Cada desarrollador tiene su propia base de datos local

**Uploads (archivos)**:

```yaml
volumes:
  - uploads_data:/app/uploads  ← ❌ Volumen de Docker (local)
```

- Los archivos subidos están en un volumen
- **NO se suben al repo**

---

## 🔄 Proceso cuando alguien clona el repo

### Paso 1: Clonar

```bash
git clone <repo-url>
cd am-crm-service
```

### Paso 2: Levantar Docker

```bash
docker-compose up -d
```

**¿Qué pasa automáticamente?**

1. **PostgreSQL se inicia** (base de datos vacía)
2. **Migraciones se ejecutan automáticamente**:
   ```bash
   # En Dockerfile línea 25:
   alembic upgrade head  # ← Crea las tablas automáticamente
   ```
3. **Base de datos lista** (sin usuarios - cada uno crea los suyos)

### Paso 3: Resultado

✅ **Tablas creadas** (users, customers)
❌ **Sin usuarios** (cada uno crea los suyos vía Swagger)
❌ **Sin clientes**
❌ **Sin archivos subidos**

---

## 📊 Estado de la Base de Datos

### En tu máquina (local):

```
✅ Tablas: users, customers
✅ Datos: Tus usuarios y clientes
✅ Archivos: Tus uploads
```

### Cuando clonan el repo:

```
✅ Tablas: users, customers (creadas por migraciones)
❌ Datos: Vacío (sin usuarios ni clientes)
❌ Archivos: Vacío (sin uploads)
```

---

## 🎯 Cómo crear datos iniciales

### Opción 1: Swagger UI (Recomendado)

1. Abrir http://localhost:8000/docs
2. `POST /api/v1/auth/register` - Crear usuario
3. Usar botón **"Authorize"** para autenticarte
4. `POST /api/v1/customers/` - Crear clientes

---

## ✅ Esto es CORRECTO y ESPERADO

**Por qué es así**:

1. **Separación de código y datos**:

   - Código (migraciones) → Repo
   - Datos (usuarios, clientes) → Base de datos local

2. **Cada desarrollador tiene su entorno**:

   - No quieres que tus datos interfieran con otros
   - Cada uno prueba con sus propios datos

3. **Producción separada**:
   - En producción, la BD está en un servidor separado
   - No se mezcla con desarrollo

---

## 🔍 Verificación

### ¿Las migraciones están en el repo?

```bash
ls alembic/versions/
# ✅ 001_initial_migration.py está ahí
```

### ¿La base de datos está en el repo?

```bash
# ❌ NO - está en volumen de Docker
docker volume ls
# postgres_data (volumen local)
```

### ¿Se ejecutan automáticamente?

```bash
# ✅ SÍ - en Dockerfile línea 25:
alembic upgrade head  # Se ejecuta al iniciar
```

---

## 📝 Resumen

| Elemento          | ¿Se sube al repo? | ¿Qué contiene?                      |
| ----------------- | ----------------- | ----------------------------------- |
| **Migraciones**   | ✅ SÍ             | Estructura de tablas (CREATE TABLE) |
| **Base de datos** | ❌ NO             | Datos (usuarios, clientes)          |
| **Uploads**       | ❌ NO             | Archivos subidos                    |
| **Scripts**       | ✅ SÍ             | Directorio para scripts futuros     |

**Resultado cuando clonan**:

- ✅ Tablas creadas automáticamente
- ❌ Base de datos vacía (sin datos)
- ✅ Cada uno crea usuarios/clientes vía Swagger UI

---

## ✅ Conclusión

**Está configurado correctamente**.

Cuando alguien clone el repo:

1. Las **tablas se crearán automáticamente** (migraciones)
2. La **base de datos estará vacía** (sin tus datos)
3. Tendrán que **crear usuarios/clientes** manualmente o con scripts

**Esto es lo esperado y correcto** para un proyecto profesional. 👍
