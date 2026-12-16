from pydantic import BaseModel

# aca se crena las clases de pydantic (api side)

# lo que envia el cliente
class UserCreate(BaseModel):
    name: str
    email: str
    password: str
# lo que se le devuelve al cliente, omite password
class UserOutput(BaseModel):
    name: str
    email: str

# seguridad
# clase base de token, devuelve al cliente
class Token(BaseModel):
    access_token: str
    token_type: str

# esto no lo ve el cliente, se reutiliza en cada endpoint, para saber quien es el clien
class TokenData(BaseModel):
    username: str | None = None

