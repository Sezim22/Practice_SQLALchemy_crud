from typing import List

from database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey

class UserProfile(Base):
    __tablename__ = 'userprofile'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(32))
    last_name: Mapped[str] = mapped_column(String(32))
    username: Mapped[str] = mapped_column(String, unique=True)

class Category(Base):
    __tablename__ = 'categories'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    category_name: Mapped[str] = mapped_column(String(32), unique=True)
    #products: Mapped[List['Product']] = relationship(back_populates='category')


class Product(Base):
    __tablename__ = 'products'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    product_name: Mapped[str] = mapped_column(String(32), unique=True)
    image: Mapped[int] = mapped_column(Integer)
    price: Mapped[int] = mapped_column(Integer)

    category_id: Mapped[int] = mapped_column(Integer, ForeignKey('categories.id'))
    #category: Mapped['Category'] = relationship(back_populates='products')