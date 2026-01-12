# api-gateway/app.py
from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from routes.auth_routes import auth_ui_bp

def create_app():
    # Initialize Flask with the centralized static configuration
    app = Flask(__name__, 
                static_folder=Config.STATIC_DIR, 
                static_url_path='/static',
                template_folder=Config.TEMPLATES_DIR)
    
    CORS(app)

    # Register Blueprints (UI and Proxy Logic)
    app.register_blueprint(auth_ui_bp)

    # Simple Gateway Health Check
    @app.route('/gateway/status')
    def status():
        return jsonify({
            "status": "API Gateway Online",
            "static_folder": Config.STATIC_DIR,
            "auth_service": Config.AUTH_SERVICE_URL
        })

    return app

app = create_app()

if __name__ == '__main__':
    print("\n" + "="*50)
    print("THESIS MANAGEMENT SYSTEM GATEWAY")
    print(f"Static Files: {Config.STATIC_DIR}")
    print(f"Auth Service: {Config.AUTH_SERVICE_URL}")
    print("="*50 + "\n")
    
    app.run(port=Config.PORT, debug=Config.DEBUG, use_reloader=False)