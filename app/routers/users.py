#fastapi
from fastapi import APIRouter,Depends,HTTPException,status
from fastapi.security import OAuth2PasswordRequestForm

#orm
from sqlalchemy import text,select

# utilidades varias
from typing import Annotated
from datetime import timedelta

# propias
from app.database import get_db
from app.security import get_password_hash,authenticate_user,create_access_token,get_current_active_user
from app.config import Settings
from app.schemas import UserCreate,Token,UserOutput,OrderRequestBody
from app.models import Email,User,Order,OrderDetail,Product
from sqlalchemy.orm import Session


# redis
from redis import Redis
from rq.job import Job
from rq import Queue
from app.tasks import add_product_to_file


# errores

import logging
import sys

logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
)





redis_conn = Redis('redis', 6379)
q = Queue(connection=redis_conn)

def venta(producto):
    return producto.upper()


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
    user = authenticate_user(db=db, name=form_data.username, password=form_data.password)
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




@router.get("/products")
def get_products(db: Annotated[Session,Depends(get_db)]):
    select_statement = select(Product)
    return {"products":db.scalars(select_statement).all()} #aca scalar quita la tupla y devuelve registros listos
    # como iterar: for product in request.json()["products"]: print(product)

@router.post("/orders")
def add_order(db: Annotated[Session,Depends(get_db)],request_body:OrderRequestBody):
    logger.info("Adding orders.")
    father_class = Order() # inicializamos el objeto padre
    try:
        for product in request_body.products: #iteramos en cada producto
            insert = OrderDetail(
                    orders_join = father_class #inyectamos la relacion del modelo al objeto padre y el insert del order_id se hace solo
                        ,product_id = product.product_id
                            ,quantity=product.quantity
                                ,unit_price=1)
            db.add(insert)

        db.commit() # ojo aca hay que sacar el commit del ciclo for
        logger.info("Order added succesfully.")
    except Exception as e:
        db.rollback()
        logger.exception("The product does not match products in db.") 
        raise HTTPException(status_code=500,detail="This product does not exist.")




    








'''

# redis ejemplo
@router.post("/orders/producto/{producto}")
def add_order(producto : str):
    # Encola el trabajo en segundo plano y responde de inmediato
    job = q.enqueue(add_product_to_file,producto)
    return {"job_id": job.id, "status": job.get_status()}


@router.get("/orders/{order_id}")
def get_job_status(order_id: str):
    # Consulta el estado y resultado en Redis usando el ID
    job = Job.fetch(order_id, connection=redis_conn)
    return {
        "job_id": job.id,
        "status": job.get_status(),
        "result": job.return_value(),  # None mientras no termine
    }
'''