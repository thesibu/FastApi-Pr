from datetime import datetime, timedelta
from jose import jwt

SECRET_KEY = "MY_SECRET_KEY"
ALGO = "HS256"

def create_token(email: str):
    payload = {
        "email": email,
        "exp": datetime.utcnow() + timedelta(hours=1)
    }
    return jwt.encode(payload, SECRET_KEY, ALGO)

def verify_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, ALGO)
    except:
        return None
