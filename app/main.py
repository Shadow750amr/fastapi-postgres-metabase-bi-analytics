from typing import List
from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, String, ForeignKey, select, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, sessionmaker, Session
from pydantic import BaseModel


DATABASE_URL = "sqlite:///./mi_app.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass



class Usuarios(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(30))

    # back_populates apunta al atributo "user" de la clase Emails
    emails: Mapped[List["Emails"]] = relationship(back_populates="user")


class Emails(Base):
    __tablename__ = "emails"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str]
    user_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))

    # back_populates apunta al atributo "emails" de la clase Usuarios
    user: Mapped["Usuarios"] = relationship(back_populates="emails")


Base.metadata.create_all(bind=engine)


class UserContract(BaseModel):
    nombre: str
    email: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


app = FastAPI()

@app.post("/usuarios")
def crear_usuario(usuario: UserContract, db: Session = Depends(get_db)):
    nuevo_usuario = Usuarios(
        nombre=usuario.nombre,
        emails=[Emails(email=usuario.email)]  
    )
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    return {
        "id": nuevo_usuario.id, 
        "nombre": nuevo_usuario.nombre, 
        "email": usuario.email
    }


@app.get("/usuarios")
def listar_usuarios(db: Session = Depends(get_db)):
    usuarios = db.scalars(select(Usuarios)).all()
    return [
        {
            "id": u.id,
            "nombre": u.nombre,
            "correos": [e.email for e in u.emails]
        }
        for u in usuarios
    ]


@app.get("/home")
def bienvenida():
    return "bienvenido/a"


@app.get("/home/get_usuario/{usuario_id}")
def get_usuario(usuario_id: int, db: Session = Depends(get_db)):
    result = db.execute(
        text("SELECT * FROM usuarios WHERE id >= :id"), 
        {"id": usuario_id}
    )
    return result.mappings().all()