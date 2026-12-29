# fastapi
# errores
import logging
from datetime import timedelta

# orm
# utilidades varias
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.config import Settings

# propias
from app.database import get_db
from app.limiter import limiter
from app.models import Email, User
from app.schemas import Token, UserCreate
from app.security import authenticate_user, create_access_token, get_password_hash

logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
)


# Creamos el router en lugar de usar 'app'
router = APIRouter(prefix="/users", tags=["Users"])  # prefix es para todos los endpoints, tags es para agrupar en doc

# instanciamos los settings que nos permitan acceder al .env

settings = Settings()


# creacion de usuarios, request body lleva user (nombre del usuario), email y password. Genera automaticamente: id (user_id) y date
# valida que el usuario ya exista (con el email)
@router.post("", status_code=201)
@limiter.limit("5/minute")
def add_usuario(user: UserCreate, request: Request, db: Annotated[Session, Depends(get_db)]):
    check_for_user = db.query(Email).filter(user.email == Email.email).first()
    if check_for_user:
        raise HTTPException(status_code=409, detail="User already exists in database pls pick another mail")
    if not check_for_user:
        new_row = User(
            name=user.name,
            hashed_password=get_password_hash(user.password),
            emails_join=[Email(email=user.email)],
        )
        db.add(new_row)
        db.commit()


# andpoint para solicitar el token del usuario
# Lo que hace es que encuentra al usuario en la db, luego toma su contrseña,
#  le aplica de nuevo el hashing con argon2 y lo compara con el hash guardado, luego suelta el token si el usuario y contrasñea es correcto.
@router.post("/token")
@limiter.limit("5/minute")
def login_for_access_token(
    request: Request,
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[Session, Depends(get_db)],
) -> Token:
    user = authenticate_user(db=db, name=form_data.username, password=form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=int(settings.access_token_expire_minutes))
    access_token = create_access_token(data={"sub": user.name}, expires_delta=access_token_expires)
    return Token(access_token=access_token, token_type="bearer")
