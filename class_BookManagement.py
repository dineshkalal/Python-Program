class BookManagement:

    def __init__(self):
        self.books = []

    # Add a new book
    def add_book(self):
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

        self.books.append(book)
        print("Book added successfully!")

    # Display all books
    def display_books(self):
        if len(self.books) == 0:
            print("No books available.")
        else:
            for book in self.books:
                print("Book ID:", book["id"])
                print("Book Name:", book["name"])
                print("Author:", book["author"])
                print("Price:", book["price"])
                print("------------------------")

    # Search a book
    def search_book(self):
        bid = int(input("Enter Book ID to search: "))

        for book in self.books:
            if book["id"] == bid:
                print("Book Found!")
                print("Book ID:", book["id"])
                print("Book Name:", book["name"])
                print("Author:", book["author"])
                print("Price:", book["price"])
                return

        print("Book not found!")

    # Update a book
    def update_book(self):
        bid = int(input("Enter Book ID to update: "))

        for book in self.books:
            if book["id"] == bid:
                book["name"] = input("Enter New Book Name: ")
                book["author"] = input("Enter New Author Name: ")
                book["price"] = float(input("Enter New Price: "))

                print("Book updated successfully!")
                return

        print("Book not found!")

    # Delete a book
    def delete_book(self):
        bid = int(input("Enter Book ID to delete: "))

        for book in self.books:
            if book["id"] == bid:
                self.books.remove(book)
                print("Book deleted successfully!")
                return

        print("Book not found!")


# Create an object of BookManagement class
obj = BookManagement()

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
        obj.add_book()

    elif choice == "2":
        obj.display_books()

    elif choice == "3":
        obj.search_book()

    elif choice == "4":
        obj.update_book()

    elif choice == "5":
        obj.delete_book()

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")