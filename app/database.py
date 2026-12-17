from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = "postgresql+psycopg2://postgres:postgres@postgres:5432/fastapi" #cambiar a @postgres o @localhost segun el enviroment :P


engine = create_engine(
    DATABASE_URL
)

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


