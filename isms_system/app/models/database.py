from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def init_db(app):
    """Khởi tạo database và tạo các bảng"""
    db.init_app(app)
    with app.app_context():
        db.create_all()
        print("Database initialized successfully")