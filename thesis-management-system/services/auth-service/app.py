import os
from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import Config
from models.user import db 
from routes.auth_routes import auth_bp
from database.db_utils import initialize_database, seed_roles, prompt_super_admin

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize Extensions
    CORS(app)
    db.init_app(app)
    JWTManager(app)

    # Register Blueprints
    app.register_blueprint(auth_bp)

    # Simple root redirect to the Gateway UI
    @app.route('/')
    def root():
        from flask import redirect
        return redirect('http://127.0.0.1:5000/')

    # Modular DB Initialization & Seeding
    initialize_database(app)
    seed_roles(app)
    prompt_super_admin(app) 

    return app

app = create_app()

if __name__ == '__main__':
    PORT = int(os.getenv("AUTH_PORT", 5001))
    print(f"\n[SERVER] Auth Service starting on port {PORT}")
    app.run(port=PORT, debug=True, use_reloader=False)