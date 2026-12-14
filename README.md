# Python Automation Portfolio

Small Python scripts that demonstrate data processing and automation:
working with CSV files, calling web APIs, and generating reports.

## Projects

| Folder | Description |
|--------|-------------|
| `students_report` | Reads a CSV file, calculates the average grade and saves students above average to a new CSV |
| `users_from_api` | Fetches users from a public REST API and prints their name, email and city |
| `posts_report` | Combines data from two API endpoints, counts posts per user and exports a CSV report |
| `books_scraper` | Scrapes book titles and prices from a demo bookstore website and saves them to CSV |
| `books_to_excel` | Scrapes books across several pages and exports them to a formatted Excel file |
| `books_pandas` | Scrapes 1000 books, analyzes prices with pandas and exports a multi-sheet Excel report |
| `books_sqlite` | Scrapes books, stores them in a SQLite database and queries the data with SQL |
| `books_oop` | Scrapes books into Python objects, stores them in SQLite and queries them with SQL |
| `books_project` | Modular OOP project: scrapes 1000 books by category, stores them in SQLite (foreign keys, upsert), exposes the data through a FastAPI REST API, covered by 56 pytest tests |

## Features

- Reading and writing CSV files (`csv` module)
- HTTP requests with timeouts and error handling (`requests`)
- Working with JSON and nested data structures
- Clean, reusable functions
- Web scraping with BeautifulSoup
- Excel export with formatting (`openpyxl`)
- Data analysis with pandas
- SQL queries with SQLite
- Object-oriented design (classes and methods)
- Modular code structure (models, scraper, repository)
- SQL with SQLite: foreign keys, JOIN, GROUP BY
- Multi-page scraping with category navigation
- REST API with FastAPI (path and query parameters, validation, 404 errors)
- Dependency injection with `Depends` and API tests with `TestClient`

## Requirements

- Python 3.10+

```bash
pip install -r requirements.txt
```

## Usage

Each project lives in its own folder. For example:

```bash
cd posts_report
python posts_report.py
```

Output files (CSV or Excel) are saved in the same folder.

## Books API

The `books_project` folder contains a REST API on top of the scraped data.

```bash
cd books_project
python main.py          # scrape books and fill books.db (takes a few minutes)
fastapi dev api.py      # start the API
```

Interactive documentation: http://127.0.0.1:8000/docs

| Endpoint | Description |
|----------|-------------|
| `GET /stats` | Number of books and average price |
| `GET /books/top?n=5` | The most expensive books (`n` from 1 to 50) |
| `GET /categories` | Books count and average price per category |
| `GET /categories/{name}/books` | Books of one category (404 if it does not exist) |

Run the tests:

```bash
cd books_project
pytest
```

## Author

Yevhen Komornyi · Python automation and scripting
GitHub: https://github.com/yevhen-komornyi