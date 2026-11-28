import csv

import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"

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

soup = BeautifulSoup(fetch_url(URL).text, "html.parser")
rows = parse_books(soup)

if not rows:
    print("No books found on the page")
    exit()

save_to_file(rows)
