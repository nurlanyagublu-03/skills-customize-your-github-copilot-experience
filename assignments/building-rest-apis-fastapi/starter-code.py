from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Book Catalog API")


class Book(BaseModel):
    title: str
    author: str
    year: int = Field(ge=1000, le=2100)


books: dict[int, dict] = {}
next_book_id = 1


@app.get("/")
def read_root():
    return {"message": "Welcome to the Book Catalog API"}


@app.post("/books")
def create_book(book: Book):
    # Add the book to the in-memory dictionary and return it.
    pass


@app.get("/books")
def list_books():
    # Return all stored books as a list.
    pass


@app.get("/books/{book_id}")
def get_book(book_id: int):
    # Return the matching book or raise an HTTPException with status 404.
    pass


@app.put("/books/{book_id}")
def update_book(book_id: int, book: Book):
    # Replace the matching book or raise an HTTPException with status 404.
    pass


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    # Remove the matching book or raise an HTTPException with status 404.
    pass
