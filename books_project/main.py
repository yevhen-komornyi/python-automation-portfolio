import time

from repository import BookRepository
from scraper import parse_books, get_soup

all_books = []
for page in range(1, 4):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    soup = get_soup(url)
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

repo = BookRepository()
repo.replace_all(all_books)

print(f'Number of books - {repo.count()}')
print(f'Average book price - {repo.average_price():.2f}')
print('5 most expensive books:')
for book in repo.top_expensive():
    print(f'{book}')
print('Books cheaper than £20:')
for book in repo.cheaper_than(20):
    print(f'{book}')