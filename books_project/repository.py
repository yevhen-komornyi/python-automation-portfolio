import sqlite3
from models import Book

class BookRepository:
    def __init__(self, db_path="books.db"):
        self.db_path = db_path
        self._create_table()

    def _connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def _create_table(self):
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS categories (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL UNIQUE
                )
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    price REAL NOT NULL,
                    category_id INTEGER,
                    url TEXT NOT NULL UNIQUE,
                    FOREIGN KEY (category_id) REFERENCES categories (id)
                )
            """)
            conn.commit()
        finally:
            conn.close()

    def save_books(self, books):
        conn = self._connect()
        try:
            cur = conn.cursor()

            for book in books:
                category_id = None
                if book.category is not None:
                    cur.execute(
                        "INSERT OR IGNORE INTO categories (name) VALUES (?)",
                        (book.category,),
                    )
                    cur.execute(
                        "SELECT id FROM categories WHERE name = ?",
                        (book.category,),
                    )
                    category_id = cur.fetchone()[0]
                
                cur.execute("""
                    INSERT INTO books (title, price, url, category_id)
                    VALUES (?, ?, ?, ?)
                    ON CONFLICT (url) DO UPDATE SET
                        title = excluded.title,
                        price = excluded.price,
                        category_id = excluded.category_id
                """,
                (book.title, book.price, book.url, category_id),
                )
            conn.commit()
        finally:
            conn.close()

    def count(self):
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("SELECT COUNT(*) FROM books")
            return cur.fetchone()[0]
        finally:
            conn.close()

    def average_price(self):
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("SELECT AVG(price) FROM books")
            return cur.fetchone()[0] or 0
        finally:
            conn.close()

    def top_expensive(self, n=5):
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("""
                SELECT books.title, books.price, books.url, categories.name
                FROM books 
                LEFT JOIN categories ON books.category_id = categories.id
                ORDER BY books.price DESC 
                LIMIT ?
            """,
            (n,),
            )
            return [Book(title, price, url, category) for title, price, url, category in cur.fetchall()]
        finally:
            conn.close()

    def cheaper_than(self, limit):
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("""
                SELECT books.title, books.price, books.url, categories.name 
                FROM books 
                LEFT JOIN categories ON books.category_id = categories.id
                WHERE books.price < ? 
                ORDER BY books.price
            """,
            (limit,),
            )
            return [Book(title, price, url, category) for title, price, url, category in cur.fetchall()]
        finally:
            conn.close()

    def books_per_category(self):
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("""
                SELECT categories.name, COUNT(*) AS book_count, AVG(books.price) AS avg_price
                FROM books 
                JOIN categories ON books.category_id = categories.id
                GROUP BY categories.name
                ORDER BY avg_price DESC, categories.name
            """
            )
            result = cur.fetchall()
            return result
        finally:
            conn.close()


    def category_exists(self, name):
        conn = self._connect()
        try:
            cur = conn.cursor()
            clean_name = name.strip().lower()
            cur.execute("""
                SELECT 1
                FROM categories
                WHERE LOWER(categories.name) = ?
                LIMIT 1
            """, 
            (clean_name,)
            )
            result = cur.fetchone()
            return result is not None
        finally:
            conn.close()

    def books_in_category(self, name):
        conn = self._connect()
        try:
            cur = conn.cursor()
            clean_name = name.strip().lower()
            cur.execute("""
                SELECT books.title, books.price, books.url, categories.name
                FROM books
                JOIN categories ON books.category_id = categories.id
                WHERE LOWER(categories.name) = ?
                ORDER BY books.price DESC, books.title
            """,
            (clean_name,)
            )
            return [Book(title, price, url, category) for title, price, url, category in cur.fetchall()]
        finally:
            conn.close()
