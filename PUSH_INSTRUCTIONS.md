# INSTRUCCIONES PARA HACER PUSH A GITHUB

## Opción 1: Desde Windows (Recomendado)

### Con Git Bash:
```bash
cd "C:\Users\tu-usuario\Music\DualLeagueManager"
./push-to-github.sh
```

### Con PowerShell/CMD:
```cmd
cd C:\Users\tu-usuario\Music\DualLeagueManager
push-to-github.bat
```

## Opción 2: Comandos Manuales

### Configurar git (primera vez):
```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu-email@example.com"
```

### Hacer push:
```bash
cd DualLeagueManager
git remote add origin https://github.com/jnlss/DualLeagueManager.git
git branch -M main
git push -u origin main
```

### Si Git pide autenticación:
- Usa tu token como contraseña: `<TOKEN_REDACTED>`
- O configura GitHub Desktop desde Windows

## Opción 3: Usar GitHub Desktop (Más Fácil)

1. Descarga GitHub Desktop: https://desktop.github.com/
2. Inicia sesión con tu cuenta de GitHub
3. Selecciona "File > Add Local Repository"
4. Navega a la carpeta DualLeagueManager
5. Haz clic en "Publish repository"
6. Marca como "Private"
7. Haz clic en "Publish Repository"

## Verificar que el push fue exitoso

Una vez hecho el push, verifica en:
https://github.com/jnlss/DualLeagueManager

Deberías ver:
- ✓ Repositorio privado
- ✓ Branch main con todos los archivos
- ✓ Commits con la historia del proyecto

## Archivos Importantes en el Repositorio

- `README.md` - Guía principal del proyecto
- `SETUP.md` - Instrucciones de instalación
- `ARCHITECTURE.md` - Documentación técnica
- `requirements.txt` - Dependencias Python
- `src/` - Código fuente de la aplicación
- `static/` - CSS y JavaScript
- `.gitignore` - Archivos no comitidos
- `.env.example` - Template de configuración

## Próximos Pasos

1. ✓ Clonar: `git clone https://github.com/jnlss/DualLeagueManager.git`
2. ✓ Instalar: Ver `SETUP.md`
3. ✓ Ejecutar: `python src/app.py`
