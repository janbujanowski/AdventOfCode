import io
import os
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from types import ModuleType
from unittest.mock import patch

from AdventOfCode2026 import main
from AdventOfCode2026.libs.day1 import Day


class RunnerTests(unittest.TestCase):
    def test_loads_day_one_without_registration(self) -> None:
        self.assertIsInstance(main.load_solution(1), Day)

    def test_rejects_days_outside_advent(self) -> None:
        for day in (0, 26):
            with self.subTest(day=day), self.assertRaisesRegex(ValueError, "1 and 25"):
                main.load_solution(day)

    def test_missing_solution_is_an_explicit_error(self) -> None:
        with patch.object(main, "import_module", side_effect=ModuleNotFoundError("missing day")):
            with self.assertRaisesRegex(ModuleNotFoundError, "missing day"):
                main.load_solution(2)

    def test_missing_input_is_an_explicit_error(self) -> None:
        with TemporaryDirectory() as directory:
            with patch.object(main, "INPUT_DIRECTORY", Path(directory)):
                with self.assertRaises(FileNotFoundError):
                    main.read_input(1)

    def test_runs_selected_day_with_input_and_both_stars_in_order(self) -> None:
        calls = []

        class ExampleDay:
            def parse_input(self, text: str) -> None:
                calls.append(("parse", text))

            def star_one(self) -> int:
                calls.append(("one", None))
                return 42

            def star_two(self) -> str:
                calls.append(("two", None))
                return "done"

        module = ModuleType("AdventOfCode2026.libs.day2")
        setattr(module, "Day", ExampleDay)
        output = io.StringIO()
        with TemporaryDirectory() as directory:
            input_directory = Path(directory) / "inputs_2026"
            input_directory.mkdir()
            (input_directory / "Day2.txt").write_text("sample\ninput\n", encoding="utf-8")
            original_directory = Path.cwd()
            try:
                os.chdir(directory)
                with (
                    patch.dict("sys.modules", {module.__name__: module}),
                    patch.object(main, "INPUT_DIRECTORY", input_directory),
                    redirect_stdout(output),
                ):
                    main.run(2)
            finally:
                os.chdir(original_directory)

        self.assertEqual(calls, [("parse", "sample\ninput\n"), ("one", None), ("two", None)])
        self.assertIn("Day : 2", output.getvalue())
        self.assertIn("Star one result: 42", output.getvalue())
        self.assertIn("Star two result: done", output.getvalue())
        self.assertIn("milliseconds", output.getvalue())


if __name__ == "__main__":
    unittest.main()
