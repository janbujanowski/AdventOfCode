import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.error import HTTPError

from AdventOfCode2026.tools import fetch_input


class FetchInputTests(unittest.TestCase):
    def run_main(self, directory: str, *args: str, env: dict[str, str] | None = None) -> tuple[int, str, str]:
        root = Path(directory)
        out, err = io.StringIO(), io.StringIO()
        with (
            patch.object(fetch_input, "SESSION_FILE", root / ".aoc_session"),
            patch.object(fetch_input, "INPUT_DIRECTORY", root / "inputs_2026"),
            patch.dict("os.environ", env or {}, clear=True),
            redirect_stdout(out),
            redirect_stderr(err),
        ):
            code = fetch_input.main(["fetch_input.py", *args])
        return code, out.getvalue(), err.getvalue()

    def test_rejects_invalid_day(self) -> None:
        with TemporaryDirectory() as directory:
            for args in ((), ("0",), ("26",), ("x",)):
                with self.subTest(args=args):
                    self.assertEqual(self.run_main(directory, *args)[0], 2)

    def test_missing_cookie_is_reported(self) -> None:
        with TemporaryDirectory() as directory:
            code, _, err = self.run_main(directory, "2")
        self.assertEqual(code, 3)
        self.assertIn("No session cookie", err)

    def test_downloads_with_cookie_file_and_does_not_print_cookie(self) -> None:
        with TemporaryDirectory() as directory:
            (Path(directory) / ".aoc_session").write_text("secret-cookie\n", encoding="utf-8")
            with patch.object(fetch_input, "fetch_input", return_value=b"1\n2\n") as fetch:
                code, out, err = self.run_main(directory, "2")
            saved = (Path(directory) / "inputs_2026" / "Day2.txt").read_bytes()
        fetch.assert_called_once_with(2, "secret-cookie")
        self.assertEqual((code, saved), (0, b"1\n2\n"))
        self.assertNotIn("secret-cookie", out + err)

    def test_environment_variable_is_fallback(self) -> None:
        with TemporaryDirectory() as directory:
            with patch.object(fetch_input, "fetch_input", return_value=b"x") as fetch:
                code, _, _ = self.run_main(directory, "3", env={"AOC_SESSION": "from-env"})
        fetch.assert_called_once_with(3, "from-env")
        self.assertEqual(code, 0)

    def test_does_not_overwrite_existing_input(self) -> None:
        with TemporaryDirectory() as directory:
            target = Path(directory) / "inputs_2026" / "Day2.txt"
            target.parent.mkdir()
            target.write_text("mine", encoding="utf-8")
            with patch.object(fetch_input, "fetch_input") as fetch:
                code, _, _ = self.run_main(directory, "2", env={"AOC_SESSION": "c"})
            self.assertEqual(target.read_text(encoding="utf-8"), "mine")
        fetch.assert_not_called()
        self.assertEqual(code, 0)

    def test_expired_cookie_is_explained(self) -> None:
        error = HTTPError("url", 400, "Bad Request", None, None)
        with TemporaryDirectory() as directory:
            with patch.object(fetch_input, "fetch_input", side_effect=error):
                code, _, err = self.run_main(directory, "2", env={"AOC_SESSION": "c"})
            self.assertFalse((Path(directory) / "inputs_2026" / "Day2.txt").exists())
        self.assertEqual(code, 4)
        self.assertIn("expired", err)


if __name__ == "__main__":
    unittest.main()
