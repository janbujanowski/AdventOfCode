---
description: Prepare an Advent of Code 2026 day (inputs, solution stub, tests, runner) in Python
argument-hint: day number, e.g. 2
agent: agent
---

Prepare Advent of Code 2026 Day ${input:day:day number, e.g. 2} (Python, in AdventOfCode2026 at the repository root) so I can start writing the solution. Do NOT implement the puzzle logic.

Below, {day} means the day number I entered above.

First read, to match conventions:
- [main.py](../../AdventOfCode2026/main.py)
- [day1.py](../../AdventOfCode2026/libs/day1.py) and [test_day1.py](../../AdventOfCode2026/tests/test_day1.py)
- [README.md](../../AdventOfCode2026/README.md)

Then do the following for day {day}:

1. Puzzle and inputs
   - Fetch https://adventofcode.com/2026/day/{day}. Use it to understand the input format and to find the example input and the example answer for each star that is unlocked.
   - Download my real input from https://adventofcode.com/2026/day/{day}/input using the session cookie from the AOC_SESSION environment variable (header "Cookie: session=<value>", e.g. with curl).
   - Never print, log, store or commit the cookie.
   - If AOC_SESSION is not set or the download fails, stop that step and tell me. Create an empty Day{day}.txt and ask me to paste the input. Do not invent data.
   - Save the files in AdventOfCode2026\inputs_2026\:
     - Day{day}.txt (real input)
     - Day{day}_examplecase.txt (the example input from the puzzle text, exactly as shown)
   - Keep line endings and the trailing newline as served, and do not overwrite existing non-empty files without asking.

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
