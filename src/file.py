import csv
from pathlib import Path


def ensure_save_file(path: str, filename: str) -> bool:
    """
    Ensures save file exists before rest of program is run.
    """
    try:
        save_dir = Path.joinpath(Path.home(), path)
        save_dir.mkdir(exist_ok=True, parents=True)
        save_file = Path.joinpath(save_dir, filename)
        if save_file.exists():
            return True

        create_save_file(save_file)
        return True
    except Exception:
        return False


def create_save_file(path: Path) -> None:
    """
    Creates csv file with header row to ease adding movies.
    """
    with open(path, "w") as file:
        file.write("date,movie\n")


def read_all(path: str, filename: str) -> list[dict[str, str]]:
    """
    Reads entire file and returns data as a `list` of `dict`s.
    """
    file_path = Path.joinpath(Path.home(), path, filename)
    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)
        return [row for row in reader]


def append_to_file(path: str, filename: str, line: str) -> None:
    """
    Adds a single line to the save file.
    """
    file_path = Path.joinpath(Path.home(), path, filename)
    with open(file_path, "a", newline="") as file:
        file.write(f"\n{line}")


def remove_line_from_file(path: str, filename: str, index: int) -> None:
    """
    Removes line with index `index` from file.
    """
    file_path = Path.joinpath(Path.home(), path, filename)
    with open(file_path, "r+", newline="") as file:
        lines = file.readlines()
        file.seek(0)

        for i, line in enumerate(lines):
            if i != index:
                file.write(line)
        file.truncate()
