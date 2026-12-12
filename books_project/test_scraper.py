from bs4 import BeautifulSoup

from scraper import parse_books, parse_categories, find_next_page


PAGE_URL = "https://books.toscrape.com/catalogue/page-1.html"

HTML = """
<article class="product_pod">
    <h3><a title="Test Book" href="test-book_1/index.html">Test...</a></h3>
    <p class="price_color">£12.50</p>
</article>
"""

HTML_2 = """
<article class="product_pod">
    <h3><a title="Test Book" href="test-book_1/index.html">Test...</a></h3>
    <p class="price_color">£12.50</p>
</article>
<article class="product_pod">
    <h3><a title="Test Book 2" href="test-book_2/index.html">Test 2...</a></h3>
    <p class="price_color">£17.30</p>
</article>
"""

def test_parse_books_returns_book_with_clean_price():
    soup = BeautifulSoup(HTML, "html.parser")
    books = parse_books(soup, PAGE_URL)
    assert len(books) == 1
    assert books[0].title == "Test Book"
    assert books[0].price == 12.5


def test_parse_books_returns_2_books_with_clean_price():
    soup_2 = BeautifulSoup(HTML_2, "html.parser")
    books_2 = parse_books(soup_2, PAGE_URL)
    assert len(books_2) == 2
    assert books_2[0].title == "Test Book"
    assert books_2[1].title == "Test Book 2"
    assert books_2[0].price == 12.5
    assert books_2[1].price == 17.3


def test_parse_books_returns_empty_list_when_no_books_on_page():
    soup = BeautifulSoup("<html><body><p>Nothing here</p></body></html>", "html.parser")
    assert parse_books(soup, PAGE_URL) == []


CATEGORIES_HTML = """
<div class="side_categories">
  <ul class="nav nav-list">
    <li>
      <a href="category/books_1/index.html">Books</a>
      <ul>
        <li><a href="category/books/travel_2/index.html">
            Travel
        </a></li>
        <li><a href="category/books/mystery_3/index.html">Mystery</a></li>
      </ul>
    </li>
  </ul>
</div>
"""


def test_parse_categories_skips_root_books_link():
    soup = BeautifulSoup(CATEGORIES_HTML, "html.parser")
    categories = parse_categories(soup, PAGE_URL)
    assert len(categories) == 2


def test_categories_names():
    soup = BeautifulSoup(CATEGORIES_HTML, "html.parser")
    categories = parse_categories(soup, PAGE_URL)
    assert [c["name"] for c in categories] == ["Travel", "Mystery"]


def test_categories_href():
    soup = BeautifulSoup(CATEGORIES_HTML, "html.parser")
    categories = parse_categories(soup, PAGE_URL)
    assert [c["url"] for c in categories] == [
        "https://books.toscrape.com/catalogue/category/books/travel_2/index.html",
        "https://books.toscrape.com/catalogue/category/books/mystery_3/index.html",
    ]


def test_parse_categories_returns_empty_list_when_no_categories_block():
    assert parse_categories(BeautifulSoup("<html></html>", "html.parser"), PAGE_URL) == []


def test_parse_books_assigns_category():
    soup = BeautifulSoup(HTML, "html.parser")
    books = parse_books(soup, PAGE_URL, category="Travel")
    assert books[0].category == "Travel"


def test_parse_books_category_is_none_by_default():
    soup = BeautifulSoup(HTML, "html.parser")
    books = parse_books(soup, PAGE_URL)
    assert books[0].category is None


CURRENT_URL = 'https://books.toscrape.com/catalogue/category/books/travel_2/index.html'

def test_find_next_page_returns_full_url():
    html = '<li class="next"><a href="page-2.html">next</a></li>'
    soup = BeautifulSoup(html, "html.parser")
    result = find_next_page(soup, CURRENT_URL)
    assert result == 'https://books.toscrape.com/catalogue/category/books/travel_2/page-2.html'


def test_find_next_page_returns_none_when_no_next_link():
    soup = BeautifulSoup("<html><body><p>Last page</p></body></html>", "html.parser")
    assert find_next_page(soup, CURRENT_URL) is None


def test_parse_books_builds_full_url():
    soup = BeautifulSoup(HTML, "html.parser")
    books = parse_books(soup, PAGE_URL)
    assert books[0].url == "https://books.toscrape.com/catalogue/test-book_1/index.html"


CATEGORY_HTML = """
<article class="product_pod">
    <h3><a title="Test Book" href="../../../test-book_1/index.html">Test...</a></h3>
    <p class="price_color">£12.50</p>
</article>
"""


def test_book_url_is_the_same_from_catalog_and_category_page():
    catalog_book = parse_books(BeautifulSoup(HTML, "html.parser"), PAGE_URL)[0]
    category_book = parse_books(BeautifulSoup(CATEGORY_HTML, "html.parser"), CURRENT_URL)[0]
    assert catalog_book.url == category_book.url