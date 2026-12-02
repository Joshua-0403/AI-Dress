from typing import List, Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

import models
import schemas
from database import get_db

router = APIRouter(prefix="/api/outfits", tags=["outfits"])


@router.get("", response_model=List[schemas.OutfitOut])
def list_outfits(
    category_id: Optional[int] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    style: Optional[str] = None,
    size: Optional[str] = None,
    db: Session = Depends(get_db),
):
    q = db.query(models.Outfit)
    if category_id:
        q = q.filter(models.Outfit.category_id == category_id)
    if min_price is not None:
        q = q.filter(models.Outfit.price >= min_price)
    if max_price is not None:
        q = q.filter(models.Outfit.price <= max_price)
    if style:
        q = q.filter(models.Outfit.style.ilike(f"%{style}%"))
    if size:
        q = q.filter(models.Outfit.sizes.ilike(f"%{size}%"))
    return q.all()


@router.get("/{outfit_id}", response_model=schemas.OutfitOut)
def get_outfit(outfit_id: int, db: Session = Depends(get_db)):
    return db.query(models.Outfit).filter(models.Outfit.outfit_id == outfit_id).first()


@router.post("/recommend", response_model=List[schemas.OutfitOut])
def recommend(payload: schemas.RecommendationRequest, db: Session = Depends(get_db)):
    """Simple rule-based recommender: filters by gender (via category), occasion
    name and optional style/budget. Swap this for a real ranking model later -
    the request/response shape stays the same for the frontend."""
    q = (
        db.query(models.Outfit)
        .join(models.Category)
        .filter(models.Category.gender == payload.gender)
        .filter(models.Category.category_name.ilike(f"%{payload.occasion}%"))
    )
    if payload.style:
        q = q.filter(models.Outfit.style.ilike(f"%{payload.style}%"))
    if payload.budget:
        q = q.filter(models.Outfit.price <= payload.budget)
    return q.all()
