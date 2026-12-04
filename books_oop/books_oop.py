import time

from bs4 import BeautifulSoup
import sqlite3
import requests

class Book:
    def __init__(self, title, price):
        self.title = title
        self.price = price

    def __str__(self):
        return f'{self.title} (£{self.price:.2f})'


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


all_books = []
for page in range(1, 4):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    soup = BeautifulSoup(fetch_url(url).text, "html.parser")
    books = parse_books(soup)
    if not books:
        print(f"Page {page}: no books found, skipping")
        continue

    all_books.extend(books)
    print(f"Page {page}: {len(books)} books")
    time.sleep(1)

if not all_books:
    print("No data collected")
    exit()

books_data = [(book.title, book.price) for book in all_books]

print("Top 5 books:")
top_5 = sorted(all_books, key=lambda b: b.price, reverse=True)[:5]
for book in top_5:
    print(book)

conn = sqlite3.connect('books.db')
try:
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)

    cur.execute('DELETE FROM books')
    cur.executemany(
        "INSERT INTO books (title, price) VALUES (?, ?)",
        books_data,
    )

    conn.commit()

    print("Books with prices are added to books.db")

    cur.execute("SELECT COUNT(*) FROM books")
    print(f'Number of books - {cur.fetchone()[0]}')

    cur.execute("SELECT AVG(price) FROM books")
    avg_price = cur.fetchone()[0] or 0
    print(f'Average price - {avg_price:.2f}')

    cur.execute("SELECT title, price FROM books ORDER BY price DESC LIMIT 5")
    print('5 most expensive books:')
    for title, price in cur.fetchall():
        print(f'  £{price:.2f}  {title}')

    cur.execute("SELECT title, price FROM books WHERE price < 20 ORDER BY price")
    print('Price less than £20:')
    for title, price in cur.fetchall():
        print(f"  {title} £{price:.2f}")

finally:
    conn.close()