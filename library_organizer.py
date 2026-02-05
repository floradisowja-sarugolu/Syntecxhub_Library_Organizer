import json
import os


# -------------------------
# Book Class
# -------------------------
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = False

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "issued": self.issued
        }

    @staticmethod
    def from_dict(data):
        book = Book(data["book_id"], data["title"], data["author"])
        book.issued = data["issued"]
        return book


# -------------------------
# Library Class
# -------------------------
class Library:
    FILE_NAME = "library_data.json"

    def __init__(self):
        self.books = {}
        self.load_data()

    # Add Book
    def add_book(self, book_id, title, author):
        if book_id in self.books:
            print("Book ID already exists!")
            return

        self.books[book_id] = Book(book_id, title, author)
        print("Book added successfully!")
        self.save_data()

    # Search by Title
    def search_by_title(self, title):
        found = [b for b in self.books.values() if title.lower() in b.title.lower()]
        return found

    # Search by Author
    def search_by_author(self, author):
        found = [b for b in self.books.values() if author.lower() in b.author.lower()]
        return found

    # Issue Book
    def issue_book(self, book_id):
        book = self.books.get(book_id)
        if not book:
            print("Book not found!")
        elif book.issued:
            print("Book already issued!")
        else:
            book.issued = True
            print("Book issued successfully!")
            self.save_data()

    # Return Book
    def return_book(self, book_id):
        book = self.books.get(book_id)
        if not book:
            print("Book not found!")
        elif not book.issued:
            print("Book already available!")
        else:
            book.issued = False
            print("Book returned successfully!")
            self.save_data()

    # Report
    def report(self):
        total = len(self.books)
        issued = sum(1 for b in self.books.values() if b.issued)
        available = total - issued

        print("\n--- Library Report ---")
        print("Total Books:", total)
        print("Issued:", issued)
        print("Available:", available)

    # Save to JSON
    def save_data(self):
        with open(self.FILE_NAME, "w") as f:
            json.dump([b.to_dict() for b in self.books.values()], f, indent=4)

    # Load from JSON
    def load_data(self):
        if not os.path.exists(self.FILE_NAME):
            return

        with open(self.FILE_NAME, "r") as f:
            data = json.load(f)
            for item in data:
                book = Book.from_dict(item)
                self.books[book.book_id] = book


# -------------------------
# Menu (User Interface)
# -------------------------
def main():
    library = Library()

    while True:
        print("\n==== Library Menu ====")
        print("1. Add Book")
        print("2. Search by Title")
        print("3. Search by Author")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Report")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            bid = input("Book ID: ")
            title = input("Title: ")
            author = input("Author: ")
            library.add_book(bid, title, author)

        elif choice == "2":
            title = input("Enter title: ")
            books = library.search_by_title(title)
            for b in books:
                print(b.book_id, b.title, b.author, "Issued" if b.issued else "Available")

        elif choice == "3":
            author = input("Enter author: ")
            books = library.search_by_author(author)
            for b in books:
                print(b.book_id, b.title, b.author, "Issued" if b.issued else "Available")

        elif choice == "4":
            library.issue_book(input("Book ID: "))

        elif choice == "5":
            library.return_book(input("Book ID: "))

        elif choice == "6":
            library.report()

        elif choice == "7":
            print("Goodbye 👋")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
