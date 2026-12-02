"""
Virtual try-on service layer.

This module is the ONLY place that talks to an external AI image-generation /
virtual try-on provider. Keeping it isolated here means:
  - the API key never touches the frontend
  - swapping providers later means editing this file only
  - if no provider is configured yet, we fall back to a mock that still
    exercises the full upload -> generate -> store -> return flow

To connect a real provider:
  1. Set TRYON_API_KEY and TRYON_API_URL in backend/.env
  2. Implement `_call_real_provider()` below for that provider's request/response shape
  3. Nothing else in the app needs to change - routers/tryon.py only calls
     `generate_tryon()`.
"""
import os
import shutil
import uuid
from pathlib import Path

import httpx
from dotenv import load_dotenv

load_dotenv()

TRYON_API_KEY = os.getenv("TRYON_API_KEY", "")
TRYON_API_URL = os.getenv("TRYON_API_URL", "")

UPLOAD_DIR = Path(os.getenv("UPLOAD_DIR", "./storage/uploads"))
RESULT_DIR = Path(os.getenv("RESULT_DIR", "./storage/results"))
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
RESULT_DIR.mkdir(parents=True, exist_ok=True)

MAX_UPLOAD_BYTES = 8 * 1024 * 1024  # 8 MB
ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/png", "image/webp"}


class UnsupportedFileError(Exception):
    pass


def save_uploaded_photo(file_bytes: bytes, content_type: str) -> str:
    """Validate and persist an uploaded user photo. Returns a relative path."""
    if content_type not in ALLOWED_CONTENT_TYPES:
        raise UnsupportedFileError("Only JPEG, PNG or WEBP images are accepted.")
    if len(file_bytes) > MAX_UPLOAD_BYTES:
        raise UnsupportedFileError("Image must be under 8 MB.")

    ext = {"image/jpeg": "jpg", "image/png": "png", "image/webp": "webp"}[content_type]
    filename = f"{uuid.uuid4().hex}.{ext}"
    dest = UPLOAD_DIR / filename
    with open(dest, "wb") as f:
        f.write(file_bytes)
    return str(dest)


def delete_photo(path: str) -> None:
    p = Path(path)
    if p.exists() and p.is_file():
        p.unlink()


async def generate_tryon(uploaded_image_path: str, outfit_image_url: str, tryon_id: int) -> str:
    """
    Produce a virtual try-on result image and return its stored path.
    Uses a real provider if TRYON_API_URL/TRYON_API_KEY are configured,
    otherwise falls back to a clearly-labelled mock so the rest of the app
    can be built and tested end-to-end.
    """
    if TRYON_API_URL and TRYON_API_KEY:
        return await _call_real_provider(uploaded_image_path, outfit_image_url, tryon_id)
    return _mock_generate(uploaded_image_path, tryon_id)


async def _call_real_provider(uploaded_image_path: str, outfit_image_url: str, tryon_id: int) -> str:
    """Example shape for a hosted virtual try-on API. Adjust to your chosen provider's docs."""
    async with httpx.AsyncClient(timeout=60) as client:
        with open(uploaded_image_path, "rb") as photo:
            response = await client.post(
                TRYON_API_URL,
                headers={"Authorization": f"Bearer {TRYON_API_KEY}"},
                files={"person_image": photo},
                data={"garment_image_url": outfit_image_url},
            )
        response.raise_for_status()
        result_bytes = response.content

    dest = RESULT_DIR / f"result_{tryon_id}.jpg"
    with open(dest, "wb") as f:
        f.write(result_bytes)
    return str(dest)


def _mock_generate(uploaded_image_path: str, tryon_id: int) -> str:
    """
    Dev-only placeholder: copies the uploaded photo through as the "result"
    so the UI flow (upload -> preview -> result -> delete) can be fully
    tested before a real AI provider is wired up.
    """
    ext = Path(uploaded_image_path).suffix
    dest = RESULT_DIR / f"result_{tryon_id}{ext}"
    shutil.copyfile(uploaded_image_path, dest)
    return str(dest)
