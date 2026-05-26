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
        save_file.touch()
        return True
    except Exception:
        return False


def read_all(path: str, filename: str) -> list[dict[str, str]]:
    file_path = Path.joinpath(Path.home(), path, filename)
    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)
        return [row for row in reader]
