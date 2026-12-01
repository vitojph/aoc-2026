import argparse
import importlib
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    parser = argparse.ArgumentParser(description="Run one Advent of Code day.")
    parser.add_argument("day", type=int, help="Day number, from 1 to 25")
    parser.add_argument("--part", type=int, choices=(1, 2), help="Run only this part")
    args = parser.parse_args()

    name = f"day{args.day:02d}"
    try:
        module = importlib.import_module(f"aoc.days.{name}")
    except ModuleNotFoundError as exc:
        raise SystemExit(f"No solution file: src/aoc/days/{name}.py") from exc

    input_path = ROOT / "inputs" / f"{name}.txt"
    if not input_path.is_file():
        raise SystemExit(f"Missing input: {input_path}")

    data = input_path.read_text()
    parts = (args.part,) if args.part else (1, 2)
    for part in parts:
        function = getattr(module, f"part{part}", None)
        if function is None:
            if args.part:
                raise SystemExit(f"{name} has no part{part}")
            print(f"part {part}: not implemented")
            continue
        started = time.perf_counter()
        answer = function(data)
        elapsed = time.perf_counter() - started
        print(f"part {part}: {answer} ({elapsed:.3f}s)")
