from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Book:
    id: int
    title: str
    author: str
    description: str
    rating: str

    def __init__(self, id, title, author, description, rating):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating


class BookRequest(BaseModel):
    id: Optional[int] = None
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=1, lt=6)


BOOKS = [
    Book(1, "You don't know JS", "Kyle Simpson", "A very nice book!", 5),
    Book(1, "Python FastAPI", "Roger B", "A great book!", 4.5),
    Book(1, "Javascript ES6", "Richard", "Awesome book!", 5),
    Book(1, "Micro Frontend", "Alex", "A good book!", 3),
    Book(1, "Java", "Durga Sir", "Must read book!", 4),
    Book(1, "AWS SDK", "Amazon Web Service", "A very nice book!", 2),
]


@app.get("/books")
async def read_all_books():
    return BOOKS


@app.post("/create-book")
async def create_book(book_request: BookRequest):
    new_book = Book(**book_request.model_dump())
    BOOKS.append(find_book_id(new_book))


def find_book_id(book: Book):
    # if len(BOOKS) > 0:
    #     book.id = BOOKS[-1].id + 1
    # else:
    #     book.id = 1

    book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1

    return book
