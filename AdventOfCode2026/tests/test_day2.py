import unittest
from pathlib import Path

from AdventOfCode2026.libs.day2 import Day

INPUT_DIRECTORY = Path(__file__).resolve().parents[1] / "inputs_2026"


def parsed_day(file_name: str) -> Day:
    solution = Day()
    solution.parse_input((INPUT_DIRECTORY / file_name).read_text(encoding="utf-8"))
    return solution


class Day2Tests(unittest.TestCase):
    def test_star_one_example(self) -> None:
        self.assertEqual(parsed_day("Day2_examplecase.txt").star_one(), 16)

    def test_star_one_additional_examples(self) -> None:
        for program, distance in (("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)):
            with self.subTest(program=program):
                solution = Day()
                solution.parse_input(program + "\n")
                self.assertEqual(solution.star_one(), distance)

    def test_star_one(self) -> None:
        self.skipTest("Set the accepted answer")

    def test_star_two(self) -> None:
        self.skipTest("Set the accepted answer")


if __name__ == "__main__":
    unittest.main()
