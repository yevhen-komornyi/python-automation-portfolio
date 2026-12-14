from models import Book
from repository import BookRepository

def make_book(title, price, category=None, url=None):
    return Book(title, price, url or f"https://example.com/{title}", category)


def test_count_after_save_books(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([make_book("A", 10.0), make_book("B", 20.0)])
    assert repo.count() == 2


def test_average_price_is_correct(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([make_book("A", 10.0), make_book("B", 30.0)])
    assert repo.average_price() == 20.0


def test_top_expensive_book(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([make_book("A", 10.0), make_book("B", 30.0)])
    assert repo.top_expensive(n=1) == [make_book("B", 30.0)]


def test_save_books_keeps_old_books_when_adding_new(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([make_book("A", 10.0), make_book("B", 30.0)])
    repo.save_books([make_book("C", 50.0)])
    assert repo.count() == 3
    assert repo.top_expensive(n=1) == [make_book("C", 50.0)]


def test_cheaper_than(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([make_book("A", 10.0), make_book("B", 25.0), make_book("C", 50.0)])
    cheaper = repo.cheaper_than(30)
    assert cheaper == [make_book("A", 10.0), make_book("B", 25.0)]


def test_average_price_with_no_books(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    assert repo.average_price() == 0


def test_save_books_updates_price_of_existing_book(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([make_book("A", 10.0)])
    repo.save_books([make_book("A", 99.0)])
    assert repo.count() == 1
    assert repo.top_expensive(n=1) == [make_book("A", 99.0)]


def test_save_books_does_not_duplicate_same_books(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    books = [make_book("A", 10.0), make_book("B", 30.0)]
    repo.save_books(books)
    repo.save_books(books)
    assert repo.count() == 2


def test_save_and_read_book_with_category(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    book = make_book("A", 10.0, "Fiction")
    repo.save_books([book])
    assert repo.count() == 1
    assert repo.top_expensive(n=1) == [book]


def test_books_per_category_single_category(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    books = [make_book("A", 10.0, "Fiction"), make_book("B", 20.0, "Fiction")]
    repo.save_books(books)
    stats = repo.books_per_category()
    assert len(stats) == 1
    assert stats[0] == ("Fiction", 2, 15.0)


def test_book_without_category(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    books = [make_book("A", 10.0), make_book("B", 20.0, "Fiction")]
    repo.save_books(books)
    assert repo.count() == 2
    assert repo.top_expensive(n=2) == [make_book("B", 20.0, "Fiction"), make_book("A", 10.0)]


def test_update_book_category_on_resave(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    book = make_book("A", 10.0, "Fiction")
    repo.save_books([book])
    book = make_book("A", 10.0, "Science")
    repo.save_books([book])
    stats = repo.books_per_category()
    assert repo.count() == 1
    assert len(stats) == 1
    assert stats[0] == ("Science", 1, 10)


def test_books_per_category(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    books = [
        make_book("A", 10.0, "Fiction"), 
        make_book("B", 20.0, "Fiction"), 
        make_book("C", 30.0, "Science"), 
        make_book("D", 10.0, "Science")
    ]
    repo.save_books(books)
    stats = repo.books_per_category()
    assert len(stats) == 2
    assert stats[0] == ("Science", 2, 20.0)
    assert stats[1] == ("Fiction", 2, 15.0)


def test_resave_without_category_clears_category(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([make_book("A", 10.0, "Fiction")])
    repo.save_books([make_book("A", 10.0)])
    assert repo.top_expensive(n=1) == [make_book("A", 10.0)]


def test_cheaper_than_returns_categories(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([
        make_book("A", 10.0),
        make_book("B", 12.0, "Fiction"),
        make_book("C", 50.0, "Science"),
    ])
    assert repo.cheaper_than(15) == [make_book("A", 10.0), make_book("B", 12.0, "Fiction")]


def test_two_books_with_same_title_are_both_saved(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([
        make_book("Same title", 46.02, "Fantasy", url="https://example.com/a"),
        make_book("Same title", 32.30, "Fantasy", url="https://example.com/b"),
    ])
    assert repo.count() == 2


def test_same_url_updates_title_and_price(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([make_book("Old", 10.0, url="https://example.com/x")])
    repo.save_books([make_book("New", 99.0, url="https://example.com/x")])
    assert repo.count() == 1
    assert repo.top_expensive(n=1) == [make_book("New", 99.0, url="https://example.com/x")]


def test_category_exist_returns_correct_value(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([make_book("Old", 10.0, url="https://example.com/x", category="Travel")])
    assert repo.category_exists("travel")
    assert repo.category_exists("  trAvel  ")
    assert repo.category_exists("Travel  ")
    assert repo.category_exists("   TRAVEL")
    assert repo.category_exists("Rravel") is False

BOOKS = [make_book("A", 12.5, url="https://example.com/a", category="Travel"),
        make_book("B", 14.5, url="https://example.com/b", category="Travel"),
        make_book("C", 11.5, url="https://example.com/c", category="Mystery"),
        make_book("D", 17.5, url="https://example.com/d", category="Classics"),
        make_book("E", 34.5, url="https://example.com/e", category="Fiction")]

def test_books_in_category_returns_books_sorted_by_price_desc(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books(BOOKS)

    assert repo.books_in_category("Travel") == [make_book("B", 14.5, url="https://example.com/b", category="Travel"), make_book("A", 12.5, url="https://example.com/a", category="Travel")]


def test_books_in_category_ignores_case_and_spaces(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books(BOOKS)

    assert repo.books_in_category("  tRavel") == [make_book("B", 14.5, url="https://example.com/b", category="Travel"), make_book("A", 12.5, url="https://example.com/a", category="Travel")]
    assert repo.books_in_category("Travel  ") == [make_book("B", 14.5, url="https://example.com/b", category="Travel"), make_book("A", 12.5, url="https://example.com/a", category="Travel")]
    assert repo.books_in_category("  TRAVEL  ") == [make_book("B", 14.5, url="https://example.com/b", category="Travel"), make_book("A", 12.5, url="https://example.com/a", category="Travel")]
    

def test_books_in_category_returns_empty_list_for_unknown_category(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books(BOOKS)

    assert repo.books_in_category("Rravel") == []


def test_category_exists_even_when_it_has_no_books(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    repo.save_books([make_book("A", 12.5, url="https://example.com/a", category="Fiction")])
    repo.save_books([make_book("A", 12.5, url="https://example.com/a", category="Science")])
    assert repo.category_exists("Fiction")
    assert repo.books_in_category("Fiction") == []
    assert repo.books_in_category("Science") == [make_book("A", 12.5, url="https://example.com/a", category="Science")]
    assert repo.count() == 1


def test_books_per_category_sorts_ties_by_name(tmp_path):
    repo = BookRepository(str(tmp_path / "test.db"))
    books = [
    make_book("C", 20.0, "Science"),
    make_book("D", 10.0, "Science"),
    make_book("A", 10.0, "Fiction"),
    make_book("B", 20.0, "Fiction"),
    ]
    repo.save_books(books)
    stats = repo.books_per_category()
    assert len(stats) == 2
    assert stats == [("Fiction", 2, 15.0), ("Science", 2, 15.0)]