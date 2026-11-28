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

## Features

- Reading and writing CSV files (`csv` module)
- HTTP requests with timeouts and error handling (`requests`)
- Working with JSON and nested data structures
- Clean, reusable functions
- Web scraping with BeautifulSoup

## Requirements

- Python 3.10+

```bash
pip install -r requirements.txt
```

## Usage

```bash
cd 03_posts_report
python posts_report.py
```

The report will be saved as `posts_report.csv` in the same folder.

## Author

Yevhen Komornyi · Python automation and scripting
GitHub: https://github.com/yevhen-komornyi