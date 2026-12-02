# AI Dress – AI Powered Fashion & Virtual Try-On

A full-stack app: register → pick an occasion → browse outfit combinations →
pick individual pieces → upload a photo for an AI virtual try-on → shop the
real product links.

```
ai-dress/
├── backend/      FastAPI + SQLite (or swap for MySQL/Postgres/Mongo)
└── frontend/     React (Vite) single-page app
```

## 1. Backend setup

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env            # then edit JWT_SECRET at minimum
python seed_data.py             # creates ai_dress.db with demo categories/outfits/products
uvicorn main:app --reload --port 8000
```

API docs are auto-generated at `http://localhost:8000/docs`.

### Connecting a real virtual try-on AI

The whole app is wired to `backend/services/tryon_service.py`. Until you set
`TRYON_API_KEY` and `TRYON_API_URL` in `.env`, it uses a mock that just
passes the uploaded photo through, so you can test the full flow end to end.
To go live:

1. Pick a hosted virtual try-on / image-generation API (e.g. an image model
   that accepts a person photo + garment image and returns a composited
   result).
2. Fill in `TRYON_API_KEY` / `TRYON_API_URL` in `.env`.
3. Adjust the request/response handling inside `_call_real_provider()` to
   match that provider's exact API shape.

No other file needs to change — the router and frontend only call
`generate_tryon()`.

### Swapping the database

Models are plain SQLAlchemy (`backend/models.py`). SQLite is the default for
local dev; point `DATABASE_URL` in `.env` at a MySQL/Postgres instance to use
one of those instead. If you specifically want MongoDB, replace
`database.py`/`models.py` with a Motor/PyMongo layer — the router files call
generic CRUD functions so the swap is isolated to those two files plus the
routers' query lines.

## 2. Frontend setup

```bash
cd frontend
npm install
cp .env.example .env             # points at the backend URL
npm run dev
```

Visit `http://localhost:5173`.

## Real shopping links

Product URLs live in the `products` table (`shopping_url` column). The seed
script uses placeholder `example-retailer.com` links — replace them with
real product URLs before going live. The app never generates fake URLs on
the fly; "Shop Now" always opens exactly what's stored in the database.

## Privacy

Uploaded photos and generated try-on results are stored outside the web
root (`backend/storage/`), served only to their owning, authenticated user
via `/api/tryon/{id}/image/{original|result}`, and can be permanently
deleted with the "Delete my photo & result" button (calls
`DELETE /api/tryon/{id}`).

## What's stubbed vs. real

- **Real**: registration/login with hashed passwords + JWT, category/outfit/
  product browsing with filters, product detail + shop-now links, try-on
  upload/delete flow, SQLite persistence.
- **Stubbed, ready to swap**: the actual AI image-generation call (mock
  pass-through until you add a provider), the product catalog (seeded demo
  data — replace with your real inventory).
