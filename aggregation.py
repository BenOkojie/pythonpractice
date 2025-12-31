#one object contains references to one or more independent objects

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    def __str__(self):
        s = f"{self.title} written by {self.author}"
        return s
class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
    def add_book(self,book):
        self.books.append(book)
        for i in self.books:
            print(i)

library = Library("sherwood forest mall library")
book1 = Book("Harry potter", "JK Rowling")
book2 = Book("Dungeon Crawler carl", "Matt Diniman")
book3 = Book("Mark of the Fool", "JR Smith")
library.add_book(book3)
library.add_book(book2)
library.add_book(book1)