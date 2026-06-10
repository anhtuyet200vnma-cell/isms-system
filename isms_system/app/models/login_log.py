from datetime import datetime
from .database import db

class LoginLog(db.Model):
    __tablename__ = 'login_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False)
    ip_address = db.Column(db.String(50), nullable=True)
    status = db.Column(db.String(20), nullable=False)
    login_time = db.Column(db.DateTime, default=datetime.utcnow)