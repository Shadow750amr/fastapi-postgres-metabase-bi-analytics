from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


# aca estamos metiendo un campo al request body original y devolviendolo como response body usando el metodo model_dump de pydantic

@app.post("/convertidor/")
def home(item:Item):
    item_dict = item.model_dump()
    if item.tax is not None:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})
    return item_dict




class Producto(BaseModel):
    producto: str

# ojo acá porque lo que esta pasando es que tenemos: 
# un parametro que va en el body que esta siendo validado por pydantic (producto)
# producto_id que va en el url
# user_id que va como un query parameter
# Si tiene heredada la clase de pydantic, va en el request body;
#   si esta en el path va como parametro en el endpoint (http:algo/path) y;
#       si no hereda clase, tampoco esta en el path y tiene un tipo de dato normal es query parameter

@app.post("/convertidor_1/{producto_id}/")
def convertidor(producto_id:int,producto:Producto,user_id:str):
    return {"user_id":user_id,"product_id":producto_id,**producto.model_dump()}