import csv
import time

import requests
from bs4 import BeautifulSoup

def fetch_url(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        response.encoding = "utf-8"
    except requests.RequestException as e:
        print(f"Request failed: {e}")
        exit()

    return response

def save_to_file(rows):
    with open("books.csv", mode="w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["title", "price"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} books to books.csv")

def parse_books(soup):
    rows = []
    for book in soup.find_all("article", class_="product_pod"):
        rows.append({
            "title": book.h3.a["title"],
            "price": book.find("p", class_="price_color").text,
        })
    return rows


all_rows = []

for page in range(1, 51):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    soup = BeautifulSoup(fetch_url(url).text, "html.parser")
    rows = parse_books(soup)
    if not rows:
        print(f"Page {page}: no books found, skipping")
        continue
    all_rows.extend(rows)
    print(f"Page {page}: {len(rows)} books")
    time.sleep(1)

save_to_file(all_rows)
