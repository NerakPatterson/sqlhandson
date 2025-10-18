from flask import Blueprint, jsonify
from engine import SessionLocal
from models import Order

orders_bp = Blueprint('orders', __name__)

@orders_bp.route('/orders/unshipped', methods=['GET'])
def get_unshipped_orders():
    session = SessionLocal()
    orders = session.query(Order).filter_by(status=False).all()
    result = [{
        'user': o.user.name,
        'product': o.product.name,
        'quantity': o.quantity
    } for o in orders]
    session.close()
    return jsonify(result)
