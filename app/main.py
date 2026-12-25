# exercises/library-search/app/main.py
# L4 — Library Search API
#
# Run with: uvicorn app.main:app --reload  (from library-search/ folder)

from fastapi import FastAPI
from app.routers.books import router as books_router

app = FastAPI(title="Library Search API", version="1.0.0")

app = FastAPI(title="Library Search API")

app.include_router(books_router, prefix="/books", tags=["books"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)