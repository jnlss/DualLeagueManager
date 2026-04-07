# ⚡ Quick Start - Dual-League Manager

**Para empezar en 5 minutos:**

## Windows

```bash
# 1. Abrir PowerShell en la carpeta del proyecto
cd C:\Users\juanl\Music\DualLeagueManager

# 2. Crear entorno virtual
python -m venv venv
venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Inicializar BD
python src/database/init_db.py

# 5. Ejecutar
python src/app.py

# Acceder a: http://localhost:5000
# Usuario: manager1@example.com
# Contraseña: password123
```

## Linux / Mac

```bash
cd DualLeagueManager

# Crear entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar
pip install -r requirements.txt
python src/database/init_db.py

# Ejecutar
python src/app.py

# http://localhost:5000
```

## Push a GitHub

```bash
# Windows
push-to-github.bat

# Linux/Mac
bash push-to-github.sh
```

---

**URL Repositorio:** https://github.com/jnlss/DualLeagueManager
