from models import Book

URL = "https://example.com/book"


def test_str_shows_title_and_price():
    book = Book("Python", 45.5, URL)
    assert str(book) == "Python (£45.50)"


def test_book_stores_title_price_url_and_category():
    book = Book("Test Book", 23.55, URL, "Fiction")
    assert book.title == 'Test Book'
    assert book.price == 23.55
    assert book.url == "https://example.com/book"
    assert book.category == "Fiction"


def test_category_is_none_by_default():
    assert Book("A", 10.0, URL).category is None


def test_repr_contains_title():
    book = Book("Test Book 2", 34.7, URL)
    assert book.title in repr(book)


def test_books_with_same_data_are_equal():
    assert Book("A", 10.0, URL) == Book("A", 10.0, URL)


def test_books_with_different_data_are_not_equal():
    assert Book("A", 10.0, URL) != Book("B", 10.0, URL)
    assert Book("A", 10.0, URL) != Book("A", 20.0, URL)
    assert Book("A", 10.0, URL) != Book("A", 10.0, "https://example.com/other")


def test_book_is_not_equal_to_other_types():
    assert Book("A", 10.0, URL) != "A"