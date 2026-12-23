from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from app.config import Settings
import os

settings = Settings()

def get_env() -> str:
    if os.get_env("DB_ENVIROMENT") == "local":
        return "postgresql+psycopg2://postgres:postgres@localhost:5432/fastapi" #cambiar a @postgres o @localhost segun el enviroment :P
    elif os.get_env("DB_ENVIROMENT") == "prod":
        return "postgresql+psycopg2://postgres:postgres@postgres:5432/fastapi" #cambiar a @postgres o @localhost segun el enviroment :P
    else:
        raise ValueError("No variables added")

engine = create_engine(get_env())

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# esto crea la base de conexion entre las tablas y mis clases de python. Se usa en models

class Base(DeclarativeBase):
    pass

# funcion para crear y manejar la conexion hacia la base de datos. se llama como parametro en la funcion del endpoint

def get_db():
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()


