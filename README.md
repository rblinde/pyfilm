# PyFilm

> CLI tool to keep track of the movies you watched

## Installation

Clone the repository:

```sh
$ git clone https://github.com/rblinde/pyfilm
```

## Usage

Run the app:

```sh
$ uv run main.py -h # -h for help
$ uv run main.py list # shows movies
$ uv run main.py count # returns single number
$ uv run main.py add [title] <date> # adds movie with optional date
$ uv run main.py remove [i] # removes by index
```

## Testing

Run the following:

```sh
$ python -m unittest discover -s src
```
