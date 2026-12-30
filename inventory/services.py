from inventory.errors import BookNotFoundError, DuplicateBookError, InvalidPriceError
def list_books(
    books: list[dict],
    genre: str | None = None,
    in_stock_only: bool = False,
    skip: int = 0,
    limit: int = 5
) -> list[dict]:
    """Return filtered and paginated books."""

    filtered_books = [
        book for book in books
        if genre is None or book["genre"].lower() == genre.lower()
    ]

    if in_stock_only:
        filtered_books = [
            book for book in filtered_books
            if book["in_stock"]
        ]

    return filtered_books[skip:skip + limit]

from inventory.errors import BookNotFoundError


def get_book(books: list[dict], book_id: int) -> dict:
    """Return a book matching the given ID."""

    for book in books:
        if book["id"] == book_id:
            return book

    raise BookNotFoundError(f"Book with ID {book_id} not found")

def search_books(books: list[dict], query: str) -> list[dict]:
    """Search books by title."""

    if len(query.strip()) < 2:
        raise ValueError("Search query must contain at least 2 characters")

    return [
        book for book in books
        if query.strip().lower() in book["title"].lower()
    ]


def add_book(
    books: list[dict],
    *,
    title: str,
    author: str,
    genre: str,
    price: float,
    year: int | None = None,
    tags: list[str] | None = None
) -> dict:
    """Add a new book to the inventory."""

    if price <= 0:
        raise InvalidPriceError("Price must be greater than zero")

    for book in books:
        if (
            book["title"].lower() == title.lower()
            and book["author"].lower() == author.lower()
        ):
            raise DuplicateBookError("This book already exists")

    new_id = max((book["id"] for book in books), default=0) + 1

    new_book = {
        "id": new_id,
        "title": title,
        "author": author,
        "genre": genre,
        "price": price,
        "year": year,
        "tags": tags if tags is not None else [],
        "in_stock": True,
        "discount": None
    }

    books.append(new_book)

    return new_book

def final_price(price: float, discount: float | None = None) -> float:
    """Calculate the final price after discount."""

    if price <= 0:
        raise InvalidPriceError("Price must be greater than zero")

    if discount is not None and not 0 <= discount <= 100:
        raise InvalidPriceError("Discount must be between 0 and 100")

    if discount is None:
        return price

    return price - (price * discount / 100)


def price_stats(books: list[dict]) -> tuple[float, float, float]:
    """Return minimum, maximum, and average book prices."""

    if not books:
        return (0.0, 0.0, 0.0)

    prices = [book["price"] for book in books]

    minimum = min(prices)
    maximum = max(prices)
    average = sum(prices) / len(prices)

    return (minimum, maximum, average)


def group_by_genre(books: list[dict]) -> dict[str, list[str]]:
    """Group book titles by genre."""

    groups: dict[str, list[str]] = {}

    for book in books:
        genre = book["genre"]

        if genre not in groups:
            groups[genre] = []

        groups[genre].append(book["title"])

    return groups


def unique_genres(books: list[dict]) -> list[str]:
    """Return sorted unique book genres."""

    genres = {book["genre"] for book in books}

    return sorted(genres)
