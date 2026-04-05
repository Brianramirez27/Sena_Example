# 🏷️ Brands CRUD — FastAPI + PostgreSQL

Proyecto CRUD completo para gestión de **marcas (brands)**, desarrollado con FastAPI y PostgreSQL.  
Cumple los requerimientos del módulo SENA: conexión a BD, operaciones CRUD, estándar de codificación y versionamiento.

---

## 📋 Requerimientos del módulo (checklist)

- [x] Conexión a base de datos (PostgreSQL via SQLAlchemy)
- [x] Aplicar CRUD — Create, Read, Update, Delete
- [x] Herramientas de versionamiento (Git + GitHub)
- [x] Estándar de codificación definido (PEP8, estructura por capas)

---

## 🗂 Estructura del proyecto

```
crud_brands/
├── app/
│   ├── __init__.py
│   ├── main.py          # Punto de entrada FastAPI
│   ├── database.py      # Conexión PostgreSQL (SQLAlchemy)
│   ├── models.py        # Modelos ORM (Brand, Status)
│   ├── schemas.py       # Validación con Pydantic
│   └── routers/
│       ├── brands.py    # Endpoints CRUD /api/brands
│       └── status.py    # Endpoints /api/status
├── templates/
│   └── index.html       # Frontend HTML + CSS + JS
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio
```bash
git clone https://github.com/TU_USUARIO/crud_brands.git
cd crud_brands
```

### 2. Crear entorno virtual
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar base de datos
```bash
cp .env.example .env
# Edita .env con tus credenciales de PostgreSQL
```

Crea la base de datos en PostgreSQL:
```sql
CREATE DATABASE brands_db;
```

### 5. Ejecutar el servidor
```bash
uvicorn app.main:app --reload
```

Abre: **http://localhost:8000**  
Documentación automática: **http://localhost:8000/docs**

---

## 📡 Endpoints API

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/api/brands/` | Listar todas las marcas |
| GET | `/api/brands/{id}` | Obtener marca por ID |
| POST | `/api/brands/` | Crear nueva marca |
| PUT | `/api/brands/{id}` | Actualizar marca |
| DELETE | `/api/brands/{id}` | Eliminar marca |
| GET | `/api/status/` | Listar estados |
| POST | `/api/status/` | Crear estado |

---

## 🗄️ Modelo de datos

**Tabla `status`**
```sql
status_id       SERIAL PRIMARY KEY
status_name     VARCHAR(50)
status_description TEXT
status_color_code VARCHAR(7)
```

**Tabla `brands`**
```sql
brand_id        SERIAL PRIMARY KEY
brand_name      VARCHAR(255)
brand_status_id INT FK -> status.status_id
brand_slug      VARCHAR(255) UNIQUE
brand_created_at TIMESTAMP
brand_updated_at TIMESTAMP
```

---

## 🛠 Tecnologías

- **Backend**: Python 3.11 · FastAPI · SQLAlchemy
- **Base de datos**: PostgreSQL
- **Frontend**: HTML5 · CSS3 · JavaScript (Vanilla)
- **Versionamiento**: Git · GitHub

---

## 👤 Autor

Proyecto SENA — Módulo: Codificación de módulos del software según requerimientos del proyecto
