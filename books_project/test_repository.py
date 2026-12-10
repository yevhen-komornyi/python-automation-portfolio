from models import Book
from repository import BookRepository


def test_count_after_save_books(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([Book("A", 10.0), Book("B", 20.0)])
    assert repo.count() == 2


def test_average_price_is_correct(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([Book("A", 10.0), Book("B", 30.0)])
    assert repo.average_price() == 20.0


def test_top_expensive_book(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([Book("A", 10.0), Book("B", 30.0)])
    assert repo.top_expensive(n=1) == [Book("B", 30.0)]


def test_save_books_keeps_old_books_when_adding_new(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([Book("A", 10.0), Book("B", 30.0)])
    repo.save_books([Book("C", 50.0)])
    assert repo.count() == 3
    assert repo.top_expensive(n=1) == [Book("C", 50.0)]


def test_cheaper_than(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([Book("A", 10.0), Book("B", 25.0), Book("C", 50.0)])
    cheaper = repo.cheaper_than(30)
    assert cheaper == [Book("A", 10.0), Book("B", 25.0)]


def test_average_price_with_no_books(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    assert repo.average_price() == 0


def test_save_books_updates_price_of_existing_book(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([Book("A", 10.0)])
    repo.save_books([Book("A", 99.0)])
    assert repo.count() == 1
    assert repo.top_expensive(n=1) == [Book("A", 99.0)]

def test_save_books_does_not_duplicate_same_books(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    books = [Book("A", 10.0), Book("B", 30.0)]
    repo.save_books(books)
    repo.save_books(books)
    assert repo.count() == 2

def test_save_and_read_book_with_category(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    book = Book("A", 10.0, "Fiction")
    repo.save_books([book])
    assert repo.count() == 1
    assert repo.top_expensive(n=1) == [book]

def test_books_per_category_single_category(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    books = [Book("A", 10.0, "Fiction"), Book("B", 20.0, "Fiction")]
    repo.save_books(books)
    stats = repo.books_per_category()
    assert len(stats) == 1
    assert stats[0] == ("Fiction", 2, 15.0)

def test_book_without_category(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    books = [Book("A", 10.0), Book("B", 20.0, "Fiction")]
    repo.save_books(books)
    assert repo.count() == 2
    assert repo.top_expensive(n=2) == [Book("B", 20.0, "Fiction"), Book("A", 10.0)]

def test_update_book_category_on_resave(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    book = Book("A", 10.0, "Fiction")
    repo.save_books([book])
    book = Book("A", 10.0, "Science")
    repo.save_books([book])
    stats = repo.books_per_category()
    assert repo.count() == 1
    assert len(stats) == 1
    assert stats[0] == ("Science", 1, 10)

def test_books_per_category(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    books = [
        Book("A", 10.0, "Fiction"), 
        Book("B", 20.0, "Fiction"), 
        Book("C", 30.0, "Science"), 
        Book("D", 10.0, "Science")
    ]
    repo.save_books(books)
    stats = repo.books_per_category()
    assert len(stats) == 2
    assert stats[0] == ("Science", 2, 20.0)
    assert stats[1] == ("Fiction", 2, 15.0)

def test_resave_without_category_clears_category(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([Book("A", 10.0, "Fiction")])
    repo.save_books([Book("A", 10.0)])
    assert repo.top_expensive(n=1) == [Book("A", 10.0)]

def test_cheaper_than_returns_categories(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([
        Book("A", 10.0),
        Book("B", 12.0, "Fiction"),
        Book("C", 50.0, "Science"),
    ])
    assert repo.cheaper_than(15) == [Book("A", 10.0), Book("B", 12.0, "Fiction")]