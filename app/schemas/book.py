# exercises/library-search/app/schemas/book.py
# L4 — Library Search — Book schema and sort enum

from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum

class SortField(str, Enum):
    title = "title"
    author = "author"
    rating = "rating"
    year = "year"

class Book(BaseModel):
    """Represents a book in the library catalog."""
    id: int
    title: str
    author: str
    genre: str
    rating: float = Field(ge=0, le=5)
    year: int =Field(ge=1500, le=2500)
    available: bool = True