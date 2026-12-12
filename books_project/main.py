import time

from repository import BookRepository
from scraper import get_soup, parse_categories, scrape_category

MAIN_URL = "https://books.toscrape.com/index.html"


def collect_books():
    categories = parse_categories(get_soup(MAIN_URL), MAIN_URL)
    all_books = []
    for category in categories:
        books = scrape_category(category["name"], category["url"])
        print(f"{category['name']}: {len(books)} books")
        all_books.extend(books)
        time.sleep(1)
    return all_books


def main():
    all_books = collect_books()
    if not all_books:
        print("No data collected")
        return

    repo = BookRepository()
    print(f"Collected {len(all_books)} books, saving...")
    repo.save_books(all_books)

    print(f"Number of books - {repo.count()}")
    print(f"Average book price - {repo.average_price():.2f}")
    print("Books per category:")
    for name, count, avg_price in repo.books_per_category():
        print(f"  {name} | {count} | £{avg_price:.2f}")


if __name__ == "__main__":
    main()