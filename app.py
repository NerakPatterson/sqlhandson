from flask import Flask
from engine import Base, engine
from routes.users import users_bp
from routes.products import products_bp
from routes.orders import orders_bp

app = Flask(__name__)

# Register blueprints
app.register_blueprint(users_bp)
app.register_blueprint(products_bp)
app.register_blueprint(orders_bp)

# Create tables
Base.metadata.create_all(engine)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
