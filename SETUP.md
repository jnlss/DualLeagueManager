# Guía de Instalación y Configuración

## 📋 Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git
- Navegador web moderno

## 🚀 Instalación en Windows

### 1. Clonar el Repositorio

```bash
git clone https://github.com/jnlss/DualLeagueManager.git
cd DualLeagueManager
```

### 2. Crear Entorno Virtual

```bash
# En Windows
python -m venv venv
venv\Scripts\activate

# Verifica que esté activado (el prompt debe mostrar (venv))
```

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto copiando `.env.example`:

```bash
copy .env.example .env
```

Edita el archivo `.env` y ajusta los valores si es necesario:

```env
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=tu-clave-secreta-aqui
DATABASE_URL=sqlite:///football_manager.db
```

### 5. Inicializar la Base de Datos

```bash
python src/database/init_db.py
```

Verifica que veas el mensaje de éxito:
```
✓ Base de datos inicializada correctamente
  - 2 usuarios creados
  - 2 clubes creados
  - 25 jugadores en mercado
```

### 6. Ejecutar la Aplicación

```bash
python src/app.py
```

La aplicación estará disponible en `http://localhost:5000`

## 📱 Usuarios de Prueba

La base de datos se inicializa con usuarios de prueba:

**Manager 1:**
- Email: `manager1@example.com`
- Contraseña: `password123`
- Club: FC Barcelona

**Manager 2:**
- Email: `manager2@example.com`
- Contraseña: `password123`
- Club: Real Madrid

## 🛑 Detener la Aplicación

Presiona `Ctrl + C` en la terminal donde está corriendo Flask.

## 🔄 Desarrollo

### Desactivar el Entorno Virtual

```bash
# En Windows
venv\Scripts\deactivate

# En Linux/Mac
source venv/bin/deactivate
```

### Activar de Nuevo

```bash
# En Windows
venv\Scripts\activate

# En Linux/Mac
source venv/bin/activate
```

### Estructura de Carpetas Importante

```
DualLeagueManager/
├── src/                    # Código fuente
│   ├── app.py             # Aplicación principal
│   ├── config.py          # Configuración
│   ├── database/
│   │   ├── models.py      # Modelos de BD
│   │   └── init_db.py     # Inicializador
│   ├── routes/            # Rutas/endpoints
│   └── templates/         # Plantillas HTML
├── static/                # Archivos estáticos
│   ├── css/
│   └── js/
├── data/                  # Base de datos SQLite
└── requirements.txt       # Dependencias Python
```

## 📌 Notas

- La base de datos se crea automáticamente en `data/football_manager.db`
- El archivo `.gitignore` previene que se suban archivos sensibles
- Para producción, cambia `FLASK_DEBUG=False` y usa un SECRET_KEY seguro
- La aplicación usa SQLite, no necesita servidor de BD externo

## 🆘 Solución de Problemas

**Error: "No module named 'flask'"**
- Asegúrate de haber activado el entorno virtual
- Ejecuta: `pip install -r requirements.txt`

**Error: "Port 5000 already in use"**
- Cambia el puerto en `src/app.py`: `app.run(port=5001)`
- O cierra la aplicación que está usando el puerto

**La base de datos no se inicializa**
- Elimina la carpeta `data/` si existe
- Ejecuta nuevamente: `python src/database/init_db.py`

## 📞 Contacto

Para preguntas o problemas, abre un issue en el repositorio.
