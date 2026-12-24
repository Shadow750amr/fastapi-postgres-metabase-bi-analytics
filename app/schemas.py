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


class OrderData(BaseModel): # define el tipo de dato que va recibir el endpoint en orders (para poder pasar una lista de productos)
    product_id: int
    quantity: int


class OrderRequestBody(BaseModel): # request body para la lista de orders que hereda de orderdata, permite recibir multiples valores
    products: list["OrderData"]
    comment: str   
    email: str 





