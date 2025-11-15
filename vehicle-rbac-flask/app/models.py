from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db

import hashlib, hmac, os
from base64 import b64encode, b64decode

def generate_password_hash(password: str, iterations: int = 260000):
    salt = os.urandom(16)
    hash_bytes = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, iterations)
    return f"pbkdf2_sha256${iterations}${b64encode(salt).decode()}${b64encode(hash_bytes).decode()}"

def check_password_hash(stored_hash: str, password: str):
    algorithm, iterations, salt, stored_hash_val = stored_hash.split('$')
    salt = b64decode(salt)
    iterations = int(iterations)
    hash_bytes = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, iterations)
    return hmac.compare_digest(b64encode(hash_bytes).decode(), stored_hash_val)

# --- User Model ---
class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(200), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='user')  # 'admin' or 'user'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def as_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "role": self.role,
            "created_at": self.created_at.isoformat()
        }

class Vehicle(db.Model):
    __tablename__ = 'vehicles'
    id = db.Column(db.Integer, primary_key=True)
    plate = db.Column(db.String(64), unique=True, nullable=False)
    model = db.Column(db.String(128), nullable=False)
    make = db.Column(db.String(128))
    year = db.Column(db.Integer)
    assigned_to_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='SET NULL'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    assigned_to = db.relationship('User', backref='vehicles', foreign_keys=[assigned_to_id])

    def as_dict(self):
        return {
            "id": self.id,
            "plate": self.plate,
            "model": self.model,
            "make": self.make,
            "year": self.year,
            "assigned_to": self.assigned_to.as_dict() if self.assigned_to else None,
            "created_at": self.created_at.isoformat()
        }
