import sys

from cli import Command, create_parser
from file import ensure_save_file

SAVE_DIR = "pyfilm"
SAVE_FILE = "movies.csv"


def main():
    parser = create_parser()
    args = parser.parse_args()

    ok = ensure_save_file(SAVE_DIR, SAVE_FILE)
    if not ok:
        print("error: could not create save file")
        sys.exit(1)

    match args.cmd_name:
        case Command.LIST.value:
            print("list")
        case Command.ADD.value:
            print("add")
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
