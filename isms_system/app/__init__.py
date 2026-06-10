from flask import Flask
from .config import Config
from .models.database import db, init_db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Khởi tạo database
    init_db(app)
    
    # Import models
    from .models import user, backup, incident, login_log, audit_log, password_policy
    
    # Route tạm để test
    @app.route('/')
    def home():
        return '<h1> ISMS System đang chạy!</h1><p>Database đã được khởi tạo thành công.</p>'
    
    return app