from typing import List, Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

import models
import schemas
from database import get_db

router = APIRouter(prefix="/api/categories", tags=["categories"])


@router.get("", response_model=List[schemas.CategoryOut])
def list_categories(gender: Optional[models.Gender] = Query(None), db: Session = Depends(get_db)):
    q = db.query(models.Category)
    if gender:
        q = q.filter(models.Category.gender == gender)
    return q.all()


@router.get("/{category_id}", response_model=schemas.CategoryOut)
def get_category(category_id: int, db: Session = Depends(get_db)):
    return db.query(models.Category).filter(models.Category.category_id == category_id).first()
