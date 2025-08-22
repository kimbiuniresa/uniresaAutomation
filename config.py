import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class EmailConfig:
    # Email configuration
    SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
    SMTP_PORT = int(os.getenv('SMTP_PORT', 587))
    EMAIL_USER = os.getenv('EMAIL_USER', 'your-email@gmail.com')
    EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD', 'your-app-password')
    
    # Email settings
    EMAIL_FROM_NAME = os.getenv('EMAIL_FROM_NAME', 'Uniresa Team')
    EMAIL_SIGNATURE = os.getenv('EMAIL_SIGNATURE', 'Best regards,<br>The Uniresa Team')
    
    # Rate limiting
    EMAIL_DELAY = int(os.getenv('EMAIL_DELAY', 2))  # Seconds between emails
    MAX_EMAILS_PER_HOUR = int(os.getenv('MAX_EMAILS_PER_HOUR', 100))

class DatabaseConfig:
    # For future database integration
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///automation.db')

class AppConfig:
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here')
    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
    UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER', 'uploads')
    MAX_CONTENT_LENGTH = int(os.getenv('MAX_CONTENT_LENGTH', 16 * 1024 * 1024))  # 16MB
