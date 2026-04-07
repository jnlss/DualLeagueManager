# Dual-League Manager

Una aplicación web de gestión de clubes de fútbol basada en las grandes ligas europeas (LaLiga, Premier League). Permite a los usuarios crear y gestionar su propio club, fichajes de jugadores, control de presupuesto y visualización de estadísticas.

## 📋 Tabla de Contenidos

- [Características](#características)
- [Requisitos del Sistema](#requisitos-del-sistema)
- [Instalación](#instalación)
- [Configuración](#configuración)
- [Uso](#uso)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [API Endpoints](#api-endpoints)
- [Base de Datos](#base-de-datos)
- [Autores](#autores)

## ✨ Características

- **Registro e Inicio de Sesión**: Sistema de autenticación seguro para usuarios
- **Gestión de Clubes**: Crear y editar clubes de fútbol con presupuesto inicial
- **Mercado de Fichajes**: Exploración de jugadores disponibles con filtros por posición y liga
- **Gestión de Plantilla**: Fichaje y liberación de jugadores (máximo 18 jugadores por equipo)
- **Control de Presupuesto**: Seguimiento del presupuesto del club
- **Estadísticas del Equipo**: Visualización de métricas y análisis del equipo
- **Sistema de Solicitudes**: Peticiones de fichaje entre clubes y jugadores

## 🔧 Requisitos del Sistema

- Python 3.8+
- SQLite3
- Navegador web moderno
- Git

## 📥 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/jnlss/DualLeagueManager.git
cd DualLeagueManager
```

### 2. Crear un entorno virtual

```bash
# En Windows
python -m venv venv
venv\Scripts\activate

# En Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Inicializar la base de datos

```bash
python src/database/init_db.py
```

## ⚙️ Configuración

### Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE=data/football_manager.db
```

### Base de Datos

La base de datos se inicializará automáticamente al ejecutar `init_db.py`. Contiene las siguientes tablas:

- `users`: Información de usuarios
- `clubs`: Datos de clubes
- `players`: Base de datos de jugadores disponibles
- `player_contracts`: Contratos activos
- `market_requests`: Solicitudes de fichaje
- `transactions`: Historial de transacciones

## 🚀 Uso

### Iniciar la aplicación

```bash
python src/app.py
```

La aplicación estará disponible en `http://localhost:5000`

### Crear cuenta

1. Accede a la página de registro
2. Selecciona tu rol (Club Manager o Jugador)
3. Completa el formulario
4. Inicia sesión con tus credenciales

### Gestionar tu Club

1. Crea tu club desde el dashboard
2. Define el nombre y presupuesto inicial
3. Accede al mercado de fichajes
4. Ficha jugadores según tu presupuesto
5. Gestiona tu plantilla (máximo 18 jugadores)

## 📁 Estructura del Proyecto

```
DualLeagueManager/
├── src/
│   ├── app.py                 # Aplicación principal (Flask)
│   ├── config.py              # Configuración
│   ├── database/
│   │   ├── __init__.py
│   │   ├── init_db.py         # Inicialización de BD
│   │   └── models.py          # Modelos de datos (ORM)
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py            # Rutas de autenticación
│   │   ├── clubs.py           # Rutas de clubes
│   │   ├── market.py          # Rutas del mercado
│   │   ├── transfers.py       # Rutas de fichajes
│   │   ├── stats.py           # Rutas de estadísticas
│   │   └── public.py          # Rutas públicas
│   ├── logic/
│   │   ├── __init__.py
│   │   ├── auth_logic.py      # Lógica de autenticación
│   │   ├── market_logic.py    # Lógica del mercado
│   │   ├── transfer_logic.py  # Lógica de fichajes
│   │   └── stats_logic.py     # Lógica de estadísticas
│   └── templates/
│       ├── base.html          # Plantilla base
│       ├── login.html
│       ├── register.html
│       ├── dashboard.html
│       ├── market.html
│       ├── transfers.html
│       ├── stats.html
│       └── public.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
├── data/
│   └── football_manager.db    # Base de datos SQLite
├── requirements.txt           # Dependencias de Python
├── .env.example              # Ejemplo de variables de entorno
├── .gitignore                # Archivos a ignorar en git
└── README.md                 # Este archivo
```

## 🔌 API Endpoints

### Autenticación
- `POST /auth/register` - Registrar nuevo usuario
- `POST /auth/login` - Iniciar sesión
- `GET /auth/logout` - Cerrar sesión

### Clubes
- `GET /api/clubs` - Listar clubes (públicos)
- `POST /api/clubs` - Crear un nuevo club
- `GET /api/clubs/<id>` - Obtener detalles del club
- `PUT /api/clubs/<id>` - Actualizar club
- `GET /api/clubs/<id>/squad` - Obtener plantilla del club

### Mercado
- `GET /api/market/players` - Listar jugadores disponibles
- `GET /api/market/players/<id>` - Detalles del jugador
- `GET /api/market/search` - Buscar jugadores con filtros

### Fichajes
- `POST /api/transfers/sign` - Fichar un jugador
- `POST /api/transfers/release` - Liberar un jugador
- `POST /api/transfers/request` - Crear solicitud de fichaje
- `GET /api/transfers/requests` - Listar solicitudes
- `PUT /api/transfers/requests/<id>` - Aceptar/rechazar solicitud

### Estadísticas
- `GET /api/stats/club/<id>` - Estadísticas del club
- `GET /api/stats/squad/<id>` - Estadísticas de la plantilla

## 🗄️ Base de Datos

### Tablas Principales

**Users**
```sql
id | email | password | role | created_at | updated_at
```

**Clubs**
```sql
id | name | manager_id | budget | available_budget | created_at
```

**Players**
```sql
id | name | position | rating | value | league | status
```

**Player_Contracts**
```sql
id | player_id | club_id | contract_type | salary | start_date | end_date
```

**Market_Requests**
```sql
id | from_club_id | to_player_id | status | created_at | response_date
```

## 👥 Autores

- Pablo Gómez Romero
- Juan Luis Sanz Toledano
- Arturo Márquez Avellan
- Andrés Moreno García

## 📄 Licencia

Este proyecto es desarrollado como parte de la asignatura de Ingeniería del Software.

## 📞 Soporte

Para reportar problemas o sugerencias, crear un issue en el repositorio.
