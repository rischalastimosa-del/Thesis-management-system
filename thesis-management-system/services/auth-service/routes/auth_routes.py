import os
import json
import traceback # Added for the register try/except block
from flask import Blueprint, request, jsonify, redirect, url_for
from google_auth_oauthlib.flow import Flow
from google.oauth2 import id_token
from google.auth.transport import requests as google_requests
from models.user import db, UserAccount, Role
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint('auth', __name__)

# --- Keep your existing register, login, and status functions exactly as they are ---

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    email = data.get('email')
    role_requested = data.get('role', '').lower()
    
    print(f"\n[REGISTRATION] Received request for: {email}")

    if UserAccount.query.filter_by(email=email).first():
        print(f"[REGISTRATION] Failed: Email {email} already exists.")
        return jsonify({"msg": "Email already exists"}), 400

    name_parts = data.get('name', '').split(' ', 1)
    f_name = name_parts[0]
    l_name = name_parts[1] if len(name_parts) > 1 else ''

    try:
        new_user = UserAccount(
            username=email,
            email=email,
            password=generate_password_hash(data.get('password')),
            first_name=f_name,
            last_name=l_name,
            course=data.get('course') if role_requested == 'student' else None
        )
        
        target_role = Role.query.filter_by(role_name=role_requested).first()
        if target_role:
            new_user.roles.append(target_role)
            print(f"[REGISTRATION] Role '{role_requested}' linked.")

        db.session.add(new_user)
        db.session.commit()
        print(f"[REGISTRATION] Success: User {email} saved to database.")
        return jsonify({"msg": "User account created successfully"}), 201

    except Exception as e:
        db.session.rollback()
        print(f"[REGISTRATION] Critical Error: {str(e)}")
        traceback.print_exc()
        return jsonify({"msg": "Registration failed"}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    # Accept JSON or form-encoded bodies
    data = request.get_json(silent=True) or request.form.to_dict()
    email = data.get('email') or data.get('username')
    password = data.get('password')
    user = UserAccount.query.filter_by(email=email).first()
    
    if user and check_password_hash(user.password, password):
        role_name = user.roles[0].role_name if user.roles else "user"
        token = create_access_token(identity={"id": user.user_id, "role": role_name})
        print(f"[LOGIN] Success: User {user.email} authenticated.")
        return jsonify({"token": token, "role": role_name, "name": f"{user.first_name} {user.last_name}"}), 200
    
    print(f"[LOGIN] Failed: Invalid credentials.")
    return jsonify({"msg": "Invalid credentials"}), 401

@auth_bp.route('/status', methods=['GET'])
def status():
    return jsonify({"service": "Auth Service", "status": "Healthy"})

# ==========================================
# GOOGLE OAUTH SECTION (UPDATED)
# ==========================================

# Path to your client.json (located in services/auth-service/client.json)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIENT_SECRETS_FILE = os.path.join(BASE_DIR, 'client.json')

# This must match your Google Console and client.json redirect URI exactly
REDIRECT_URI = "http://127.0.0.1:5000/auth/google/callback" 

SCOPES = [
    "https://www.googleapis.com/auth/userinfo.profile",
    "https://www.googleapis.com/auth/userinfo.email",
    "openid"
]

@auth_bp.route('/google/login')
def google_login_trigger():
    """Step 1: Redirect user to Google Authorization Page"""
    # Create the flow using the client.json file
    flow = Flow.from_client_secrets_file(
        CLIENT_SECRETS_FILE,
        scopes=SCOPES,
        redirect_uri=REDIRECT_URI
    )
    
    authorization_url, state = flow.authorization_url(prompt='consent')
    return redirect(authorization_url)

@auth_bp.route('/google/callback')
def google_callback():
    """Step 2: Handle Google's redirect and exchange code for User Info"""
    try:
        flow = Flow.from_client_secrets_file(
            CLIENT_SECRETS_FILE,
            scopes=SCOPES,
            redirect_uri=REDIRECT_URI
        )

        # 1. Exchange code for tokens
        code = request.args.get('code')
        if not code:
            return jsonify({"msg": "No authorization code provided"}), 400
            
        flow.fetch_token(code=code) # This is where the 'Malformed auth code' error happened
        credentials = flow.credentials

        # 2. Get Client ID from file
        with open(CLIENT_SECRETS_FILE, 'r') as f:
            client_data = json.load(f)
            client_id = client_data['web']['client_id']

        # 3. Verify the ID Token
        idinfo = id_token.verify_oauth2_token(
            credentials.id_token, 
            google_requests.Request(), 
            client_id,
            clock_skew_in_seconds=10 
        )

    except Exception as e:
        # This catches "Malformed auth code", "Token used too early", etc.
        print(f"[GOOGLE ERROR] {str(e)}")
        return jsonify({
            "msg": "Google Authentication Failed",
            "error": str(e)
        }), 400

    # 4. User Logic (Database and JWT issuance)
    email = idinfo['email']
    user = UserAccount.query.filter_by(email=email).first()

    if not user:
        user = UserAccount(
            username=email,
            email=email,
            password=generate_password_hash(os.urandom(24).hex()),
            first_name=idinfo.get('given_name', 'User'),
            last_name=idinfo.get('family_name', ''),
            status='active'
        )
        student_role = Role.query.filter_by(role_name='student').first()
        if student_role: user.roles.append(student_role)
        db.session.add(user)
        db.session.commit()

    role_name = user.roles[0].role_name if user.roles else "student"
    token = create_access_token(identity={"id": user.user_id, "role": role_name})

    return jsonify({
        "msg": "Login Successful",
        "token": token,
        "user": {"email": email, "role": role_name, "name": f"{user.first_name} {user.last_name}"}
    }), 200