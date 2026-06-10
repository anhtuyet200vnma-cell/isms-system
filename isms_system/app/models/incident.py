from datetime import datetime
from .database import db

class Incident(db.Model):
    __tablename__ = 'incidents'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    level = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(30), default='reported')
    affected_assets = db.Column(db.String(200), nullable=True)
    reported_by = db.Column(db.String(50), nullable=False)
    reported_at = db.Column(db.DateTime, default=datetime.utcnow)
    assigned_to = db.Column(db.String(50), nullable=True)
    resolved_at = db.Column(db.DateTime, nullable=True)
    resolution_notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)