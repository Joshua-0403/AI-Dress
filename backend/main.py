import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from database import Base, engine
from routers import users, categories, outfits, products, tryon

load_dotenv()

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Dress API",
    description="AI Dress - AI Powered Fashion & Virtual Try-On",
    version="1.0.0",
)

FRONTEND_ORIGIN = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(categories.router)
app.include_router(outfits.router)
app.include_router(products.router)
app.include_router(tryon.router)


@app.get("/api/health")
def health():
    return {"status": "ok", "app": "AI Dress"}
