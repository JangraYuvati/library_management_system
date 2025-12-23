import csv
import os

# Add new books, issue a book return a book show available books
if not os.path.exists('library_books.csv'):
    with open('library_books.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Book Name'])


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book_name):
        self.books.append(book_name)
        print("Book named '{}' added to the library.".format(book_name))

    def issue_book(self, book_name):
        if book_name in self.books:
            self.books.remove(book_name)
            print("Book named '{}' has been issued.".format(book_name))
        else:
            print("Book named '{}' is not available in the library.".format(book_name))

    def return_book(self, book_name):
        self.books.append(book_name)
        print("Book named '{}' has been returned to the library.".format(book_name))

    def show_available_books(self):
        if self.books:
            print("Available books in the library:")
            for book in self.books:
                print("- " + book)
        else:
            print("No books are currently available in the library.")


if __name__ == "__main__":
    library = Library()
    library.add_book(input("Enter the name of the book to add: "))
    library.return_book(input("Enter the name of the book to return: "))
    library.issue_book(input("Enter the name of the book to issue: "))
    library.show_available_books()
    with open('library_books.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        for book in library.books:
            writer.writerow([book])
