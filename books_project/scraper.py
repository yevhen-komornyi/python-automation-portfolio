from bs4 import BeautifulSoup
import requests
import time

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


def parse_books(soup, page_url, category = None):
    books = []
    for article in soup.find_all("article", class_="product_pod"):
        href = article.h3.a["href"]
        title = article.h3.a["title"]
        price_text = article.find("p", class_="price_color").text
        price = float(price_text.replace('£', '').strip())
        url = urljoin(page_url, href)
        books.append(Book(title, price, url, category))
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


def find_next_page(soup, current_url):
    next_link = soup.select_one("li.next a[href]")
    if next_link is None:
        return None
    return urljoin(current_url, next_link["href"])


def scrape_category(name, url):
    books = []
    while url:
        soup = get_soup(url)
        books.extend(parse_books(soup, url, category=name))
        url = find_next_page(soup, url)
        if url:
            time.sleep(1)
    return books


# if __name__ == "__main__":
#     # travel = scrape_category(
#     #     "Travel",
#     #     "https://books.toscrape.com/catalogue/category/books/travel_2/index.html",
#     # )
#     # print(len(travel), travel[0])
#     default = scrape_category(
#         "Default",
#         "https://books.toscrape.com/catalogue/category/books/default_15/index.html",
#     )
#     print(len(default))