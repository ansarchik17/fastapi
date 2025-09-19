from fastapi import FastAPI, HTTPException

import uvicorn
from pydantic import BaseModel

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Books",
        "author": "Ansar",
    },
    {
        "id": 2,
        "title": "Python Basics",
        "author": "Askar",
    }
]

@app.get("/books",
         tags=["Books"],
         summary="Get all books",)
def read_books():
    return books

@app.get("books/{book_id}",
         tags=["Books"],
         summary="Get book by id",)
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

class NewBook(BaseModel):
    title: str
    author: str
@app.post("/books", tags=["Books"])
def create_book(new_book: NewBook):
    books.append({
        "id": len(books) + 1,
        "title": new_book.title,
        "author": new_book.author,
    })
    return {"success": True, "message": "New book created"}

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)