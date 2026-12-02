from importlib import import_module
from pathlib import Path
from time import perf_counter
from typing import Protocol


DAY = 2
INPUT_DIRECTORY = Path(__file__).resolve().parent / "inputs_2026"


class DaySolution(Protocol):
    def parse_input(self, text: str) -> None: ...

    def star_one(self) -> object: ...

    def star_two(self) -> object: ...


def load_solution(day: int) -> DaySolution:
    if not 1 <= day <= 25:
        raise ValueError("Day must be between 1 and 25.")

    package = f"{__package__}.libs" if __package__ else "libs"
    module = import_module(f"{package}.day{day}")
    return module.Day()


def read_input(day: int) -> str:
    return (INPUT_DIRECTORY / f"Day{day}.txt").read_text(encoding="utf-8")


def run(day: int) -> None:
    solution = load_solution(day)
    text = read_input(day)
    print(f"Day : {day}")

    start = perf_counter()
    solution.parse_input(text)
    print(f"Parsing input took : {(perf_counter() - start) * 1000:.3f} milliseconds")

    for name, star in (("one", solution.star_one), ("two", solution.star_two)):
        start = perf_counter()
        result = star()
        elapsed = (perf_counter() - start) * 1000
        print(f"Star {name} result: {result}")
        print(f"It took {elapsed:.3f} milliseconds to run.")


if __name__ == "__main__":
    run(DAY)
