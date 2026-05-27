import argparse
from enum import Enum


class Command(Enum):
    ADD = "add"
    LIST = "list"
    COUNT = "count"


def create_parser() -> argparse.ArgumentParser:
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
    add_cmd.add_argument("film", type=str, help="the movie you want to record")
    add_cmd.add_argument("date", type=str, help="date you watched the movie")

    return parser
