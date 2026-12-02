from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, ConfigDict

from models import Gender


# ---------- Users ----------
class UserCreate(BaseModel):
    name: str
    gender: Gender
    location: str
    address: Optional[str] = None
    contact: str
    password: str


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    user_id: int
    name: str
    gender: Gender
    location: str
    address: Optional[str] = None
    contact: str


class LoginRequest(BaseModel):
    contact: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


# ---------- Categories ----------
class CategoryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    category_id: int
    category_name: str
    gender: Gender
    image: Optional[str] = None
    description: Optional[str] = None


# ---------- Outfits ----------
class OutfitOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    outfit_id: int
    category_id: int
    outfit_name: str
    image: Optional[str] = None
    description: Optional[str] = None
    price: float
    style: Optional[str] = None
    sizes: Optional[str] = None


# ---------- Products ----------
class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    product_id: int
    outfit_id: int
    product_type: str
    product_name: str
    brand: Optional[str] = None
    price: float
    image: Optional[str] = None
    size: Optional[str] = None
    color: Optional[str] = None
    rating: float
    description: Optional[str] = None
    shopping_url: Optional[str] = None


# ---------- Try-on ----------
class TryOnOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    tryon_id: int
    user_id: int
    outfit_id: int
    uploaded_image: str
    generated_image: Optional[str] = None
    status: str
    created_at: datetime


class RecommendationRequest(BaseModel):
    gender: Gender
    occasion: str  # matches a category_name
    style: Optional[str] = None
    budget: Optional[float] = None
