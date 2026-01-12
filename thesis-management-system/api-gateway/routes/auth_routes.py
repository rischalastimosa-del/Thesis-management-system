# api-gateway/routes/auth_routes.py
import requests
from flask import Blueprint, request, jsonify, send_from_directory
from config import Config

# This blueprint handles all Auth-related UI and API Proxying
auth_ui_bp = Blueprint('auth_ui', __name__)

# --- UI ROUTES ---
@auth_ui_bp.route('/')
def serve_login():
    """Serves the login page from the templates directory."""
    return send_from_directory(Config.TEMPLATES_DIR, 'login.html')

# --- PROXY ROUTES ---
@auth_ui_bp.route('/auth/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'])
def auth_proxy(path):
    """Proxies data requests to the backend Auth Service."""
    target_url = f"{Config.AUTH_SERVICE_URL}/{path}"
    
    try:
        # 1. We tell requests NOT to follow redirects (allow_redirects=False).
        # This is vital for Google OAuth so the browser handles the redirect, not the Gateway.
        resp = requests.request(
            method=request.method,
            url=target_url,
            json=request.get_json(silent=True) if request.method != 'GET' else None,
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