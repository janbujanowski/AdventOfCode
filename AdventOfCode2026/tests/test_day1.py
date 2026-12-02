import unittest

from AdventOfCode2026.libs.day1 import Day


class Day1Tests(unittest.TestCase):
    def test_star_one_is_explicitly_unimplemented(self) -> None:
        solution = Day()
        solution.parse_input("sample\n")
        with self.assertRaisesRegex(NotImplementedError, "star one"):
            solution.star_one()

    def test_star_two_is_explicitly_unimplemented(self) -> None:
        solution = Day()
        solution.parse_input("sample\n")
        with self.assertRaisesRegex(NotImplementedError, "star two"):
            solution.star_two()


if __name__ == "__main__":
    unittest.main()
