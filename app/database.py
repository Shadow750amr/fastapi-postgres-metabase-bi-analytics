from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from app.config import Settings

settings = Settings()

DATABASE_URL=settings.postgres_enviroment


engine = create_engine(DATABASE_URL,echo=True)

SessionLocal = sessionmaker(autocommit=False
                            ,autoflush=False
                            ,bind=engine
                            ,expire_on_commit=False) # expire_on_commit es para no hacer roundtrip a la db para request responses, mejor que flush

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


