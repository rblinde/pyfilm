import sys

from cli import parse_date
from constants import SAVE_DIR, SAVE_FILE
from file import append_to_file, read_all, remove_line_from_file


def list_movies(page: int, size: int) -> None:
    """
    Displays `size` entries on page `page`.
    """
    page = max(1, page)
    size = min(max(10, size), 20)

    data = read_all(SAVE_DIR, SAVE_FILE)
    start = (page - 1) * size
    end = start + size
    items = data[start:end]

    if len(items) == 0:
        if page == 1:
            print("No movies yet, start adding them!")
        else:
            print(f"No movies found for page {page} with size {size}.")
        return

    for index, row in enumerate(items):
        print(f"[{start + index + 1}] {row['movie']} - {row['date']}")
    print(f"Showing {len(items)}/{len(data)} movies.")


def count_movies() -> None:
    """
    Shows the number of entries stored in the collection.
    """
    data = read_all(SAVE_DIR, SAVE_FILE)
    print(len(data))


def add_movie(title: str, date_str: str | None) -> None:
    """
    Adds a movie to the collection if fields are valid
    """
    if not title:
        print("error: title is required")
        sys.exit(1)

    date = parse_date(date_str)
    line = f"{date.date()},{title}"
    append_to_file(SAVE_DIR, SAVE_FILE, line)
    print(f'Movie "{title}" added to the collection!')


def remove_movie(index: int) -> None:
    """
    Removes a movie from the collection if `index` can be found.
    """
    data = read_all(SAVE_DIR, SAVE_FILE)
    if index < 1 or index > len(data):
        print("error: invalid index")
        sys.exit(1)

    to_remove = data[index - 1]
    remove_line_from_file(SAVE_DIR, SAVE_FILE, index)  # skip header
    print(f'Movie "{to_remove["movie"]}" removed from the collection!')
