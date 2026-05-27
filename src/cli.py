import argparse
import sys
from datetime import datetime
from enum import Enum


class Command(Enum):
    ADD = "add"
    LIST = "list"
    COUNT = "count"
    REMOVE = "remove"


def create_parser() -> argparse.ArgumentParser:
    """
    Creates parser with all (sub)commands.
    """
    parser = argparse.ArgumentParser(
        prog="pyfilm.py",
        description="CLI tool to keep track of the movies you watched",
    )
    subparsers = parser.add_subparsers(
        title="commands",
        help="additional help",
        dest="cmd_name",
    )

    # Counting movies
    subparsers.add_parser(
        Command.COUNT.value, help="retrieve the number of tracked movies"
    )

    # Listing movies
    list_cmd = subparsers.add_parser(
        Command.LIST.value, help="list your movie collection"
    )
    list_cmd.add_argument("-p", "--page", type=int, default=1, help="page to show")
    list_cmd.add_argument(
        "-s", "--size", type=int, default=10, help="size of each page"
    )

    # Adding movies
    add_cmd = subparsers.add_parser(
        Command.ADD.value, help="add a movie to your collection"
    )
    add_cmd.add_argument("title", type=str, help="the movie you want to record")
    add_cmd.add_argument("date", type=str, nargs="?", help="date you watched the movie")

    # Removing movies
    remove_cmd = subparsers.add_parser(
        Command.REMOVE.value, help="remove a movie from your collection"
    )
    remove_cmd.add_argument("index", type=int, help="the index of the movie to remove")

    return parser


def parse_date(date_str: str | None) -> datetime:
    """
    Tries to parse `date_str` into YYYY-MM-DD format, exists on failure.
    """
    if not date_str:
        return datetime.now()

    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except Exception:
        print("error: invalid date format. Please use YYYY-MM-DD.")
        sys.exit(1)
