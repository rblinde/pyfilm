import sys

from cli import Command, create_parser
from commands import add_movie, count_movies, list_movies, remove_movie
from constants import SAVE_DIR, SAVE_FILE
from file import ensure_save_file


def main():
    """
    Appliation entry point.
    """
    parser = create_parser()
    args = parser.parse_args()

    ok = ensure_save_file(SAVE_DIR, SAVE_FILE)
    if not ok:
        print("error: could not create save file")
        sys.exit(1)

    match args.cmd_name:
        case Command.LIST.value:
            print(list_movies(args.page, args.size))
        case Command.COUNT.value:
            print(count_movies())
        case Command.ADD.value:
            print(add_movie(args.title, args.date))
        case Command.REMOVE.value:
            print(remove_movie(args.index))
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
