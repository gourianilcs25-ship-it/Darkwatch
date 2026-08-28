from datetime import datetime
from extensions import db
from passlib.hash import pbkdf2_sha256


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(32), default='analyst')

    def set_password(self, password):
        self.password_hash = pbkdf2_sha256.hash(password)

    def check_password(self, password):
        return pbkdf2_sha256.verify(password, self.password_hash)

    def is_admin(self):
        return self.role == 'admin'


class Threat(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(256), nullable=False)
    category = db.Column(db.String(80))
    severity = db.Column(db.String(20))
    source = db.Column(db.String(256))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)


class Leak(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), index=True, nullable=False)
    password_hash = db.Column(db.String(128))
    breach_source = db.Column(db.String(256))
    breach_date = db.Column(db.DateTime)


class IOC(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    type = db.Column(db.String(50))
    value = db.Column(db.String(255), unique=True)
    severity = db.Column(db.String(20))
    description = db.Column(db.Text)


class Alert(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(256))
    severity = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
