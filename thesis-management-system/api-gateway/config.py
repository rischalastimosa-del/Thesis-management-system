# api-gateway/config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Basic Pathing
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    ROOT_DIR = os.path.dirname(BASE_DIR)
    
    # Frontend Paths
    STATIC_DIR = os.path.join(ROOT_DIR, 'frontend', 'static')
    TEMPLATES_DIR = os.path.join(ROOT_DIR, 'frontend', 'templates')
    
    # Service Mapping
    AUTH_SERVICE_URL = os.getenv("AUTH_SERVICE_URL", "http://127.0.0.1:5001")
    
    # Gateway Settings
    PORT = int(os.getenv("GATEWAY_PORT", 5000))
    DEBUG = True