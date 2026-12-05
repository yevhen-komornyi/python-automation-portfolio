from models import Book
from repository import BookRepository


def test_count_after_replace_all(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.replace_all([Book("A", 10.0), Book("B", 20.0)])
    assert repo.count() == 2


def test_average_price_is_correct(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.replace_all([Book("A", 10.0), Book("B", 30.0)])
    assert repo.average_price() == 20.0


def test_top_expensive_book(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.replace_all([Book("A", 10.0), Book("B", 30.0)])
    assert repo.top_expensive(n=1) == [Book("B", 30.0)]


def test_replace_all_replaces_old_books_with_new(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.replace_all([Book("A", 10.0), Book("B", 30.0)])
    repo.replace_all([Book("C", 50.0)])
    assert repo.count() == 1
    assert repo.top_expensive(n=5) == [Book("C", 50.0)]


def test_cheaper_than(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.replace_all([Book("A", 10.0), Book("B", 25.0), Book("C", 50.0)])
    cheaper = repo.cheaper_than(30)
    assert cheaper == [Book("A", 10.0), Book("B", 25.0)]


def test_average_price_with_no_books(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    assert repo.average_price() == 0


def test_replace_all_does_not_duplicate_data(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    books = [Book("A", 10.0), Book("B", 30.0)]
    repo.replace_all(books)
    repo.replace_all(books)
    assert repo.count() == 2