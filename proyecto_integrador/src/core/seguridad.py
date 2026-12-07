import bcrypt
import jwt
from datetime import datetime, timedelta, timezone

SECRET_KEY = "proyecto-integrador-secreto-cambiar-en-produccion"
ALGORITHM = "HS256"
EXPIRE_MINUTES = 60

def hash_password(password: str) -> str:
    # bcrypt solo acepta max 72 bytes
    password_bytes = password.encode("utf-8")[:72]
    hashed = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
    return hashed.decode("utf-8")

def verificar_password(password: str, password_hash: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode("utf-8")[:72], password_hash.encode("utf-8"))
    except Exception:
        return False

def crear_token(usuario: str, rol: str) -> str:
    ahora = datetime.now(timezone.utc)
    payload = {
        "sub": usuario,
        "rol": rol,
        "iat": ahora,
        "exp": ahora + timedelta(minutes=EXPIRE_MINUTES),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decodificar_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None