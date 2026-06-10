import re
from datetime import datetime
from .database import db

class PasswordPolicy(db.Model):
    __tablename__ = 'password_policies'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    min_length = db.Column(db.Integer, default=10)
    max_length = db.Column(db.Integer, default=12)
    require_upper = db.Column(db.Boolean, default=True)
    require_lower = db.Column(db.Boolean, default=True)
    require_digit = db.Column(db.Boolean, default=True)
    require_special = db.Column(db.Boolean, default=True)
    is_active = db.Column(db.Boolean, default=True)
    
    @staticmethod
    def check_password_strength(password):
        errors = []
        if len(password) < 10:
            errors.append("Mật khẩu phải có ít nhất 10 ký tự")
        if not re.search(r'[A-Z]', password):
            errors.append("Mật khẩu phải có chữ IN HOA")
        if not re.search(r'[a-z]', password):
            errors.append("Mật khẩu phải có chữ thường")
        if not re.search(r'\d', password):
            errors.append("Mật khẩu phải có chữ số")
        if not re.search(r'[!@#$%^&*]', password):
            errors.append("Mật khẩu phải có ký tự đặc biệt !@#$%^&*")
        return len(errors) == 0, errors