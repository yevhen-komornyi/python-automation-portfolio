class Book:
    def __init__(self, title, price):
        self.title = title
        self.price = price

    def __str__(self):
        return f'{self.title} (£{self.price:.2f})'

    def __repr__(self):
        return f"Book(title={self.title!r}, price={self.price})"