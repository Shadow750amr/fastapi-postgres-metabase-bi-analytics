from pydantic import BaseModel

# aca se crena las clases de pydantic (api side)
class UserContract(BaseModel):
    name: str
    email: str
