# exercises/library-search/app/routers/books.py
# L4 — Library Search endpoints

from fastapi import APIRouter, Query, HTTPException

from app.schemas.book import Book, SortField
from typing import Optional

router = APIRouter()

# Sample in-memory library — 10+ books across multiple genres
BOOKS: list[dict] = [
    {"id": 1, "title": "1984", "author": "George Orwell", "genre": "fiction", "rating": 4.7, "year": 1949, "available": True},
    {"id": 2, "title": "Animal Farm", "author": "George Orwell", "genre": "fiction", "rating": 4.4, "year": 1945, "available": False},
    {"id": 3, "title": "Dune", "author": "Frank Herbert", "genre": "science fiction", "rating": 4.6, "year": 1965, "available": True},
    {"id": 4, "title": "The Hobbit", "author": "J. R. R. Tolkien", "genre": "fantasy", "rating": 4.8, "year": 1937, "available": True},
    {"id": 5, "title": "The Big Sleep", "author": "Raymond Chandler", "genre": "mystery", "rating": 3.9, "year": 1939, "available": False},
    {"id": 6, "title": "Pride and Prejudice", "author": "Jane Austen", "genre": "romance", "rating": 4.5, "year": 1813, "available": True},
    {"id": 7, "title": "A Wizard of Earthsea", "author": "Ursula K. Le Guin", "genre": "fantasy", "rating": 4.3, "year": 1968, "available": False},
    {"id": 8, "title": "The Left Hand of Darkness", "author": "Ursula K. Le Guin", "genre": "science fiction", "rating": 4.2, "year": 1969, "available": True},
    {"id": 9, "title": "Silent Spring", "author": "Rachel Carson", "genre": "nonfiction", "rating": 4.1, "year": 1962, "available": True},
    {"id": 10, "title": "The Time Machine", "author": "H. G. Wells", "genre": "science fiction", "rating": 3.8, "year": 1895, "available": False},
]

@router.get("/{book_id}", response_model=Book)
def get_book(book_id: int):
    """
    Returns a single book by ID.

    TODO: Find the book in BOOKS, raise 404 if not found.
    """
    for book in BOOKS:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail=f"Book {book_id} not found")

@router.get("/", response_model=list[Book])
def search_books(
    genre: Optional[str] = Query(None, description="Filter by genre"),
    min_rating: float = Query(0.0, ge=0.0, le=5.0, description="Minimum rating"),
    sort_by: SortField = Query(SortField.title, description="Sort field"),
    limit: int = Query(10, ge=1, le=100, description="Max results to return"),
):
    
    """Searches and filters books."""
    results = BOOKS.copy()

    if genre:
        results = [b for b in results if b["genre"].lower() == genre.lower()]
    results = [b for b in results if b["rating"] >= min_rating]

    # Sort and limit
    results.sort(key=lambda b: b[sort_by.value])
    return results[:limit]
    
AUTHORS = {
    1: "George Orwell",
    2: "Frank Herbert",
    3: "J. R. R. Tolkien",
    4: "Raymond Chandler",
    5: "Jane Austen",
    6: "Ursula K. Le Guin",
    7: "Rachel Carson",
    8: "H. G. Wells",
}

@router.get("/authors/{author_id}/books", response_model=list[Book])
def get_books_by_author(author_id: int):
    """Returns all books by the specified author."""

    author_name = AUTHORS.get(author_id)
    if author_name is None:
        raise HTTPException(status_code=404, detail="Author {author_id} not found")
    return [b for b in BOOKS if b["author"] == author_name]
    
    
    
