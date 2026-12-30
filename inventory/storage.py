
from inventory.data import BOOKS
from inventory.errors import InventoryError

import json


def save_books(books: list[dict], path: str = "books.json") -> None:
    """Save books to a JSON file."""

    with open(path, "w", encoding="utf-8") as file:
        json.dump(books, file, indent=4)

    print("Books saved successfully!")


def load_books(path: str = "books.json") -> list[dict]:
    """Load books from a JSON file."""

    try:
        with open(path, "r", encoding="utf-8") as file:
            books = json.load(file)

    except FileNotFoundError:
        print("File not found. Loading starter books.")
        return BOOKS.copy()

    except json.JSONDecodeError as e:
        raise InventoryError("books.json is corrupted") from e

    else:
        print("Books loaded successfully!")
        return books

    finally:
        print("Storage operation finished")
