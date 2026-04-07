"""Aplicación principal Flask"""
import os
from flask import Flask, render_template, redirect, url_for
from flask_login import LoginManager, login_required
from src.config import config
from src.database.models import db, User
from src.routes import auth_bp, clubs_bp, market_bp, transfers_bp, stats_bp, public_bp

def create_app(config_name='development'):
    """Factory para crear la aplicación Flask"""
    
    app = Flask(__name__, template_folder='templates', static_folder='static')
    
    # Cargar configuración
    app.config.from_object(config[config_name])
    
    # Inicializar extensiones
    db.init_app(app)
    
    # Inicializar login manager
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Por favor, inicia sesión para acceder a esta página.'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Registrar blueprints
    app.register_blueprint(public_bp.bp)
    app.register_blueprint(auth_bp.bp)
    app.register_blueprint(clubs_bp.bp)
    app.register_blueprint(market_bp.bp)
    app.register_blueprint(transfers_bp.bp)
    app.register_blueprint(stats_bp.bp)
    
    # Crear contexto para comandos
    with app.app_context():
        db.create_all()
    
    @app.route('/')
    def index():
        """Página de inicio"""
        return redirect(url_for('public.landing'))
    
    return app


if __name__ == '__main__':
    app = create_app(os.getenv('FLASK_ENV', 'development'))
    app.run(debug=True, host='0.0.0.0', port=5000)
