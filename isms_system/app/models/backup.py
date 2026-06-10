from datetime import datetime
from .database import db

class Backup(db.Model):
    __tablename__ = 'backups'
    
    id = db.Column(db.Integer, primary_key=True)
    backup_name = db.Column(db.String(100), nullable=False)
    backup_type = db.Column(db.String(20), nullable=False)
    backup_date = db.Column(db.DateTime, default=datetime.utcnow)
    file_path = db.Column(db.String(255), nullable=False)
    file_size = db.Column(db.Float, default=0.0)
    status = db.Column(db.String(20), default='success')
    created_by = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)