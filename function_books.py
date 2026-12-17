books = []

# Function to add a book
def add_book():
    bid = int(input("Enter Book ID: "))
    name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")
    price = float(input("Enter Book Price: "))

    book = {
        "id": bid,
        "name": name,
        "author": author,
        "price": price
    }

    books.append(book)
    print("Book added successfully!")


# Function to display all books
def display_books():
    if len(books) == 0:
        print("No books available.")
    else:
        for book in books:
            print("Book ID:", book["id"])
            print("Book Name:", book["name"])
            print("Author:", book["author"])
            print("Price:", book["price"])
            print("------------------------")


# Function to search a book
def search_book():
    bid = int(input("Enter Book ID to search: "))

    for book in books:
        if book["id"] == bid:
            print("Book Found!")
            print("Book ID:", book["id"])
            print("Book Name:", book["name"])
            print("Author:", book["author"])
            print("Price:", book["price"])
            return

    print("Book not found!")


# Function to update a book
def update_book():
    bid = int(input("Enter Book ID to update: "))

    for book in books:
        if book["id"] == bid:
            book["name"] = input("Enter New Book Name: ")
            book["author"] = input("Enter New Author Name: ")
            book["price"] = float(input("Enter New Price: "))

            print("Book updated successfully!")
            return

    print("Book not found!")


# Function to delete a book
def delete_book():
    bid = int(input("Enter Book ID to delete: "))

    for book in books:
        if book["id"] == bid:
            books.remove(book)
            print("Book deleted successfully!")
            return

    print("Book not found!")


# Main Menu
while True:
    print("\n===== BOOK MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Display All Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        display_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        update_book()

    elif choice == "5":
        delete_book()

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")