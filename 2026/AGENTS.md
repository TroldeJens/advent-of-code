# Instructions for AI agents

Advent of Code 2026 solutions in Python. Each day is a standalone script.
See [README.md](./README.md) for how to run them.

## Layout

- `<day>.py`: solution for the day, with parts a and b (e.g. `02.py`)
- `<day>_input_initial.txt`: example input from the puzzle text
- `<day>_input.txt`: personal puzzle input

Never modify, regenerate or commit-rewrite the input files unless asked.

## Script structure

Follow the existing scripts when adding or editing a day:

- Header comment with the puzzle URL: `https://adventofcode.com/2026/day/<n>`
- Globals: `input_filename` (example input active, real input commented out) and `debug = False`
- `get_input(filename)` returns the lines of a file. `get_input_csv(filename, delimeter)` is used for comma/semicolon-separated input.
- `run_a()` and `run_b()` solve the two parts and print the result
- `if __name__ == '__main__':` runs `run_a()` then `run_b()` with the `__START a__`, `__START b__` and `__FINISHED__` markers

## Conventions

- Keep the example input (`*_input_initial.txt`) as the default `input_filename`.
- Use type hints and short docstrings on functions.
- Comment only where the logic needs clarification, using the existing `##` style.
- Prefer the standard library. Add third-party packages only when needed, and mention them in the README.
- Keep changes surgical. Don't refactor other days' scripts unprompted.
- Parse input defensively. Check that the expected number of values is present before indexing (e.g. `numbers[1]`).
- Check the puzzle year and day in the header and filenames match the input format.

## Running and verifying

- Run from this folder: `python <day>.py`
- Verify against the example input and the answer in the puzzle text before running on the real input.
- No test suite or linter is configured.
