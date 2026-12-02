import enum
from datetime import datetime

from sqlalchemy import (
    Column, Integer, String, Float, Text, DateTime, ForeignKey, Enum
)
from sqlalchemy.orm import relationship

from database import Base


class Gender(str, enum.Enum):
    male = "male"
    female = "female"


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    gender = Column(Enum(Gender), nullable=False)
    location = Column(String(160), nullable=False)
    address = Column(String(255), nullable=True)
    contact = Column(String(120), nullable=False)  # email or mobile
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    tryons = relationship("TryOnHistory", back_populates="user")


class Category(Base):
    __tablename__ = "categories"

    category_id = Column(Integer, primary_key=True, index=True)
    category_name = Column(String(120), nullable=False)
    gender = Column(Enum(Gender), nullable=False)
    image = Column(String(500), nullable=True)
    description = Column(Text, nullable=True)

    outfits = relationship("Outfit", back_populates="category")


class Outfit(Base):
    __tablename__ = "outfits"

    outfit_id = Column(Integer, primary_key=True, index=True)
    category_id = Column(Integer, ForeignKey("categories.category_id"))
    outfit_name = Column(String(160), nullable=False)
    image = Column(String(500), nullable=True)
    description = Column(Text, nullable=True)
    price = Column(Float, default=0)
    style = Column(String(120), nullable=True)
    sizes = Column(String(120), nullable=True)  # comma separated, e.g. "S,M,L,XL"

    category = relationship("Category", back_populates="outfits")
    products = relationship("Product", back_populates="outfit")
    tryons = relationship("TryOnHistory", back_populates="outfit")


class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True, index=True)
    outfit_id = Column(Integer, ForeignKey("outfits.outfit_id"))
    product_type = Column(String(80), nullable=False)  # e.g. Blazer, Shirt, Shoes
    product_name = Column(String(160), nullable=False)
    brand = Column(String(120), nullable=True)
    price = Column(Float, default=0)
    image = Column(String(500), nullable=True)
    size = Column(String(120), nullable=True)
    color = Column(String(80), nullable=True)
    rating = Column(Float, default=0)
    description = Column(Text, nullable=True)
    shopping_url = Column(String(500), nullable=True)

    outfit = relationship("Outfit", back_populates="products")


class TryOnHistory(Base):
    __tablename__ = "tryon_history"

    tryon_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    outfit_id = Column(Integer, ForeignKey("outfits.outfit_id"))
    uploaded_image = Column(String(500), nullable=False)
    generated_image = Column(String(500), nullable=True)
    status = Column(String(40), default="pending")  # pending | done | failed
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="tryons")
    outfit = relationship("Outfit", back_populates="tryons")
