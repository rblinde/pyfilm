import sys

from cli import Command, create_parser
from commands import add_movie, count_movies, list_movies
from constants import SAVE_DIR, SAVE_FILE
from file import ensure_save_file


def main():
    parser = create_parser()
    args = parser.parse_args()

    ok = ensure_save_file(SAVE_DIR, SAVE_FILE)
    if not ok:
        print("error: could not create save file")
        sys.exit(1)

    match args.cmd_name:
        case Command.LIST.value:
            list_movies(args.page, args.size)
        case Command.COUNT.value:
            count_movies()
        case Command.ADD.value:
            add_movie(args.title, args.date)
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
