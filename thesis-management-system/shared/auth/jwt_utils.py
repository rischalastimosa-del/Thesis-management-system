# shared/jwt_utils.py
import jwt
import os
from dotenv import load_dotenv

load_dotenv()
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

def decode_jwt(token):
    """Decodes a JWT token and returns its payload (claims)."""
    try:
        # Use the same secret key as the Auth Service
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=["HS256"])
        return payload
    except jwt.ExpiredSignatureError:
        return {"msg": "Token has expired"}
    except jwt.InvalidTokenError:
        return {"msg": "Invalid token"}
    except Exception:
        return {"msg": "Token decoding error"}

def has_role(payload, required_roles):
    """Checks if the user's role is in the list of required roles."""
    if not payload or "role" not in payload:
        return False
    user_role = payload.get("role")
    return user_role in required_roles