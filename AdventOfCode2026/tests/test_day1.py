import unittest
from pathlib import Path

from AdventOfCode2026.libs.day1 import Day

INPUT_DIRECTORY = Path(__file__).resolve().parents[1] / "inputs_2026"


def parsed_day(file_name: str) -> Day:
    solution = Day()
    solution.parse_input((INPUT_DIRECTORY / file_name).read_text(encoding="utf-8"))
    return solution


class Day1Tests(unittest.TestCase):
    def test_star_one_example(self) -> None:
        self.assertEqual(parsed_day("Day1_examplecase.txt").star_one(), 186276)

    def test_star_one(self) -> None:
        self.assertEqual(parsed_day("Day1.txt").star_one(), 108962172)

    def test_star_two_example(self) -> None:
        solution = parsed_day("Day1_examplecase.txt")
        solution.star_one()
        self.assertEqual(solution.star_two(), 193050)

    def test_star_two(self) -> None:
        solution = parsed_day("Day1.txt")
        solution.star_one()
        self.assertEqual(solution.star_two(), 7919340)


if __name__ == "__main__":
    unittest.main()
