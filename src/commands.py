from cli import parse_date
from constants import SAVE_DIR, SAVE_FILE
from file import append_to_file, read_all, remove_line_from_file


def list_movies(page: int, size: int) -> str:
    """
    Displays `size` entries on page `page`.
    """
    page = max(1, page)
    size = max(min(20, size), 1)

    data = read_all(SAVE_DIR, SAVE_FILE)
    start = (page - 1) * size
    end = start + size
    items = data[start:end]

    if len(items) == 0:
        if page == 1:
            return "No movies yet, start adding them!"
        else:
            return f"No movies found for page {page} with size {size}."

    out = []

    for index, row in enumerate(items):
        out.append(f"[{start + index + 1}] {row['movie']} - {row['date']}")
    out.append(f"Showing {len(items)}/{len(data)} movies.")
    return "\n".join(out)


def count_movies() -> int:
    """
    Shows the number of entries stored in the collection.
    """
    data = read_all(SAVE_DIR, SAVE_FILE)
    return len(data)


def add_movie(title: str, date_str: str | None) -> str:
    """
    Adds a movie to the collection if fields are valid
    """
    if not title:
        return "error: title is required"

    date = parse_date(date_str)
    line = f"{date.date()},{title}"
    append_to_file(SAVE_DIR, SAVE_FILE, line)
    return f'Movie "{title}" added to the collection!'


def remove_movie(index: int) -> str:
    """
    Removes a movie from the collection if `index` can be found.
    """
    data = read_all(SAVE_DIR, SAVE_FILE)
    if index < 1 or index > len(data):
        return "error: invalid index"

    to_remove = data[index - 1]
    remove_line_from_file(SAVE_DIR, SAVE_FILE, index)  # skip header
    return f'Movie "{to_remove["movie"]}" removed from the collection!'
