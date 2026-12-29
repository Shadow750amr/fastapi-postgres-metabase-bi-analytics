from datetime import datetime
from decimal import Decimal

from sqlalchemy import (  # DateTime con T mayuscula xddd
    Boolean,
    DateTime,
    ForeignKey,
    Numeric,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base

# aca se crean las tablas de sqlalchemy


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(
        primary_key=True
    )  # unique is already set by default
    name: Mapped[str] = mapped_column(String(30))
    emails_join: Mapped[list["Email"]] = relationship(back_populates="users_join")
    date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=True,
    )
    # server default le dice a postgres que se encargue de los upsert de la fecha
    # cuidado con el renombrado de columnas:
    #  por default las anteriores se eliminan de modo que renombrado de columnas genera: ALTER TABLE DROP COLUMN y ALTER TABLE ADD COLUMN
    hashed_password: Mapped[str]
    is_current: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)


class Email(Base):
    __tablename__ = "emails"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(30), unique=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), unique=True)
    users_join: Mapped["User"] = relationship(
        back_populates="emails_join"
    )  # Mapped con la clase sin list significa 1 a 1


class Product(Base):
    __tablename__ = "products"
    product_id: Mapped[int] = mapped_column(primary_key=True)
    product_name: Mapped[str]
    order_detail_join: Mapped["OrderDetail"] = relationship(
        back_populates="products_join"
    )  # lo mismo, un producto puede estar varias veces en el detalle de la orden


class Order(Base):
    __tablename__ = "orders"
    order_id: Mapped[int] = mapped_column(primary_key=True)
    """
    total_amount: Mapped[Decimal] = mapped_column(Numeric(6,3)) 
    status: Mapped[str]
    created_at: Mapped[datetime]
    """
    order_details_join: Mapped[list["OrderDetail"]] = relationship(
        back_populates="orders_join"
    )  # list["OrderDetail"] se traduce a 1 a muchos, 1 orden puede estar varias veces en el detalle de la orden


class OrderDetail(Base):
    __tablename__ = "order_details"
    order_detail_id: Mapped[int] = mapped_column(primary_key=True)
    quantity: Mapped[int]  # por ell momento manual
    unit_price: Mapped[Decimal] = mapped_column(Numeric(6, 3))  # por ell momento manual

    # order
    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.order_id")
    )  # referencia order
    orders_join: Mapped["Order"] = relationship(
        back_populates="order_details_join"
    )  # join

    # product
    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.product_id")
    )  # referencia products
    products_join: Mapped["Product"] = relationship(
        back_populates="order_detail_join"
    )  # join
