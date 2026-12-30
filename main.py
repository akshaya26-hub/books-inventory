
from inventory.storage import load_books, save_books
from inventory.services import (
    list_books,
    get_book,
    search_books,
    add_book,
    price_stats,
    group_by_genre
)
from inventory.errors import (
    InventoryError,
    BookNotFoundError,
    DuplicateBookError,
    InvalidPriceError
)
from tabulate import tabulate


# Option 1: List books
def show_books(books):
    result = list_books(books)

    if not result:
        print("No books found.")
        return

    table = [
        [book["id"], book["title"], book["author"]]
        for book in result
    ]

    print(tabulate(table, headers=["ID", "Title", "Author"], tablefmt="grid"))


# Option 2: Get book by ID
def show_book_by_id(books):
    try:
        book_id = int(input("Enter book ID: "))
        book = get_book(books, book_id)

        print("\nBook Details:")
        print(tabulate(
            [[key, value] for key, value in book.items()],
            headers=["Field", "Value"],
            tablefmt="grid"
        ))

    except ValueError:
        print("Please enter a valid number.")

    except BookNotFoundError as e:
        print("Error:", e)


# Option 3: Search books
def search_book_by_title(books):
    try:
        query = input("Enter book title to search: ")
        results = search_books(books, query)

        if not results:
            print("No matching books found.")
            return

        table = [
            [book["id"], book["title"], book["author"],
             book["genre"], book["price"]]
            for book in results
        ]

        print(tabulate(
            table,
            headers=["ID", "Title", "Author", "Genre", "Price"],
            tablefmt="grid"
        ))

    except ValueError as e:
        print("Error:", e)


# Option 4: Add a book
def add_new_book(books):
    try:
        print("\n========== Add New Book ==========")

        title = input("Enter book title: ")
        author = input("Enter author name: ")
        genre = input("Enter genre: ")
        price = float(input("Enter price: "))

        year_input = input("Enter publication year (optional): ")
        year = int(year_input) if year_input.strip() else None

        tags_input = input("Enter tags separated by commas: ")
        tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]

        book = add_book(
            books,
            title=title,
            author=author,
            genre=genre,
            price=price,
            year=year,
            tags=tags
        )

        print("\nBook added successfully!")
        print("Book ID:", book["id"])
        print("Book Title:", book["title"])

    except ValueError:
        print("Please enter a valid number for price or year.")

    except DuplicateBookError as e:
        print("Error:", e)

    except InvalidPriceError as e:
        print("Error:", e)


# Option 5: Price statistics
def show_price_stats(books):
    if not books:
        print("No books available.")
        return

    minimum, maximum, average = price_stats(books)

    table = [
        ["Minimum Price", f"₹{minimum:.2f}"],
        ["Maximum Price", f"₹{maximum:.2f}"],
        ["Average Price", f"₹{average:.2f}"]
    ]

    print("\n========== Price Statistics ==========")
    print(tabulate(table, headers=["Statistic", "Value"], tablefmt="grid"))


# Option 6: Group books by genre
def show_books_by_genre(books):
    groups = group_by_genre(books)

    if not groups:
        print("No books available.")
        return

    print("\n========== Books Grouped by Genre ==========")

    for genre, titles in groups.items():
        print(f"\nGenre: {genre}")

        for title in titles:
            print(" -", title)


# Main application
def main():
    books = load_books()

    try:
        while True:
            print("\n1. List books")
            print("2. Get book by ID")
            print("3. Search by title")
            print("4. Add a book")
            print("5. Price stats")
            print("6. Group by genre")
            print("7. Save to file")
            print("8. Exit")

            choice = input("Choose an option: ").strip()

            if choice == "1":
                show_books(books)
            elif choice == "2":
                show_book_by_id(books)
            elif choice == "3":
                search_book_by_title(books)
            elif choice == "4":
                add_new_book(books)
            elif choice == "5":
                show_price_stats(books)
            elif choice == "6":
                show_books_by_genre(books)
            elif choice == "7":
                save_books(books)
            elif choice == "8":
                break
            else:
                print("Invalid choice. Please choose 1 to 8.")

    except InventoryError as e:
        print("Inventory error:", e)

    except Exception as e:
        print("Something went wrong:", e)

    finally:
        print("Session ended")
if __name__ == "__main__":
    main()
