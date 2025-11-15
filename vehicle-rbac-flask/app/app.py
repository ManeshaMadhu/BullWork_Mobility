from flask import Flask, jsonify
from config import Config
from extensions import db, jwt
from blueprints.auth import auth_bp
from blueprints.users import users_bp
from blueprints.vehicles import vehicles_bp
from utils import ensure_admin
from models import User, Vehicle
import os

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # override DB from env if present
    if 'DATABASE_URI' in os.environ:
        app.config['SQLALCHEMY_DATABASE_URI'] = os.environ['DATABASE_URI']
    db.init_app(app)
    jwt.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(vehicles_bp)

    @app.route('/')
    def index():
        return jsonify({"ok": True, "msg": "Vehicle RBAC API"})

    with app.app_context():
        db.create_all()
        ensure_admin(app)

    # with app.app_context():
    #     print("⚠ Clearing ALL tables…")
    #     from models import User, Vehicle
    #     Vehicle.query.delete()
    #     User.query.delete()
    #     db.session.commit()
    #     print("✔ Tables cleared successfully!")

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000)), debug=True)
