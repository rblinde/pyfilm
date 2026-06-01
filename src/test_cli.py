import io
import unittest
from argparse import Namespace
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime
from unittest.mock import patch

from src.cli import create_parser, parse_date


class TestCreateParser(unittest.TestCase):
    def test_create_parser_no_args(self):
        parser = create_parser()
        output = parser.parse_args([])
        self.assertEqual(output, Namespace(cmd_name=None))

    def test_create_parser_count(self):
        parser = create_parser()
        output = parser.parse_args(["count"])
        self.assertEqual(output, Namespace(cmd_name="count"))

    def test_create_parser_list(self):
        parser = create_parser()
        # Default
        output = parser.parse_args(["list"])
        self.assertEqual(output, Namespace(cmd_name="list", page=1, size=10))
        # With args
        output = parser.parse_args(["list", "--page", "2", "--size", "5"])
        self.assertEqual(output, Namespace(cmd_name="list", page=2, size=5))

    def test_create_parser_add_no_args(self):
        stderr_buffer = io.StringIO()
        parser = create_parser()

        with self.assertRaises(SystemExit) as cm, redirect_stderr(stderr_buffer):
            parser.parse_args(["add"])

        self.assertEqual(cm.exception.code, 2)
        self.assertIn("arguments are required: title", stderr_buffer.getvalue())

    def test_create_parser_add_valid(self):
        parser = create_parser()
        # No date
        output = parser.parse_args(["add", "test movie"])
        self.assertEqual(
            output, Namespace(cmd_name="add", title="test movie", date=None)
        )
        # With date
        output = parser.parse_args(["add", "test movie", "2026-01-01"])
        self.assertEqual(
            output, Namespace(cmd_name="add", title="test movie", date="2026-01-01")
        )

    def test_create_parser_remove_no_args(self):
        stderr_buffer = io.StringIO()
        parser = create_parser()

        with self.assertRaises(SystemExit) as cm, redirect_stderr(stderr_buffer):
            parser.parse_args(["remove"])

        self.assertEqual(cm.exception.code, 2)
        self.assertIn("arguments are required: index", stderr_buffer.getvalue())


class TestParseDate(unittest.TestCase):
    @patch("src.cli.datetime")
    def test_empty_arg(self, mock_datetime):
        want = datetime(2022, 1, 1, 12, 0, 0)
        mock_datetime.now.return_value = want

        result = parse_date(None)
        self.assertEqual(result, want)

    def test_valid_date_string(self):
        result = parse_date("2026-01-01")
        self.assertEqual(result, datetime(2026, 1, 1, 0, 0, 0))

    def test_invalid_date_string(self):
        stdout_buffer = io.StringIO()

        with self.assertRaises(SystemExit) as cm, redirect_stdout(stdout_buffer):
            parse_date("invalid-date")

        self.assertEqual(cm.exception.code, 1)
        self.assertIn("invalid date format", stdout_buffer.getvalue())
