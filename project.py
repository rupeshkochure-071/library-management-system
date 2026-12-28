
import csv
import os

FILE_NAME = "books.csv"

books = []


def load_books():
    """Load books from the CSV file."""
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        return [
            {
                "id": row["id"],
                "title": row["title"],
                "author": row["author"],
                "issued": row["issued"] == "True",
                "student": row["student"]
            }
            for row in reader
        ]


def save_books():
    """Save books to the CSV file."""
    fields = ["id", "title", "author", "issued", "student"]

    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(books)


def add_book():
    """Add a new book to the library."""
    print("\n===== ADD BOOK =====")

    book_id = input("Enter Book ID: ").strip()

    if not book_id:
        print("Book ID cannot be empty!")
        return

    for book in books:
        if book["id"] == book_id:
            print("Book ID already exists!")
            return

    title = input("Enter Book Name: ").strip()
    author = input("Enter Author Name: ").strip()

    if not title or not author:
        print("Book name and author cannot be empty!")
        return

    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "issued": False,
        "student": ""
    }

    books.append(book)
    save_books()

    print("Book added successfully!")


def view_books():
    """Display all books."""
    print("\n===== ALL BOOKS =====")

    if not books:
        print("No books available.")
        return

    for book in books:
        print("------------------------")
        print("Book ID:", book["id"])
        print("Book Name:", book["title"])
        print("Author:", book["author"])
        print("Status:", "Issued" if book["issued"] else "Available")


def search_book():
    """Search a book by ID or title."""
    search = input("Enter Book ID or Book Name: ").strip().lower()

    for book in books:
        if (book["id"].lower() == search
                or book["title"].lower() == search):

            print("\nBook Found!")
            print("Book ID:", book["id"])
            print("Book Name:", book["title"])
            print("Author:", book["author"])
            print("Status:", "Issued" if book["issued"] else "Available")
            return

    print("Book not found!")


def issue_book():
    """Issue a book to a student."""
    book_id = input("Enter Book ID to issue: ").strip()

    for book in books:
        if book["id"] == book_id:

            if book["issued"]:
                print("Book is already issued!")
                return

            student = input("Enter Student Name: ").strip()

            if not student:
                print("Student name cannot be empty!")
                return

            book["issued"] = True
            book["student"] = student

            save_books()
            print("Book issued successfully!")
            return

    print("Book not found!")


def return_book():
    """Return an issued book."""
    book_id = input("Enter Book ID to return: ").strip()

    for book in books:
        if book["id"] == book_id:

            if not book["issued"]:
                print("This book is not issued!")
                return

            book["issued"] = False
            book["student"] = ""

            save_books()
            print("Book returned successfully!")
            return

    print("Book not found!")


def delete_book():
    """Delete a book from the library."""
    book_id = input("Enter Book ID to delete: ").strip()

    for book in books:
        if book["id"] == book_id:

            if book["issued"]:
                print("Return the book before deleting it!")
                return

            books.remove(book)
            save_books()

            print("Book deleted successfully!")
            return

    print("Book not found!")


def main():
    """Run the library management system."""
    books.extend(load_books())

    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Delete Book")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            issue_book()

        elif choice == "5":
            return_book()

        elif choice == "6":
            delete_book()

        elif choice == "7":
            print("Thank you for using Library Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
