import os

class Config:
    SECRET_KEY = 'dev-secret-key-change-in-production'
    
    # Lấy đường dẫn tuyệt đối đến thư mục database
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATABASE_PATH = os.path.join(BASE_DIR, 'database', 'isms.db')
    SQLALCHEMY_DATABASE_URI = f'sqlite:///{DATABASE_PATH}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Chính sách mật khẩu
    PASSWORD_MIN_LENGTH = 10
    PASSWORD_MAX_LENGTH = 12
    MAX_FAILED_LOGINS = 5
    ACCOUNT_LOCKOUT_MINUTES = 30
    PASSWORD_EXPIRY_DAYS = 90