"""Tests for the greeting program."""

import unittest

from app import greet


class GreetTests(unittest.TestCase):
    def test_greets_a_person(self) -> None:
        self.assertEqual(greet("Codex"), "Hello, Codex!")

    def test_trims_surrounding_spaces(self) -> None:
        self.assertEqual(greet("  Alice  "), "Hello, Alice!")

    def test_greets_a_person_in_chinese(self) -> None:
        self.assertEqual(greet("Codex", "zh"), "你好，Codex！")

    def test_rejects_an_empty_name(self) -> None:
        with self.assertRaises(ValueError):
            greet("   ")


if __name__ == "__main__":
    unittest.main()
