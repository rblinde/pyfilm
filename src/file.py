from pathlib import Path


def ensure_save_file(path: str, filename: str) -> bool:
    try:
        save_dir = Path.joinpath(Path.home(), path)
        save_dir.mkdir(exist_ok=True, parents=True)
        save_file = Path.joinpath(save_dir, filename)
        save_file.touch()
        return True
    except Exception:
        return False
