from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from extensions import db
from models import User

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    email = data.get('email')
    password = data.get('password')
    if not email or not password:
        return jsonify({"error": "email and password required"}), 400
    user = User.query.filter_by(email=email.lower()).first()
    if not user or not user.check_password(password):
        return jsonify({"error": "Invalid credentials"}), 401
    additional_claims = {"role": user.role}
    access_token = create_access_token(identity=user.id, additional_claims=additional_claims)
    return jsonify({"token": access_token, "user": user.as_dict()})

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    if not name or not email or not password:
        return jsonify({"error":"name,email,password required"}), 400
    if User.query.filter_by(email=email.lower()).first():
        return jsonify({"error":"Email already exists"}), 409
    u = User(name=name, email=email.lower(), role='user')
    u.set_password(password)
    db.session.add(u)
    db.session.commit()
    return jsonify({"id": u.id, "email": u.email, "name": u.name}), 201
