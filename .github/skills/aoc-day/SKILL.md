---
name: aoc-day
description: Prepare an Advent of Code 2026 day in Python - download inputs, create the day solution stub and tests, and set the runner day. Use when asked to set up or prepare day N of AoC 2026.
argument-hint: day number, e.g. 2
user-invocable: true
---

Prepare Advent of Code 2026 Day {day} (Python, in AdventOfCode2026 at the repository root) so I can start writing the solution. Do NOT implement the puzzle logic.

{day} is the day number I pass after the command (e.g. `/aoc-day 2`). If no valid day number (1-25) was given, ask me for it before doing anything else.

First read, to match conventions:
- [main.py](../../../AdventOfCode2026/main.py)
- [day1.py](../../../AdventOfCode2026/libs/day1.py) and [test_day1.py](../../../AdventOfCode2026/tests/test_day1.py)
- [README.md](../../../AdventOfCode2026/README.md)

Then do the following for day {day}:

1. Puzzle and inputs
   - Fetch https://adventofcode.com/2026/day/{day}. Use it to understand the input format and to find the example input and the example answer for each star that is unlocked. Never put any parsing logic in the code itself. Just add it to self.input in parse_input().
   - Download my real input by running: `.\.venv\Scripts\python.exe AdventOfCode2026\tools\fetch_input.py {day}`. The script reads my session cookie from AdventOfCode2026\.aoc_session (gitignored) or the AOC_SESSION environment variable, saves inputs_2026\Day{day}.txt, and never overwrites a non-empty file.
   - Never read, print, log, store or commit the cookie, and do not open .aoc_session.
   - If the script exits with an error (no cookie, expired cookie, network), stop that step and tell me what it said. Remind me to log in to adventofcode.com (GitHub login is fine), copy the `session` cookie value from the browser dev tools (Application/Storage > Cookies) and paste it into AdventOfCode2026\.aoc_session. Create an empty Day{day}.txt so the tests can be discovered. Do not invent data.
   - Save the example input in AdventOfCode2026\inputs_2026\Day{day}_examplecase.txt (the example input from the puzzle text, exactly as shown). Do not overwrite existing non-empty files without asking.
   - Keep line endings and the trailing newline as served.

2. Solution file
   - Create AdventOfCode2026\libs\day{day}.py with `class Day` that has parse_input(self, text: str) -> None (store text.splitlines() in self.lines), star_one(self) -> object and star_two(self) -> object.
   - Both star methods raise NotImplementedError("Implement Day {day} star one/two in libs/day{day}.py.").
   - Add a short comment only if the input format needs a note.

3. Tests
   - Create AdventOfCode2026\tests\test_day{day}.py in the same style as test_day1.py (a parsed_day helper, unittest, reading from inputs_2026).
   - Add test_star_one_example and test_star_two_example with the example answers from the puzzle text. If an answer is not available yet (star two is locked until star one is solved), leave that test out and tell me.
   - Add test_star_one and test_star_two for the real input as skipped tests with self.skipTest("Set the accepted answer") or a clearly marked TODO constant. I will provide the accepted answers later. Do not guess them.
   - Where star two needs star one's state, call star_one() first like test_day1.py does.

4. Runner
   - Set DAY = {day} in AdventOfCode2026\main.py, changing nothing else.

5. Verify
   - Run: .\.venv\Scripts\python.exe -m unittest discover -s ./AdventOfCode2026/tests -t . -p "test_*.py" -v
   - Confirm that Day {day} tests are discovered, that the example tests fail only because of NotImplementedError and not because of import or path errors, and that the earlier days still pass.
   - Do not run the real solution or commit anything.

Finish with a short summary: files created, the example answers found, anything missing (input, answers), and the next step for me.
