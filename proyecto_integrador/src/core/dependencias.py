from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from src.core.seguridad import decodificar_token
from src.core.database import get_db
from src.repositories.repositorio import Repositorio

def get_repositorio(db: Session = Depends(get_db)):
    return Repositorio(db)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/token")

def get_usuario_actual(token: str = Depends(oauth2_scheme)):
    payload = decodificar_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return {"usuario": payload["sub"], "rol": payload.get("rol", "user")}

def require_admin(usuario: dict = Depends(get_usuario_actual)):
    if usuario["rol"] != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Se requiere rol admin",
        )
    return usuario