from constants import SAVE_DIR, SAVE_FILE
from file import read_all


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
