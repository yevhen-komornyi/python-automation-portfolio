import pytest
from fastapi.testclient import TestClient

from api import app, get_repo
from models import Book
from repository import BookRepository


@pytest.fixture
def repo(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([
        Book("A", 20.0, url="https://example.com/book-a", category="Travel"),
        Book("B", 40.0, url="https://example.com/book-b", category="Travel"),
        Book("C", 35.0, url="https://example.com/book-c", category="Science"),
        Book("D", 10.0, url="https://example.com/book-d", category="Novel")
    ])
    return repo


@pytest.fixture
def client(repo):
    app.dependency_overrides[get_repo] = lambda: repo
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_stats(client):
    response = client.get("/stats")
    assert response.status_code == 200
    assert response.json() == {"count":4,"average_price":26.25}


def test_books_top(client):
    response = client.get("/books/top?n=2")
    assert response.status_code == 200
    assert response.json() == [
        {"title": "B", "price": 40.0, "url": "https://example.com/book-b", "category": "Travel"},
        {"title": "C", "price": 35.0, "url": "https://example.com/book-c", "category": "Science"}
    ]


def test_books_top_with_zero_n(client):
    response = client.get("/books/top?n=0")
    assert response.status_code == 422


def test_categories(client):
    response = client.get("/categories")
    assert response.status_code == 200
    assert response.json() == [
        {"name":"Science","count":1,"average_price":35.0},
        {"name":"Travel","count":2,"average_price":30.0},
        {"name":"Novel","count":1,"average_price":10.0}
    ]


def test_category_books_returns_books_sorted_by_price(client):
    response = client.get("/categories/Travel/books")
    assert response.status_code == 200
    assert response.json() == [
        {"title":"B","price":40.0,"url":"https://example.com/book-b","category":"Travel"},
        {"title":"A","price":20.0,"url":"https://example.com/book-a","category":"Travel"}
    ]


def test_category_books_ignores_case(client):
    response = client.get("/categories/travel/books")
    assert response.status_code == 200
    assert response.json() == [
        {"title":"B","price":40.0,"url":"https://example.com/book-b","category":"Travel"},
        {"title":"A","price":20.0,"url":"https://example.com/book-a","category":"Travel"}
    ]


def test_categories_nowhere_books(client):
    response = client.get("/categories/Nowhere/books")
    assert response.status_code == 404
    assert response.json()["detail"] == "Category 'Nowhere' not found."


def test_category_without_books(repo, client):
    repo.save_books([Book("D", 10.0, url="https://example.com/book-d", category="Poem")])
    response = client.get("/categories/Novel/books")
    assert response.status_code == 200
    assert response.json() == []
    assert client.get("/categories/Poem/books").json() == [{"title":"D","price":10.0,"url":"https://example.com/book-d","category":"Poem"}]


def test_books_top_default_value(client):
    response = client.get("/books/top")
    assert response.status_code == 200
    assert response.json() == [
        {"title":"B","price":40.0,"url":"https://example.com/book-b","category":"Travel"},
        {"title":"C","price":35.0,"url":"https://example.com/book-c","category":"Science"},
        {"title":"A","price":20.0,"url":"https://example.com/book-a","category":"Travel"},
        {"title":"D","price":10.0,"url":"https://example.com/book-d","category":"Novel"}
    ]


def test_books_top_above_limit(client):
    response = client.get("/books/top?n=51")
    assert response.status_code == 422


def test_books_top_limit(client):
    response = client.get("/books/top?n=50")
    assert response.status_code == 200


def test_ping(client):
    response = client.get("/ping")
    assert response.status_code == 200
    assert response.json() == {"status":"ok"}


def test_main_address(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "I am running"