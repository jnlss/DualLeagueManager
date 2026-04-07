@echo off
REM Script para hacer push del repositorio a GitHub en Windows
REM Ejecutar desde Windows PowerShell o CMD

setlocal enabledelayedexpansion

cd %~dp0

echo.
echo ========================================
echo Dual-League Manager - GitHub Push Script
echo ========================================
echo.

REM Verificar que git esté instalado
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Git no está instalado o no está en PATH
    pause
    exit /b 1
)

REM Mostrar estado actual
echo Estado actual del repositorio:
git status

echo.
echo Configurando remote de GitHub...
git remote remove origin 2>nul
git remote add origin https://github.com/jnlss/DualLeagueManager.git

echo.
echo Haciendo push a GitHub (rama main)...
git push -u origin main

if %errorlevel% equ 0 (
    echo.
    echo ✓ Push exitoso!
    echo Repositorio disponible en: https://github.com/jnlss/DualLeagueManager
) else (
    echo.
    echo ✗ Error en el push
    echo Asegúrate de que:
    echo - Tu token de GitHub tiene permisos de push
    echo - Git está configurado correctamente
)

echo.
pause
