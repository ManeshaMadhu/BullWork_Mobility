from flask import Blueprint, request, jsonify
from extensions import db
from models import User
from decorators import role_required
from flask_jwt_extended import get_jwt_identity, jwt_required

users_bp = Blueprint('users', __name__, url_prefix='/api/users')

@users_bp.route('', methods=['POST'])
@role_required('admin')
def create_user():
    data = request.get_json() or {}
    name = data.get('name'); email = data.get('email'); password = data.get('password'); role = data.get('role','user')
    if not name or not email or not password:
        return jsonify({"error":"name,email,password required"}), 400
    if User.query.filter_by(email=email.lower()).first():
        return jsonify({"error":"Email exists"}), 409
    u = User(name=name, email=email.lower(), role=role)
    u.set_password(password)
    db.session.add(u)
    db.session.commit()
    return jsonify(u.as_dict()), 201

@users_bp.route('', methods=['GET'])
@role_required('admin')
def list_users():
    users = User.query.all()
    return jsonify([u.as_dict() for u in users])

@users_bp.route('/<int:user_id>', methods=['PUT'])
@role_required('admin')
def update_user(user_id):
    u = User.query.get(user_id)
    if not u: return jsonify({"error":"User not found"}), 404
    data = request.get_json() or {}
    if 'name' in data: u.name = data['name']
    if 'email' in data: u.email = data['email'].lower()
    if 'role' in data and data['role'] in ('admin','user'): u.role = data['role']
    db.session.commit()
    return jsonify(u.as_dict())

@users_bp.route('/<int:user_id>', methods=['DELETE'])
@role_required('admin')
def delete_user(user_id):
    u = User.query.get(user_id)
    if not u: return jsonify({"error":"User not found"}), 404
    db.session.delete(u)
    db.session.commit()
    return jsonify({"ok": True})

@users_bp.route('/my/profile', methods=['GET'])
@jwt_required()
def my_profile():
    uid = get_jwt_identity()
    u = User.query.get(uid)
    if not u: return jsonify({"error":"User not found"}), 404
    return jsonify(u.as_dict())
