# Advent of Code 2026 (Python)

The runner uses only Python's standard library (Python 3.10 or newer).

## Run a day

1. Set `DAY` in `main.py`.
2. Put the puzzle input in `inputs_2026/Day1.txt` (use the selected day number).
3. Implement the matching `libs/day1.py`.

From the repository root:

```powershell
python .\AdventOfCode2026\main.py
```

Or from this folder:

```powershell
python .\main.py
```

Inputs are resolved relative to `main.py`, not the current working directory.
The runner automatically imports `libs.dayN`, creates its `Day` class, calls
`parse_input(text)` once, then `star_one()` and `star_two()` on the same instance.
Results and timings are printed. Missing modules, missing inputs, and solution
errors are surfaced rather than replaced with default results.

Day 1 is a starter, not a puzzle solution. Its input file is empty and both
stars raise `NotImplementedError` until implemented.

## Add another day

Copy `libs/day1.py` to `libs/day2.py`, implement the same three methods,
add `inputs_2026/Day2.txt`, and change `DAY = 2` in `main.py`.
No registry or runner changes are needed.

## Tests

From the repository root:

```powershell
python -m unittest discover -s .\AdventOfCode2026\tests -v
```

To run only Day 1 tests:

```powershell
python -m unittest discover -s .\AdventOfCode2026\tests -p test_day1.py -v
```

The runner tests cover automatic loading, input reading, execution order,
results, and missing resources. Replace the starter's `NotImplementedError`
assertions in `tests/test_day1.py` with sample-input/expected-result assertions
when implementing Day 1. Add `tests/test_day2.py`, etc. for future days.
