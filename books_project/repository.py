import sqlite3
from models import Book

class BookRepository:
    def __init__(self, db_path="books.db"):
        self.db_path = db_path
        self._create_table()

    def _create_table(self):
        conn = sqlite3.connect(self.db_path)
        try:
            cur = conn.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL UNIQUE,
                    price REAL NOT NULL
                )
            """)
            conn.commit()
        finally:
            conn.close()

    def save_books(self, books):
        conn = sqlite3.connect(self.db_path)
        try:
            cur = conn.cursor()
            rows = [(book.title, book.price) for book in books]
            cur.executemany(
                "INSERT INTO books (title, price) VALUES (?, ?) ON CONFLICT (title) DO UPDATE SET price = excluded.price",
                rows
            )
            conn.commit()
        finally:
            conn.close()

    def count(self):
        conn = sqlite3.connect(self.db_path)
        try:
            cur = conn.cursor()
            cur.execute("SELECT COUNT(*) FROM books")
            return cur.fetchone()[0]
        finally:
            conn.close()

    def average_price(self):
        conn = sqlite3.connect(self.db_path)
        try:
            cur = conn.cursor()
            cur.execute("SELECT AVG(price) FROM books")
            return cur.fetchone()[0] or 0
        finally:
            conn.close()

    def top_expensive(self, n=5):
        conn = sqlite3.connect(self.db_path)
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT title, price FROM books ORDER BY price DESC LIMIT ?",
                (n,),
            )
            return [Book(title, price) for title, price in cur.fetchall()]
        finally:
            conn.close()

    def cheaper_than(self, limit):
        conn = sqlite3.connect(self.db_path)
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT title, price FROM books WHERE price < ? ORDER BY price",
                (limit,),
            )
            return [Book(title, price) for title, price in cur.fetchall()]
        finally:
            conn.close()
        