from fastapi import APIRouter,Depends,HTTPException
from app.schemas import UserContract
from app.models import Email,User
from app.database import get_db
from sqlalchemy import text

# Creas el router en lugar de usar 'app'
router = APIRouter(prefix="/users", tags=["Users"]) # prefix es para todos los endpoints, tags es para agrupar en doc



@router.post("",status_code=201)
def add_usuario(user:UserContract,db=Depends(get_db)):
    check_for_user = db.query(Email).filter(user.email == Email.email).first()
    if check_for_user:
        raise HTTPException(status_code=409,detail="User already exists in database pls pick another mail")
    if not check_for_user:
        new_row = User(name = user.name,emails_join=[Email(email=user.email)])
        db.add(new_row)
        db.commit()


@router.get("/{id}")
def get_users(id:int,db=Depends(get_db)):
    if not id:
        return  HTTPException(status_code=401)
    else:
        return db.query(User).filter(User.id==id).first()
