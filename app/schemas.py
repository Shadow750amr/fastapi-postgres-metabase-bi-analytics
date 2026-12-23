from pydantic import BaseModel

# aca se crena las clases de pydantic (api side). Tiene el formato que recibe y/o manda el cliente

# lo que envia el cliente, para add_usuario
class UserCreate(BaseModel):
    name: str
    email: str
    password: str
# lo que se le devuelve al cliente, omite password por seguridad y buenas practicas
class UserOutput(BaseModel):
    name: str
    email: str
    is_current: bool

# seguridad
# clase base de token, devuelve al cliente
class Token(BaseModel):
    access_token: str
    token_type: str

# esto no lo ve el cliente, se reutiliza en cada endpoint, para saber quien es el clien
class TokenData(BaseModel):
    username: str | None = None


class OrderData(BaseModel): #es lo que recibe el json de orders/
    status: list[OrderRequestBody] 


class OrderRequestBody(BaseModel): # request body para el post de orders
    product_id:int
    quantity: int





