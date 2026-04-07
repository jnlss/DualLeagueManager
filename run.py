"""Script para ejecutar la aplicación Dual-League Manager"""
import os
import sys

# Agregar la carpeta src al path para que pueda importar módulos
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Importar la aplicación
from app import create_app

if __name__ == '__main__':
    # Crear la aplicación
    app = create_app(os.getenv('FLASK_ENV', 'development'))
    
    # Ejecutar con puerto 5000
    print("=" * 60)
    print("🚀 Iniciando Dual-League Manager")
    print("=" * 60)
    print("📍 Abre tu navegador en: http://localhost:5000")
    print("📊 Credenciales de prueba:")
    print("   Email: manager1@example.com")
    print("   Contraseña: password123")
    print("⏹️  Para detener: Presiona Ctrl + C")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
