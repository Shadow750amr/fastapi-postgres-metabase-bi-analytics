from fastapi import FastAPI
from app.routers import users
from .database import Base,engine,get_db



app = FastAPI()

app.include_router(users.router)






