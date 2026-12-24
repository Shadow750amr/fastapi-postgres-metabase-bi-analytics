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
from app.models import Order,OrderDetail
from sqlalchemy.orm import Session


# redis
from redis import Redis
from rq.job import Job
from rq import Queue
from app.tasks import send_order_confirmation


# errores / loggers

import logging
import sys

logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
)



# Creamos el router en lugar de usar 'app'
router = APIRouter(prefix="/orders", tags=["Orders"]) # prefix es para todos los endpoints, tags es para agrupar en doc

# instanciamos los settings que nos permitan acceder al .env

settings = Settings()


# creamos la conexion a redis y encolamos con Queue de rq
redis_conn = Redis('redis', 6379)
q = Queue(connection=redis_conn)


@router.post("",status_code=201)
def add_order(db: Annotated[Session,Depends(get_db)],request_body:OrderRequestBody):
    '''This function add the products to the database creating an order'''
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
        q.enqueue(send_order_confirmation,order_confirmation=father_class.order_id) #order_confirmation es un parametro y viene de la funcion app.tasks.send_order_confrimation,** revisar args y kwargs
        return {"message": "All items succesfully added.", "your order id is": father_class.order_id}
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