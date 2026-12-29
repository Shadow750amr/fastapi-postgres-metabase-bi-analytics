# fastapi
# utilidades
from datetime import UTC, datetime, timedelta
from typing import Annotated

import jwt  # generacion del token dada la sesion del usuario
from fastapi import Depends, HTTPException, status

# seguridad
from fastapi.security import OAuth2PasswordBearer  # para poder redirigir hacia token
from jwt.exceptions import InvalidTokenError  # excepciones
from pwdlib import PasswordHash  # generacion del hash de la contraseña para guardar en db
from sqlalchemy.orm import Session

from app.config import Settings

# propios
from app.database import get_db  # para traer el usuario
from app.models import User  # Adjust import to match your User ORM model
from app.schemas import TokenData, UserOutput

# hashing de contraseña
password_hash = PasswordHash.recommended()

# genera un dummy hash para implementacion de logica de revisado, es indispensable para hacer que todos los intentos tengas el mismo tiempo de ejecucion
DUMMY_HASH = password_hash.hash("dummypassword")

# documenta un endpoint a donde se va mandar los usuarios a obtener token, no crea el endpoint
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/token")


# inicializa el settings para obtener .env

settings = Settings()


# convierte la contraseña a hash con argon2 (funcion password_hash), no se puede deshacer


def get_password_hash(password):
    return password_hash.hash(password)


# verifica el password con el hashed password, es para obtener el token y autenticar al usuario.
# Lo que hace es vuelve a convetir el password del usuario con argon2 y lo manda a comprar con el hash guardado en la db, si coincide, se aplica a autenticate user
def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


# trae el user de la base de datos


def get_user(db, name: str):
    result = db.query(User).filter(User.name == name).first()
    return result


# autentica si el user esta en la base de datos, poniendo como "candado" el que se revise una clave dummy, con esto todas las sutenticaciones toman el mismo tiempo promedio.
def authenticate_user(db, name: str, password: str):
    user = get_user(db=db, name=name)
    if not user:
        verify_password(password, DUMMY_HASH)
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user


# crea el access token
def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(UTC) + expires_delta
    else:
        expire = datetime.now(UTC) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt


# valida que el token generado en memoria este disponible o que el usuario este en la base de datos, otra forma devuelve el user
def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], db: Annotated[Session, Depends(get_db)]):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        username = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
    except InvalidTokenError:
        raise credentials_exception from None  # aca None es para evitar un bloqueo por upeer errors (mesto es mas forzado por ruff)
    user = get_user(db=db, name=token_data.username)
    if user is None:
        raise credentials_exception
    return user


# aca solo se hace una validacion rapida para descartar usuarios invalidos o que esten inactivos
def get_current_active_user(
    current_user: Annotated[UserOutput, Depends(get_current_user)],
):
    if current_user.is_current:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


"""
if __name__ == "__main__":
"""
