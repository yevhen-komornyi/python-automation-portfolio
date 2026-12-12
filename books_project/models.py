# class Book:
#     def __init__(self, title, price):
#         self.title = title
#         self.price = price


#     def __str__(self):
#         return f'{self.title} (£{self.price:.2f})'


#     def __repr__(self):
#         return f"Book(title={self.title!r}, price={self.price})"


#     def __eq__(self, other):
#         if not isinstance(other, Book):
#             return NotImplemented
#         return self.title == other.title and self.price == other.price

from dataclasses import dataclass


@dataclass
class Book:
    title: str
    price: float
    url: str
    category: str | None = None

    def __str__(self):
        return f"{self.title} (£{self.price:.2f})"