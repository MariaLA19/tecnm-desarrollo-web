from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from src.core.seguridad import decodificar_token
from src.repositories.repositorio import Repositorio

# Un solo repositorio para toda la app (en memoria)
_repo = Repositorio()

def get_repositorio():
    return _repo

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/token")

def get_usuario_actual(token: str = Depends(oauth2_scheme)):
    payload = decodificar_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return {"usuario": payload["sub"], "rol": payload["rol"]}

def require_admin(usuario: dict = Depends(get_usuario_actual)):
    if usuario["rol"] != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Se requiere rol admin",
        )
    return usuario
