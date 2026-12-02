from pydantic import BaseModel

# ahora las clases de pydantic
class UserContract(BaseModel):
    nombre: str
    email: str
