from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy import text
from .database import Base,engine,get_db
from .models import User,Email
from .schemas import UserContract


Base.metadata.create_all(engine)

app = FastAPI()

@app.post("/users",status_code=201)
def add_usuario(user:UserContract,db=Depends(get_db)):
    check_for_user = db.query(Email).filter(user.email == Email.email).first()
    if check_for_user:
        raise HTTPException(status_code=409,detail="User already exists in database pls pick another mail")
    if not check_for_user:
        new_row = User(name = user.name,emails_join=[Email(email=user.email)])
        db.add(new_row)
        db.commit()

@app.get("/list_users/{id}/")
def get_users(id:int,db=Depends(get_db)):
    if id:
        return  HTTPException(status_code=401)
    else:
        return db.query(User).filter(User.id==id).first()


