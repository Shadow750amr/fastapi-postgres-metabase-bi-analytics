#fastapi
from fastapi import APIRouter,Depends,HTTPException,status

#orm
from sqlalchemy import text,select

# utilidades varias
from typing import Annotated

# propias
from app.database import get_db
from app.config import Settings
from app.schemas import OrderRequestBody
from app.models import Order,OrderDetail,Product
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
router = APIRouter(prefix="/products", tags=["Products"]) # prefix es para todos los endpoints, tags es para agrupar en doc

# instanciamos los settings que nos permitan acceder al .env

settings = Settings()



@router.get("")
def get_products(db: Annotated[Session,Depends(get_db)]):
    ''' This function returns all the products from the database'''
    select_statement = select(Product)
    return {"products":db.scalars(select_statement).all()} #aca scalar quita la tupla y devuelve registros listos
    # como iterar: for product in request.json()["products"]: print(product)






    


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