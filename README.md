# Advent of Code 2026

Python solutions for [Advent of Code 2026](https://adventofcode.com/2026).

The package name is `aoc`. Each day is one file under `src/aoc/days/`.

```
src/aoc/
  __init__.py          # the `aoc` command
  days/
    day01.py           # part1(data) and part2(data)
    day02.py
inputs/                # your puzzle inputs, not committed
  day01.txt
```

## Run a day

Run this from the repo root:

```bash
uv run aoc 1
uv run aoc 1 --part 2
```

The runner loads `src/aoc/days/day01.py`. It reads `inputs/day01.txt`. It prints each answer and how long that part took.

Put your puzzle input in `inputs/dayNN.txt`. `inputs/*.txt` is gitignored. `inputs/.gitkeep` is not. Puzzle inputs are tied to your account.

## Add a day

Copy `src/aoc/days/day01.py` and rename the copy. The next day is `day02.py`.

A day file only needs two functions. It does not open files. `data` is the full input text.

```python
def part1(data: str) -> int:
    raise NotImplementedError


def part2(data: str) -> int:
    raise NotImplementedError
```

Shared helpers go next to the days package, for example `src/aoc/grid.py`. They do not collide with day files.
