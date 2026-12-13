from fastapi import FastAPI, Query, HTTPException, status
from repository import BookRepository
from dataclasses import asdict
from typing import Annotated

app = FastAPI(title="Books API")
repo = BookRepository()


@app.get("/")
def root():
    return {"message": "I am running", "version": 1.0}

@app.get("/ping")
def ping():
    return {"status": "ok"}

@app.get("/stats")
def stats():
    result = {
        "count": repo.count(),
        "average_price": round(repo.average_price(), 2)
    }
    return result

@app.get("/books/top")
def top_books(n: Annotated[int, Query(ge=1, le=50)] = 5):
    books = repo.top_expensive(n)
    books_list = []
    for book in books:
        books_list.append(asdict(book))
    return books_list

@app.get("/categories")
def categories():
    categories_stats = repo.books_per_category()
    result_list = [
        {
            "name": name,
            "count": count,
            "average_price": round(avg_price, 2)
        }
        for name, count, avg_price in categories_stats
    ]
    return result_list

@app.get("/categories/{name}/books")
def books_by_categories(name: str):
    if not repo.category_exists(name):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category '{name}' not found."
        )
    books = repo.books_in_category(name)
    result_list = [asdict(book) for book in books]
    return result_list