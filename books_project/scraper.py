from bs4 import BeautifulSoup
import requests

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


def parse_books(soup):
    books = []
    for article in soup.find_all("article", class_="product_pod"):
        title = article.h3.a["title"]
        price_text = article.find("p", class_="price_color").text
        price = float(price_text.replace('£', '').strip())
        books.append(Book(title, price))
    return books

def get_soup(url):
    return BeautifulSoup(fetch_url(url).text, "html.parser")