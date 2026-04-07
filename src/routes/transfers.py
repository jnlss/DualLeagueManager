"""Rutas de fichajes y transferencias"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from src.database.models import (db, Club, Player, PlayerContract, MarketRequest, 
                                 Transaction)
from datetime import datetime

bp = Blueprint('transfers', __name__, url_prefix='/transfers')

@bp.route('/sign', methods=['POST'])
@login_required
def sign_player():
    """Fichar un jugador"""
    player_id = request.form.get('player_id')
    
    club = Club.query.filter_by(manager_id=current_user.id).first()
    if not club:
        flash('Debes crear un club primero', 'error')
        return redirect(url_for('clubs.create'))
    
    player = Player.query.get_or_404(player_id)
    
    # Validaciones
    if player.status != 'available':
        flash('Este jugador no está disponible', 'error')
        return redirect(url_for('market.players'))
    
    # Verificar límite de jugadores (máximo 18)
    squad_count = PlayerContract.query.filter_by(club_id=club.id).count()
    if squad_count >= 18:
        flash('Tu plantilla está completa (máximo 18 jugadores)', 'error')
        return redirect(url_for('market.players'))
    
    # Verificar presupuesto
    if club.available_budget < player.value:
        flash(f'Presupuesto insuficiente. Necesitas ${player.value:,.0f}', 'error')
        return redirect(url_for('market.players'))
    
    # Crear contrato
    contract = PlayerContract(
        player_id=player.id,
        club_id=club.id,
        contract_type='free_agent',
        salary=0
    )
    
    # Actualizar presupuesto del club
    club.available_budget -= player.value
    
    # Actualizar estado del jugador
    player.status = 'signed'
    
    # Crear transacción
    transaction = Transaction(
        club_id=club.id,
        player_id=player.id,
        transaction_type='sign',
        amount=player.value,
        description=f'Fichaje de {player.name}'
    )
    
    db.session.add(contract)
    db.session.add(transaction)
    db.session.commit()
    
    flash(f'{player.name} fichado exitosamente!', 'success')
    return redirect(url_for('clubs.squad', club_id=club.id))

@bp.route('/release/<int:player_id>', methods=['POST'])
@login_required
def release_player(player_id):
    """Liberar un jugador"""
    club = Club.query.filter_by(manager_id=current_user.id).first()
    if not club:
        flash('Debes crear un club primero', 'error')
        return redirect(url_for('clubs.create'))
    
    player = Player.query.get_or_404(player_id)
    contract = PlayerContract.query.filter_by(
        player_id=player.id,
        club_id=club.id
    ).first()
    
    if not contract:
        flash('Este jugador no está en tu plantilla', 'error')
        return redirect(url_for('clubs.squad', club_id=club.id))
    
    # Devolver presupuesto
    club.available_budget += player.value
    
    # Cambiar estado del jugador
    player.status = 'available'
    
    # Eliminar contrato
    db.session.delete(contract)
    db.session.commit()
    
    flash(f'{player.name} liberado exitosamente!', 'success')
    return redirect(url_for('clubs.squad', club_id=club.id))

@bp.route('/requests')
@login_required
def requests_view():
    """Ver solicitudes de fichaje"""
    club = Club.query.filter_by(manager_id=current_user.id).first()
    
    if not club:
        flash('Debes crear un club primero', 'error')
        return redirect(url_for('clubs.create'))
    
    sent_requests = MarketRequest.query.filter_by(from_club_id=club.id).all()
    received_requests = MarketRequest.query.filter_by(to_club_id=club.id).all()
    
    return render_template('requests.html',
                         sent_requests=sent_requests,
                         received_requests=received_requests)

@bp.route('/api/sign', methods=['POST'])
@login_required
def api_sign_player():
    """API: Fichar un jugador"""
    data = request.get_json()
    player_id = data.get('player_id')
    
    club = Club.query.filter_by(manager_id=current_user.id).first()
    if not club:
        return jsonify({'error': 'Club not found'}), 404
    
    player = Player.query.get_or_404(player_id)
    
    # Validaciones
    if player.status != 'available':
        return jsonify({'error': 'Player not available'}), 400
    
    squad_count = PlayerContract.query.filter_by(club_id=club.id).count()
    if squad_count >= 18:
        return jsonify({'error': 'Squad is full'}), 400
    
    if club.available_budget < player.value:
        return jsonify({'error': 'Insufficient budget'}), 400
    
    # Crear contrato
    contract = PlayerContract(
        player_id=player.id,
        club_id=club.id,
        contract_type='free_agent',
        salary=0
    )
    
    club.available_budget -= player.value
    player.status = 'signed'
    
    transaction = Transaction(
        club_id=club.id,
        player_id=player.id,
        transaction_type='sign',
        amount=player.value,
        description=f'Fichaje de {player.name}'
    )
    
    db.session.add(contract)
    db.session.add(transaction)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': f'{player.name} signed successfully',
        'available_budget': club.available_budget
    })
