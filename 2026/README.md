# Advent of Code 2025

Python solutions for [Advent of Code](https://adventofcode.com/2025), one script per day.

## Files

| File | Purpose |
|------|---------|
| `<day>.py` | Solution for the day (parts a and b) |
| `<day>_input_initial.txt` | The small example input from the puzzle description |
| `<day>_input.txt` | The personal puzzle input |

For example, day 2 consists of `02.py`, `02_input_initial.txt` and `02_input.txt`.

## Running a solution

From this folder:

```bash
python 02.py
```

The script runs part a and then part b, and prints the results:

```
__START a__
...
__START b__
...
__FINISHED__
```

## Choosing the input file

Each script has two lines near the top that select the input:

```python
input_filename = "02_input_initial.txt"
# input_filename = "02_input.txt"
```

- The example input is the default. Use it to check your solution against the answer in the puzzle text.
- To run on the real puzzle input, comment out the first line and uncomment the second.

## Debug output

Set `debug = True` near the top of a script to enable extra debug messages.

## Requirements

- Python 3.10 or newer
- Some scripts use third-party packages (for example `numpy`). Install them with `pip install numpy` if a script fails on import.
