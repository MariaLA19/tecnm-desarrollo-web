from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from src.core.dependencias import get_repositorio
from src.core.seguridad import hash_password, verificar_password, crear_token
from src.models.entidades import Usuario
from src.schemas.esquemas import UsuarioCrear, UsuarioRespuesta, Token
from src.repositories.repositorio import Repositorio

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/registro", response_model=UsuarioRespuesta, status_code=201)
def registro(datos: UsuarioCrear, repo: Repositorio = Depends(get_repositorio)):
    if repo.buscar_usuario(datos.usuario):
        raise HTTPException(status_code=400, detail="Usuario ya existe")
    usuario = Usuario(
        usuario=datos.usuario,
        password_hash=hash_password(datos.password),
        rol=datos.rol,
    )
    repo.guardar_usuario(usuario)
    return UsuarioRespuesta(usuario=usuario.usuario, rol=usuario.rol)

@router.post("/token", response_model=Token)
def login(form: OAuth2PasswordRequestForm = Depends(), repo: Repositorio = Depends(get_repositorio)):
    usuario = repo.buscar_usuario(form.username)
    if not usuario or not verificar_password(form.password, usuario.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales incorrectas")
    token = crear_token(usuario.usuario, usuario.rol)
    return Token(access_token=token)