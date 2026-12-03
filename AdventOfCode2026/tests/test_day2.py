import unittest
from pathlib import Path

from AdventOfCode2026.libs.day2 import Day

INPUT_DIRECTORY = Path(__file__).resolve().parents[1] / "inputs_2026"


def parsed_day(file_name: str) -> Day:
    solution = Day()
    solution.parse_input((INPUT_DIRECTORY / file_name).read_text(encoding="utf-8"))
    return solution


def parsed_program(program: str) -> Day:
    solution = Day()
    solution.parse_input(program)
    return solution


class Day2Tests(unittest.TestCase):
    def test_star_one_example(self) -> None:
        self.assertEqual(parsed_day("Day2_examplecase.txt").star_one(), 16)

    def test_star_one_example_roygbv(self) -> None:
        self.assertEqual(parsed_program("roygbv").star_one(), 11)

    def test_star_one_example_vbgyor(self) -> None:
        self.assertEqual(parsed_program("vbgyor").star_one(), 30)

    def test_star_one_example_vvvvvv(self) -> None:
        self.assertEqual(parsed_program("vvvvvv").star_one(), 35)

    def test_star_one_next_red_from_red_is_a_full_cycle(self) -> None:
        self.assertEqual(parsed_program("r").star_one(), 6)

    def test_star_one_next_orange_from_red_is_one_step(self) -> None:
        self.assertEqual(parsed_program("o").star_one(), 1)

    def test_star_one(self) -> None:
         self.assertEqual(parsed_day("Day2.txt").star_one(), 3362)

    def test_star_two_example_rybryb(self) -> None:
        self.assertEqual(parsed_program("rybryb").star_two(), 32)

    def test_star_two_example_vrvbvg(self) -> None:
        self.assertEqual(parsed_program("vrvbvg").star_two(), 33)

    def test_star_two_example_groovyyoyo(self) -> None:
        self.assertEqual(parsed_program("groovyyoyo").star_two(), 55)

    def test_star_two_example_repeated_cycle(self) -> None:
        self.assertEqual(parsed_program("roygbvroygbvroygbv").star_two(), 103)

    def test_star_two(self) -> None:
        self.assertEqual(parsed_day("Day2.txt").star_two(), 5509)
        
    def test_star_two_distance_to_next_waypoint(self) -> None:
        day = parsed_program("roygbv")
        self.assertEqual(day.distance_to_next_waypoint('r', 'o'), 1)
        self.assertEqual(day.distance_to_next_waypoint('r', 'r'), 6)
        self.assertEqual(day.distance_to_next_waypoint('b', 'g'), 5)


if __name__ == "__main__":
    unittest.main()
