"""Aplicación principal Flask"""
import os
from flask import Flask, render_template, redirect, url_for
from flask_login import LoginManager, login_required
from .config import config
from .database.models import db, User
from . import routes

def create_app(config_name='development'):
    """Factory para crear la aplicación Flask"""
    
    app = Flask(__name__, 
                template_folder=os.path.join(os.path.dirname(__file__), 'templates'),
                static_folder=os.path.join(os.path.dirname(__file__), '..', 'static'))
    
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
    app.register_blueprint(routes.public.bp)
    app.register_blueprint(routes.auth.bp)
    app.register_blueprint(routes.clubs.bp)
    app.register_blueprint(routes.market.bp)
    app.register_blueprint(routes.transfers.bp)
    app.register_blueprint(routes.stats.bp)
    
    # Crear contexto para comandos
    with app.app_context():
        db.create_all()
    
    @app.route('/')
    def index():
        """Página de inicio"""
        return redirect(url_for('public.landing'))
    
    return app



