from .database import Base
from sqlalchemy import String,ForeignKey
from sqlalchemy.orm import mapped_column,Mapped,relationship


# clases del database side, sirven para mapear tipos y constraints. Como se lee: lado izquierdo es python del lado derecho es la tabla sql
class Usuarios(Base):
    __tablename__ = "usuarios"
    ## aqui le decimos que id es un entero en python y del lado derecho que ademas es primary key (no necesitamos pasarle otra vez que sea entero del lado derecho)
    id: Mapped[int] = mapped_column(primary_key=True) 
    nombre: Mapped[str] = mapped_column(String(30)) #izquierdo str y derecho tmb string

    # join a tabla emails que devuelve una lista en dml (List) haciendo una relationship con backpopulates
    emails_join: Mapped[list["Emails"]] = relationship(back_populates="users_join")


class Emails(Base):
    __tablename__ = "emails"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str]

    # aca esta la foreignkey
    user_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))

    # join a la tabla usuarios de vuelta para terminar la referencia
    users_join: Mapped["Usuarios"] = relationship(back_populates="emails_join")

