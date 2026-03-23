class Book:
    def __init__(self, name):
        self.name = name

    def __del__(self):
        print(self.name, "removed")

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book):
        self.books.remove(book)

    def show_books(self):
        for book in self.books:
            print(book.name)    