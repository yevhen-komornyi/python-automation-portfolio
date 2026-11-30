import time

from bs4 import BeautifulSoup
from openpyxl import Workbook
from openpyxl.styles import Font
import requests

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
    rows = []
    for book in soup.find_all("article", class_="product_pod"):
        rows.append({
            "title": book.h3.a["title"],
            "price": book.find("p", class_="price_color").text,
        })
    return rows

def save_to_excel(rows):
    wb = Workbook()
    ws = wb.active
    ws.title = "Books"

    ws.append(['Title', 'Price'])
    for cell in ws[1]:
        cell.font = Font(bold=True)
    
    for row in rows:
        price = float(row['price'].lstrip('£'))
        ws.append([row['title'], price])

    for cell in ws["B"][1:]:
        cell.number_format = '£#,##0.00'

    ws.column_dimensions["A"].width = 60
    wb.save("books.xlsx")
    print(f"Saved {len(rows)} books to books.xlsx")


all_rows = []
for page in range(1, 4):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    soup = BeautifulSoup(fetch_url(url).text, "html.parser")
    rows = parse_books(soup)
    if not rows:
        print(f"Page {page}: no books found, skipping")
        continue

    all_rows.extend(rows)
    print(f"Page {page}: {len(rows)} books")
    time.sleep(1)

save_to_excel(all_rows)