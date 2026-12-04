import unittest
from pathlib import Path

from AdventOfCode2026.libs.day3 import Day

INPUT_DIRECTORY = Path(__file__).resolve().parents[1] / "inputs_2026"


def parsed_day(file_name: str) -> Day:
    solution = Day()
    solution.parse_input((INPUT_DIRECTORY / file_name).read_text(encoding="utf-8"))
    return solution

class Day3Tests(unittest.TestCase):
    def test_star_one_example(self) -> None:
        self.assertEqual(parsed_day("Day3_examplecase.txt").star_one(), 30)

    def test_star_one(self) -> None:
        self.assertEqual(parsed_day("Day3.txt").star_one(), 270)

    def test_star_two(self) -> None:
        self.skipTest("Set the accepted answer")


if __name__ == "__main__":
    unittest.main()
