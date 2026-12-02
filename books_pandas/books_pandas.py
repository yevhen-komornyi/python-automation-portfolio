import time

from bs4 import BeautifulSoup
import pandas as pd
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

if not all_rows:
    print("No data collected")
    exit()

df = pd.DataFrame(all_rows)

df['price'] = df['price'].str.replace('£', '', regex=False).astype(float)
df['price_range'] = pd.cut(
    df['price'],
    bins=[0, 20, 40, float('inf')],
    labels=['Under £20', '£20–£40', '£40 and above'],
    right=False,
)

df_summary = (
    df.groupby('price_range', observed=True)['price']
    .agg(books='count', average_price='mean')
    .round(2)
    .reset_index()
)

print(f"Number of books {len(df)}")
print(f"The average price of a book is around {df['price'].mean():.2f}")
print(f"The minimal price of a book is {df['price'].min():.2f}")
print(f"The maximum price of a book is {df['price'].max():.2f}")
print(f"The 5 most expensive books:\n{df.sort_values('price', ascending=False).head(5)}")

cheap_books = df[df['price'] < 20]
print(f"Books cheaper than £20: {len(cheap_books)}")

with pd.ExcelWriter('books_report.xlsx', engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name='Books', index=False)
    df_summary.to_excel(writer, sheet_name='Summary', index=False)

print("Report saved to books_report.xlsx")
print(df_summary)
print(f"Total books in summary: {df_summary['books'].sum()}")