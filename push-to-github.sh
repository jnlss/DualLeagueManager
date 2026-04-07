#!/bin/bash
# Script para hacer push del repositorio a GitHub en Linux/Mac

cd "$(dirname "$0")"

echo ""
echo "========================================"
echo "Dual-League Manager - GitHub Push Script"
echo "========================================"
echo ""

# Verificar que git esté instalado
if ! command -v git &> /dev/null; then
    echo "Error: Git no está instalado"
    exit 1
fi

# Mostrar estado actual
echo "Estado actual del repositorio:"
git status

echo ""
echo "Configurando remote de GitHub..."
git remote remove origin 2>/dev/null
git remote add origin https://github.com/jnlss/DualLeagueManager.git

echo ""
echo "Haciendo push a GitHub (rama main)..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✓ Push exitoso!"
    echo "Repositorio disponible en: https://github.com/jnlss/DualLeagueManager"
else
    echo ""
    echo "✗ Error en el push"
    echo "Asegúrate de que:"
    echo "- Tu token de GitHub tiene permisos de push"
    echo "- Git está configurado correctamente"
fi

echo ""
