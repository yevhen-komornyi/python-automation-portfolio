import time

from repository import BookRepository
from scraper import get_soup, parse_categories, scrape_category


main_url = "https://books.toscrape.com/index.html"
categories = parse_categories(get_soup(main_url), main_url)

all_books = []
for category in categories:
    books = scrape_category(category["name"], category["url"])
    print(f"{category['name']}: {len(books)} books")
    all_books.extend(books)
    time.sleep(1)

if not all_books:
    print("No data collected")
    exit()

repo = BookRepository()
print(f"Collected before saving: {len(all_books)}")
repo.save_books(all_books)

print(f'Number of books - {repo.count()}')
print(f'Average book price - {repo.average_price():.2f}')
print("Books per category:")
for name, count, avg_price in repo.books_per_category():
    print(f"  {name} | {count} | £{avg_price:.2f}")