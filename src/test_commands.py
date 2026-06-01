import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from src.commands import add_movie, count_movies, list_movies, remove_movie

MOVIES = [
    {"date": "2026-01-01", "movie": "Casino"},
    {"date": "2026-01-02", "movie": "Gladiator"},
    {"date": "2026-01-03", "movie": "Tremors"},
    {"date": "2026-01-04", "movie": "Inception"},
]


class TestListMovies(unittest.TestCase):
    @patch("src.commands.read_all")
    def test_empty(self, mock_read_all):
        mock_read_all.return_value = []
        result = list_movies(1, 10)
        self.assertIn("No movies", result)
        self.assertNotIn("with size", result)

    @patch("src.commands.read_all")
    def test_empty_not_first_page(self, mock_read_all):
        mock_read_all.return_value = []
        result = list_movies(2, 10)
        self.assertIn("with size", result)
        self.assertNotIn("start adding", result)

    @patch("src.commands.read_all")
    def test_few_movies(self, mock_read_all):
        mock_read_all.return_value = MOVIES
        result = list_movies(1, 10)
        self.assertIn("[2] Gladiator", result)
        self.assertIn("Showing 4/4", result)

    @patch("src.commands.read_all")
    def test_pagination(self, mock_read_all):
        mock_read_all.return_value = MOVIES
        result = list_movies(2, 2)
        self.assertIn("[3] Tremors", result)
        self.assertIn("Showing 2/4", result)


class TestCountMovies(unittest.TestCase):
    @patch("src.commands.read_all")
    def test_empty(self, mock_read_all):
        mock_read_all.return_value = []
        result = count_movies()
        self.assertEqual(result, 0)

    @patch("src.commands.read_all")
    def test_few_movies(self, mock_read_all):
        mock_read_all.return_value = MOVIES
        result = count_movies()
        self.assertEqual(result, 4)


class TestAddMovie(unittest.TestCase):
    @patch("src.commands.append_to_file")
    def test_empty(self, mock_append_to_file):
        result = add_movie("", None)
        self.assertIn("error: title", result)
        self.assertEqual(mock_append_to_file.called, False)

    @patch("src.commands.append_to_file")
    def test_without_date(self, mock_append_to_file):
        result = add_movie("Avatar", None)
        self.assertIn('"Avatar" added', result)
        self.assertEqual(mock_append_to_file.called, True)

    @patch("src.commands.append_to_file")
    def test_with_date(self, mock_append_to_file):
        result = add_movie("Avatar", "2026-05-05")
        self.assertIn('"Avatar" added', result)
        self.assertEqual(mock_append_to_file.called, True)

    @patch("src.commands.append_to_file")
    def test_invalid_date(self, mock_append_to_file):
        stdout_buffer = io.StringIO()

        with self.assertRaises(SystemExit) as cm, redirect_stdout(stdout_buffer):
            add_movie("Avatar", "invalid")

        self.assertEqual(mock_append_to_file.called, False)
        self.assertEqual(cm.exception.code, 1)
        self.assertIn("invalid date format", stdout_buffer.getvalue())


class TestRemoveMovie(unittest.TestCase):
    @patch("src.commands.read_all")
    @patch("src.commands.remove_line_from_file")
    def test_negative_index(self, mock_remove_movie, mock_read_all):
        mock_read_all.return_value = []
        result = remove_movie(-5)
        self.assertIn("error: invalid index", result)
        self.assertEqual(mock_remove_movie.called, False)
        self.assertEqual(mock_read_all.called, True)

    @patch("src.commands.read_all")
    @patch("src.commands.remove_line_from_file")
    def test_index_too_large(self, mock_remove_movie, mock_read_all):
        mock_read_all.return_value = []
        result = remove_movie(5)
        self.assertIn("error: invalid index", result)
        self.assertEqual(mock_remove_movie.called, False)
        self.assertEqual(mock_read_all.called, True)

    @patch("src.commands.read_all")
    @patch("src.commands.remove_line_from_file")
    def test_valid_index(self, mock_remove_movie, mock_read_all):
        mock_read_all.return_value = MOVIES
        result = remove_movie(2)
        self.assertIn('"Gladiator" removed', result)
        self.assertEqual(mock_remove_movie.called, True)
        self.assertEqual(mock_read_all.called, True)
