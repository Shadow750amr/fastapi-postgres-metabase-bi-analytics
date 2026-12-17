from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import ForeignKey,String,func,DateTime,Boolean  # DateTime con T mayuscula xddd
from .database import Base
from datetime import datetime



# aca se crean las tablas de sqlalchemy


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True) #unique is already set by default
    name: Mapped[str] = mapped_column(String(30))
    emails_join : Mapped[list["Email"]] = relationship(back_populates="users_join")
    date: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=True,) 
    #server default le dice a postgres que se encargue de los upsert de la fecha
    # cuidado con el renombrado de columnas:
        #  por default las anteriores se eliminan de modo que renombrado de columnas genera: ALTER TABLE DROP COLUMN y ALTER TABLE ADD COLUMN
    hashed_password: Mapped[str]
    is_current: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

class Email(Base):
    __tablename__= "emails"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str]  = mapped_column(String(30),unique=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"),unique=True)
    users_join : Mapped["User"] = relationship(back_populates="emails_join")



class Sales(Base):
    __tablename__= "sales"
    sale_id: Mapped[str] = mapped_column(primary_key=True)
    amount : Mapped[int] 



