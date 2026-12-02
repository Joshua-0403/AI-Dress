from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

import models
import schemas
from database import get_db
from auth import get_current_user
from services.tryon_service import (
    save_uploaded_photo,
    delete_photo,
    generate_tryon,
    UnsupportedFileError,
)

router = APIRouter(prefix="/api/tryon", tags=["tryon"])


@router.post("", response_model=schemas.TryOnOut)
async def create_tryon(
    outfit_id: int,
    photo: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    outfit = db.query(models.Outfit).filter(models.Outfit.outfit_id == outfit_id).first()
    if not outfit:
        raise HTTPException(status_code=404, detail="Outfit not found.")

    file_bytes = await photo.read()
    try:
        saved_path = save_uploaded_photo(file_bytes, photo.content_type)
    except UnsupportedFileError as e:
        raise HTTPException(status_code=400, detail=str(e))

    record = models.TryOnHistory(
        user_id=current_user.user_id,
        outfit_id=outfit_id,
        uploaded_image=saved_path,
        status="pending",
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    try:
        result_path = await generate_tryon(saved_path, outfit.image or "", record.tryon_id)
        record.generated_image = result_path
        record.status = "done"
    except Exception:
        record.status = "failed"
    db.commit()
    db.refresh(record)
    return record


@router.get("/{tryon_id}", response_model=schemas.TryOnOut)
def get_tryon(
    tryon_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    record = (
        db.query(models.TryOnHistory)
        .filter(models.TryOnHistory.tryon_id == tryon_id, models.TryOnHistory.user_id == current_user.user_id)
        .first()
    )
    if not record:
        raise HTTPException(status_code=404, detail="Try-on not found.")
    return record


@router.get("/{tryon_id}/image/{which}")
def get_tryon_image(
    tryon_id: int,
    which: str,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    """which = 'original' or 'result'. Images are private to the owning user."""
    record = (
        db.query(models.TryOnHistory)
        .filter(models.TryOnHistory.tryon_id == tryon_id, models.TryOnHistory.user_id == current_user.user_id)
        .first()
    )
    if not record:
        raise HTTPException(status_code=404, detail="Try-on not found.")
    path = record.uploaded_image if which == "original" else record.generated_image
    if not path:
        raise HTTPException(status_code=404, detail="Image not available.")
    return FileResponse(path)


@router.delete("/{tryon_id}")
def delete_tryon(
    tryon_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    """Lets a user delete their uploaded photo and generated result, per the
    app's privacy requirement."""
    record = (
        db.query(models.TryOnHistory)
        .filter(models.TryOnHistory.tryon_id == tryon_id, models.TryOnHistory.user_id == current_user.user_id)
        .first()
    )
    if not record:
        raise HTTPException(status_code=404, detail="Try-on not found.")

    delete_photo(record.uploaded_image)
    if record.generated_image:
        delete_photo(record.generated_image)

    db.delete(record)
    db.commit()
    return {"deleted": True}
