#fastapi
from fastapi import APIRouter,Depends,HTTPException,status,Request

#orm
from sqlalchemy import text,select

# utilidades varias
from typing import Annotated

# propias
from app.database import get_db
from app.config import Settings
from app.models import Product
from sqlalchemy.orm import Session
from app.limiter import limiter #rate limiter


# errores
import logging


logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
)


# Creamos el router en lugar de usar 'app'
router = APIRouter(prefix="/products", tags=["Products"]) # prefix es para todos los endpoints, tags es para agrupar en doc

# instanciamos los settings que nos permitan acceder al .env

settings = Settings()



@router.get("")
@limiter.limit("10/minute") #5 requests por minuto
def get_products(db: Annotated[Session,Depends(get_db)],request:Request):
    ''' This function returns all the products from the database'''
    select_statement = select(Product)
    return {"products":db.scalars(select_statement).all()} #aca scalar quita la tupla y devuelve registros listos
    # como iterar: for product in request.json()["products"]: print(product)






    


