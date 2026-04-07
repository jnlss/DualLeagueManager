"""Rutas públicas (sin autenticación)"""
from flask import Blueprint, render_template
from src.database.models import Club, Player, db

bp = Blueprint('public', __name__)

@bp.route('/')
def landing():
    """Página de inicio pública"""
    total_clubs = Club.query.count()
    total_players = Player.query.count()
    
    return render_template('public/landing.html', 
                         total_clubs=total_clubs,
                         total_players=total_players)

@bp.route('/clubs')
def clubs():
    """Exploración pública de clubes"""
    clubs_list = Club.query.all()
    return render_template('public/clubs.html', clubs=clubs_list)

@bp.route('/market')
def market():
    """Exploración pública del mercado"""
    players = Player.query.all()
    return render_template('public/market.html', players=players)
