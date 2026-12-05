from bs4 import BeautifulSoup

from scraper import parse_books

HTML = """
<article class="product_pod">
    <h3><a title="Test Book" href="#">Test...</a></h3>
    <p class="price_color">£12.50</p>
</article>
"""

HTML_2 = """
<article class="product_pod">
    <h3><a title="Test Book" href="#">Test...</a></h3>
    <p class="price_color">£12.50</p>
</article>
<article class="product_pod">
    <h3><a title="Test Book 2" href="#">Test 2...</a></h3>
    <p class="price_color">£17.30</p>
</article>
"""

def test_parse_books_returns_book_with_clean_price():
    soup = BeautifulSoup(HTML, "html.parser")
    books = parse_books(soup)
    assert len(books) == 1
    assert books[0].title == "Test Book"
    assert books[0].price == 12.5


def test_parse_books_returns_2_books_with_clean_price():
    soup_2 = BeautifulSoup(HTML_2, "html.parser")
    books_2 = parse_books(soup_2)
    assert len(books_2) == 2
    assert books_2[0].title == "Test Book"
    assert books_2[1].title == "Test Book 2"
    assert books_2[0].price == 12.5
    assert books_2[1].price == 17.3


def test_parse_books_returns_empty_list_when_no_books_on_page():
    soup = BeautifulSoup("<html><body><p>Nothing here</p></body></html>", "html.parser")
    assert parse_books(soup) == []