# api-gateway/routes/auth_routes.py
import requests
from flask import Blueprint, request, jsonify, send_from_directory, render_template
from config import Config

# This blueprint handles all Auth-related UI and API Proxying
auth_ui_bp = Blueprint('auth_ui', __name__)

# --- UI ROUTES ---
@auth_ui_bp.route('/')
def serve_login():
    """Renders and serves the login template from the configured templates directory."""
    return render_template('login.html')

@auth_ui_bp.route('/register')
def serve_register():
    """Renders and serves the register template from the configured templates directory."""
    return render_template('register.html')

@auth_ui_bp.route('/dashboard')
def serve_dashboard():
    """Simple route to serve the main dashboard page after login."""
    return render_template('dashboard.html')

# --- PROXY ROUTES ---
@auth_ui_bp.route('/auth/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'])
def auth_proxy(path):
    """Proxies data requests to the backend Auth Service."""
    target_url = f"{Config.AUTH_SERVICE_URL}/{path}"
    
    try:
        # 1. We tell requests NOT to follow redirects (allow_redirects=False).
        # This is vital for Google OAuth so the browser handles the redirect, not the Gateway.
        # Forward raw request body (works for JSON and form-encoded bodies)
        resp = requests.request(
            method=request.method,
            url=target_url,
            data=request.get_data() if request.method != 'GET' else None,
            headers={k: v for k, v in request.headers if k.lower() not in ['host', 'content-length']},
            params=request.args,
            timeout=5,
            allow_redirects=False
        )

        # 2. Prepare response headers.
        # We must filter out hop-by-hop headers like 'Transfer-Encoding' and 'Content-Length'
        # to avoid the "chunk hex-length" error you saw in curl.
        excluded_headers = [
            'content-encoding', 'content-length', 'transfer-encoding', 'connection'
        ]
        headers = [
            (name, value) for (name, value) in resp.headers.items()
            if name.lower() not in excluded_headers
        ]

        # 3. Return the response back to the client.
        # If resp.status_code is 302, the browser will see the 'Location' header
        # and automatically navigate to the Google Login page.
        return (resp.content, resp.status_code, headers)
    
    except Exception as e:
        return jsonify({"msg": "Auth Service Offline", "error": str(e)}), 503