from models import Book


def test_str_shows_title_and_price():
    book = Book("Python", 45.5)
    assert str(book) == "Python (£45.50)"


def test_book_stores_title_and_price():
    book = Book("Test Book", 23.55)
    assert book.title == 'Test Book'
    assert book.price == 23.55


def test_repr_contains_title():
    book = Book("Test Book 2", 34.7)
    assert book.title in repr(book)


def test_books_with_same_data_are_equal():
    assert Book("A", 10.0) == Book("A", 10.0)


def test_books_with_different_data_are_not_equal():
    assert Book("A", 10.0) != Book("B", 10.0)
    assert Book("A", 10.0) != Book("A", 20.0)


def test_book_is_not_equal_to_other_types():
    assert Book("A", 10.0) != "A"