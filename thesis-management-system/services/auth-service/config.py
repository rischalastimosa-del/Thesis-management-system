import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    # Creates the absolute path to the database file
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR, 'database', 'auth.db')}"
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "thesis-management-secret-2025")
    SQLALCHEMY_TRACK_MODIFICATIONS = False