from flask import Blueprint, request, jsonify
from extensions import db
from models import Vehicle, User
from decorators import role_required
from flask_jwt_extended import get_jwt_identity, jwt_required, get_jwt

vehicles_bp = Blueprint('vehicles', __name__, url_prefix='/api/vehicles')

@vehicles_bp.route('', methods=['POST'])
@role_required('admin')
@jwt_required()
def create_vehicle():
    data = request.get_json() or {}
    plate = data.get('plate'); model = data.get('model'); make = data.get('make'); year = data.get('year')
    if not plate or not model:
        return jsonify({"error":"plate and model required"}), 400
    if Vehicle.query.filter_by(plate=plate).first():
        return jsonify({"error":"Vehicle plate exists"}), 409
    v = Vehicle(plate=plate, model=model, make=make, year=year)
    db.session.add(v)
    db.session.commit()
    return jsonify(v.as_dict()), 201

@vehicles_bp.route('', methods=['GET'])
@jwt_required()
def list_vehicles():
    vs = Vehicle.query.all()
    return jsonify([v.as_dict() for v in vs])

@vehicles_bp.route('/<int:vid>', methods=['GET'])
@role_required('admin')
def get_vehicle(vid):
    v = Vehicle.query.get(vid)
    if not v: return jsonify({"error":"Vehicle not found"}), 404
    return jsonify(v.as_dict())

@vehicles_bp.route('/<int:vid>', methods=['PUT'])
@role_required('admin')
def update_vehicle(vid):
    v = Vehicle.query.get(vid)
    if not v: return jsonify({"error":"Vehicle not found"}), 404
    data = request.get_json() or {}
    if 'plate' in data: v.plate = data['plate']
    if 'model' in data: v.model = data['model']
    if 'make' in data: v.make = data['make']
    if 'year' in data: v.year = data['year']
    db.session.commit()
    return jsonify(v.as_dict())

@vehicles_bp.route('/<int:vid>', methods=['DELETE'])
@role_required('admin')
def delete_vehicle(vid):
    v = Vehicle.query.get(vid)
    if not v: return jsonify({"error":"Vehicle not found"}), 404
    db.session.delete(v)
    db.session.commit()
    return jsonify({"ok": True})

@vehicles_bp.route('/<int:vid>/assign', methods=['POST'])
@role_required('admin')
def assign_vehicle(vid):
    v = Vehicle.query.get(vid)
    if not v: return jsonify({"error":"Vehicle not found"}), 404
    data = request.get_json() or {}
    user_id = data.get('userId')
    if not user_id: return jsonify({"error":"userId required"}), 400
    u = User.query.get(user_id)
    if not u: return jsonify({"error":"User not found"}), 404
    v.assigned_to = u
    db.session.commit()
    return jsonify(v.as_dict())

@vehicles_bp.route('/<int:vid>/unassign', methods=['POST'])
@role_required('admin')
def unassign_vehicle(vid):
    v = Vehicle.query.get(vid)
    if not v: return jsonify({"error":"Vehicle not found"}), 404
    v.assigned_to = None
    db.session.commit()
    return jsonify(v.as_dict())

@vehicles_bp.route('/user/<int:user_id>', methods=['GET'])
@role_required('admin')
def vehicles_of_user(user_id):
    vs = Vehicle.query.filter_by(assigned_to_id=user_id).all()
    return jsonify([v.as_dict() for v in vs])

@vehicles_bp.route('/my/vehicles', methods=['GET'])
@jwt_required()
def my_vehicles():
    claims = get_jwt()
    role = claims.get('role')
    uid = get_jwt_identity()
    if role == 'admin':
        vs = Vehicle.query.all()
    else:
        vs = Vehicle.query.filter_by(assigned_to_id=uid).all()
    return jsonify([v.as_dict() for v in vs])
