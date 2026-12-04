import re
import unittest
from pathlib import Path

from AdventOfCode2026.libs.day3 import Day

INPUT_DIRECTORY = Path(__file__).resolve().parents[1] / "inputs_2026"
EXAMPLE_FILE = INPUT_DIRECTORY / "Day3_examplecase.txt"
ANSWER_MARKER = re.compile(r"(\*{1,2})=(-?[0-9]+);")


def parsed_day(file_name: str) -> Day:
    solution = Day()
    solution.parse_input((INPUT_DIRECTORY / file_name).read_text(encoding="utf-8"))
    return solution


def load_examples() -> list[tuple[int, int, str, int]]:
    examples = []
    rows = []
    for line_number, line in enumerate(
        EXAMPLE_FILE.read_text(encoding="utf-8").splitlines(), start=1
    ):
        line = line.strip()
        if not line:
            continue
        if not line.startswith("*"):
            rows.append(line)
            continue
        match = ANSWER_MARKER.fullmatch(line)
        if match is None or not rows:
            raise ValueError(f"{EXAMPLE_FILE.name}:{line_number}: invalid example or answer marker")
        stars, answer = match.groups()
        examples.append((line_number, len(stars), "\n".join(rows), int(answer)))
        rows.clear()

    if rows or not examples:
        raise ValueError(f"{EXAMPLE_FILE.name}: missing example answer marker")
    return examples


class Day3Tests(unittest.TestCase):
    def test_examples(self) -> None:
        for line_number, star, grid, expected in load_examples():
            with self.subTest(answer_line=line_number, star=star):
                solution = Day()
                solution.parse_input(grid)
                actual = solution.star_one() if star == 1 else solution.star_two()
                self.assertEqual(actual, expected)

    def test_star_one(self) -> None:
        self.assertEqual(parsed_day("Day3.txt").star_one(), 270)

    def test_star_two(self) -> None:
        self.assertEqual(parsed_day("Day3.txt").star_two(), 821)


if __name__ == "__main__":
    unittest.main()
