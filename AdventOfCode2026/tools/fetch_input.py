"""Download the puzzle input for a day: python fetch_input.py <day>.

The session cookie is read from AdventOfCode2026/.aoc_session (gitignored) or,
if that file is empty or missing, from the AOC_SESSION environment variable.
"""

import os
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

YEAR = 2026
ROOT = Path(__file__).resolve().parents[1]
SESSION_FILE = ROOT / ".aoc_session"
INPUT_DIRECTORY = ROOT / "inputs_2026"
USER_AGENT = "github.com/janbujanowski/AdventOfCode personal input fetcher"


def read_session() -> str:
    if SESSION_FILE.is_file():
        value = SESSION_FILE.read_text(encoding="utf-8").strip()
        if value:
            return value
    return os.environ.get("AOC_SESSION", "").strip()


def fetch_input(day: int, session: str) -> bytes:
    request = Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={"Cookie": f"session={session}", "User-Agent": USER_AGENT},
    )
    with urlopen(request, timeout=30) as response:
        return response.read()


def main(argv: list[str]) -> int:
    if len(argv) != 2 or not argv[1].isdigit() or not 1 <= int(argv[1]) <= 25:
        print("Usage: python fetch_input.py <day 1-25>", file=sys.stderr)
        return 2
    day = int(argv[1])

    target = INPUT_DIRECTORY / f"Day{day}.txt"
    if target.is_file() and target.stat().st_size > 0:
        print(f"{target.name} already exists and is not empty; not overwriting.")
        return 0

    session = read_session()
    if not session:
        print(f"No session cookie. Paste it into {SESSION_FILE} or set AOC_SESSION.", file=sys.stderr)
        return 3

    try:
        data = fetch_input(day, session)
    except HTTPError as error:
        reason = "session cookie expired or invalid" if error.code in (400, 401, 403) else error.reason
        print(f"Download failed (HTTP {error.code}): {reason}", file=sys.stderr)
        return 4
    except URLError as error:
        print(f"Download failed: {error.reason}", file=sys.stderr)
        return 4

    INPUT_DIRECTORY.mkdir(exist_ok=True)
    target.write_bytes(data)
    print(f"Saved {target.name} ({len(data)} bytes).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
