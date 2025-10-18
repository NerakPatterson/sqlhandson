from flask import Blueprint, jsonify
from engine import SessionLocal
from models import User

users_bp = Blueprint('users', __name__)

@users_bp.route('/users', methods=['GET'])
def get_users():
    session = SessionLocal()
    users = session.query(User).all()
    result = [{'id': u.id, 'name': u.name, 'email': u.email} for u in users]
    session.close()
    return jsonify(result)
