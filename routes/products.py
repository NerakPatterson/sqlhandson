from flask import Blueprint, jsonify
from engine import SessionLocal
from models import Product

products_bp = Blueprint('products', __name__)

@products_bp.route('/products', methods=['GET'])
def get_products():
    session = SessionLocal()
    products = session.query(Product).all()
    result = [{'id': p.id, 'name': p.name, 'price': p.price} for p in products]
    session.close()
    return jsonify(result)
