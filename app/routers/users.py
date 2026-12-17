#fastapi
from fastapi import APIRouter,Depends,HTTPException,status
from fastapi.security import OAuth2PasswordRequestForm

#orm
from sqlalchemy import text

# utilidades varias
from typing import Annotated
from datetime import timedelta


# propias
from app.database import get_db
from app.security import get_password_hash,authenticate_user,create_access_token,get_current_active_user
from app.config import Settings
from app.schemas import UserCreate,Token,UserOutput
from app.models import Email,User
from sqlalchemy.orm import Session

# Creamos el router en lugar de usar 'app'
router = APIRouter(prefix="/users", tags=["Users"]) # prefix es para todos los endpoints, tags es para agrupar en doc

# instanciamos los settings que nos permitan acceder al .env

settings = Settings()

# creacion de usuarios, request body lleva user (nombre del usuario), email y password. Genera automaticamente: id (user_id) y date
# valida que el usuario ya exista (con el email)
@router.post("",status_code=201)
def add_usuario(user:UserCreate,db=Depends(get_db)):
    check_for_user = db.query(Email).filter(user.email == Email.email).first()
    if check_for_user:
        raise HTTPException(status_code=409,detail="User already exists in database pls pick another mail")
    if not check_for_user:
        new_row = User(name = user.name,hashed_password=get_password_hash(user.password),emails_join=[Email(email=user.email)])
        db.add(new_row)
        db.commit()

# andpoint para solicitar el token del usuario
# Lo que hace es que encuentra al usuario en la db, luego toma su contrseña,
#  le aplica de nuevo el hashing con argon2 y lo compara con el hash guardado, luego suelta el token si el usuario y contrasñea es correcto.
@router.post("/token")
def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()],db:Session =Depends(get_db)) -> Token:
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=int(settings.access_token_expire_minutes))
    access_token = create_access_token(
        data={"sub": user.name}, expires_delta=access_token_expires
    )
    return Token(access_token=access_token, token_type="bearer")


@router.get("/{id}")
def get_users(id:int,db=Depends(get_db)):
    if not id:
        return  HTTPException(status_code=401)
    else:
        return db.query(User).filter(User.id==id).first()





fake_users_db = {
    "johndoe": {
        "username": "johndoe",
        "full_name": "John Doe",
        "email": "johndoe@example.com",
        "hashed_password": "$argon2id$v=19$m=65536,t=3,p=4$wagCPXjifgvUFBzq4hqe3w$CYaIb8sB+wtD+Vu/P4uod1+Qof8h+1g7bbDlBID48Rc",
        "disabled": False,
    }
}






@router.get("/me")
async def read_users_me(current_user: Annotated[User, Depends(get_current_active_user)],) -> UserOutput:
    return current_user


@router.get("/me/items/")
def read_own_items(current_user: Annotated[User, Depends(get_current_active_user)],):
    return [{"item_id": "Foo", "owner": current_user.username}]
