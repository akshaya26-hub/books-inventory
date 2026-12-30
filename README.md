# Books Inventory Manager

## Project Description
Books Inventory Manager is a Python-based command-line application used to manage book records. It supports adding, searching, updating inventory through JSON storage, calculating price statistics, and grouping books by genre.

## Technologies Used
- Python 3.11
- uv – Python project and dependency management
- JSON – Data storage
- Tabulate – Formatted table output
- MyPy – Static type checking

## Project Structure

```text
books-inventory/
│
├── inventory/
│   ├── __init__.py
│   ├── data.py
│   ├── errors.py
│   ├── services.py
│   └── storage.py
│
├── main.py
├── books.json
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## Features
1. List books with formatted tables.
2. Get book details using book ID.
3. Search books by title.
4. Add new books.
5. Calculate minimum, maximum and average prices.
6. Group books by genre.
7. Save book records to a JSON file.
8. Custom exception handling and input validation.

## Installation and Setup

1. Install Python 3.11 or later.
2. Install uv.
3. Clone or download this project.
4. Open the project directory in the terminal.
5. Install dependencies:

```bash
uv sync
```

## Running the Application

```bash
uv run python main.py
```

## Type Checking

Run MyPy to check the type annotations:

```bash
uv run mypy .
```

Result:

```text
Success: no issues found in 8 source files
```

## Data Storage
Book records are stored in `books.json`. The application supports saving and loading book records using Python's JSON module.

## Author
Akshaya Durga