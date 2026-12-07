from fastapi import FastAPI
from app.routers import users
from .database import Base,engine,get_db


Base.metadata.create_all(engine)

app = FastAPI()

app.include_router(users.router)






