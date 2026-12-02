from typing import List, Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import models
import schemas
from database import get_db

router = APIRouter(prefix="/api/products", tags=["products"])


@router.get("", response_model=List[schemas.ProductOut])
def list_products(outfit_id: Optional[int] = None, db: Session = Depends(get_db)):
    q = db.query(models.Product)
    if outfit_id:
        q = q.filter(models.Product.outfit_id == outfit_id)
    return q.all()


@router.get("/{product_id}", response_model=schemas.ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    return db.query(models.Product).filter(models.Product.product_id == product_id).first()
