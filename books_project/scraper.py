from bs4 import BeautifulSoup
import requests

from urllib.parse import urljoin

from models import Book

def fetch_url(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        response.encoding = "utf-8"
    except requests.RequestException as e:
        print(f"Request failed: {e}")
        exit()

    return response


def parse_books(soup, category = None):
    books = []
    for article in soup.find_all("article", class_="product_pod"):
        title = article.h3.a["title"]
        price_text = article.find("p", class_="price_color").text
        price = float(price_text.replace('£', '').strip())
        books.append(Book(title, price, category))
    return books


def get_soup(url):
    return BeautifulSoup(fetch_url(url).text, "html.parser")


def parse_categories(soup, page_url):
    category_links = soup.select("div.side_categories ul ul a[href]")
    categories = []
    for link in category_links:
        categories.append({
            "name": link.get_text(strip=True),
            "url": urljoin(page_url, link["href"].strip()),
        })
    return categories