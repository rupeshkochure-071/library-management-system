
# Library Management System

#### Video Demo: [ADD YOUR YOUTUBE VIDEO LINK HERE]
https://youtu.be/0HZw1j1aRAc

#### Description:

Library Management System is a Python-based application
that helps manage books in a library.

This project allows users to add, view, search, issue,
return, and delete books.

### Features

1. Add Book: Add new books with ID, title, and author.
2. View Books: Display all available library books.
3. Search Book: Find books using ID or title.
4. Issue Book: Issue books to students.
5. Return Book: Return previously issued books.
6. Delete Book: Remove books from the library.
7. Data Storage: Save book records permanently using CSV.
### Design Details

The project is designed as a menu-driven application. When the program starts, it loads the saved book records from the CSV file and displays a menu with different options.

The `add_book()` function allows users to enter a book ID, book title, and author name. It checks that the information is not empty and prevents duplicate book IDs.

The `view_books()` function displays all books stored in the library, including their ID, title, author, and availability status.

The `search_book()` function allows users to search for a book using its ID or title. The search is case-insensitive.

The `issue_book()` function allows users to issue an available book to a student. It also stores the student's name and prevents an already issued book from being issued again.

The `return_book()` function changes the book's status back to available and clears the student's name.

The `delete_book()` function removes a book from the library. It does not allow users to delete a book that is currently issued.

The project uses a CSV file to store book information permanently. The `load_books()` function reads records from the file, while the `save_books()` function updates the file whenever changes are made.

I used separate functions for different operations to make the code easier to understand, maintain, and test.

### Files

- project.py: Main Python application.
- test_project.py: Automated tests using pytest.
- books.csv: Stores library book records.
- requirements.txt: Project dependencies.

### Technologies Used

- Python 3
- CSV
- Pytest

### How to Run

1. Install Python.
2. Install pytest using:

   python -m pip install -r requirements.txt

3. Run the application:

   python project.py

4. Run tests:

   python -m pytest -v

### Purpose

The purpose of this project is to demonstrate
Python programming concepts such as functions,
loops, dictionaries, lists, file handling,
CSV operations, and automated testing.
