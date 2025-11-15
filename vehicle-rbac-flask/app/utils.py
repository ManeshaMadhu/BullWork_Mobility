from models import User
from extensions import db
import os

def ensure_admin(app):
    admin_email = os.getenv('ADMIN_EMAIL', 'admin@example.com').lower()
    admin_pass = os.getenv('ADMIN_PASSWORD', 'Admin@1234')
    with app.app_context():
        u = User.query.filter_by(email=admin_email).first()
        if not u:
            u = User(name='Administrator', email=admin_email, role='admin')
            u.set_password(admin_pass)
            db.session.add(u)
            db.session.commit()
            print('Admin user created:', admin_email)
        else:
            print('Admin user exists:', admin_email)
