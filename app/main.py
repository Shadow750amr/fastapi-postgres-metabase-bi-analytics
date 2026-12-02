from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

# Propios 
from .models import Usuarios, Emails
from .schemas import UserContract
from .database import get_db, Base, engine

# Crea las tablas usando el Base que heredaron Usuarios y Emails
Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post("/usuarios")
def crear_usuario(usuario: UserContract, db: Session = Depends(get_db)):
    nuevo_usuario = Usuarios(
        nombre=usuario.nombre,
        emails_join=[Emails(email=usuario.email)]
    )
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    return nuevo_usuario


@app.get("/consulta_usuarios/")
def get_usuario(db: Session = Depends(get_db)):
    result = db.execute(
        text("SELECT * FROM usuarios WHERE id >= :id"),
        {"id": 0}
    )
    return result.mappings().all()