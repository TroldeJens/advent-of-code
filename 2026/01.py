### https://adventofcode.com/2026/day/1

### Globals
## Input and output
import re
from os import path
import os
import csv
from collections import Counter

## Input files
# input_filename = "01_input_initial.txt"
input_filename = "01_input.txt"

## Print debug messages
# debug = True
debug = False


def get_input(filename: str) -> list[str]:
  """Get input from a file and return it as a list, where each index is a full line."""
  ## Get data directory (using getcwd() is needed to support running example in generated IPython notebook).
  d = path.dirname(__file__) if "__file__" in locals() else os.getcwd()

  ## Read file and add each line to a list.
  lines = []
  with open(path.join(d, filename)) as fileinput:
    lines = fileinput.read().splitlines()

  return lines


def get_input_csv(filename: str, delimeter: str = ";") -> list[str]:
  """Get input from a csv-file and return it as a list, where each index is a full line."""
  ## Get data directory (using getcwd() is needed to support running example in generated IPython notebook).
  d = path.dirname(__file__) if "__file__" in locals() else os.getcwd()

  ## Read file and add each line to a list.
  lines = []
  with open(path.join(d, filename)) as fileinput:
    csvReader = csv.reader(
        fileinput, delimiter=delimeter, lineterminator="\n")
    for line in csvReader:
      for csv_data in line:
        lines.append(csv_data)

  return lines


def run_a():
  """Run assignment a."""

  ## Read each line and add to list
  lines = get_input_csv(input_filename, ",")

  ## Count the number of occurrences of a given string.
  ##   Results in something like: Counter({'57': 6, '43': 5, '76': 4, '78': 3, '45': 2, '55': 1}) highest count first
  counts = Counter(lines)
  if debug:
    print(f"{counts}")

  mostCommon3 = counts.most_common(3)
  print(f"mostCommon3: {mostCommon3}")

  mostCommon3Multiplied = int(mostCommon3[0][0]) * int(mostCommon3[1][0]) * int(mostCommon3[2][0])
  print(f"mostCommon3: {mostCommon3[0][0]}*{mostCommon3[1][0]}*{mostCommon3[2][0]} = {mostCommon3Multiplied}")


def run_b():
  """Run assignment b."""

  ## Read each line and add to list
  lines = get_input_csv(input_filename, ",")

  ## Count the number of occurrences of a given string.
  ##   Results in something like: Counter({'57': 6, '43': 5, '76': 4, '78': 3, '45': 2, '55': 1}) highest count first
  counts = Counter(lines)
  if debug:
    print(f"{counts}")

  leastCommon3 = counts.most_common()[:-4:-1]
  print(f"leastCommon3: {leastCommon3}")

  leastCommon3Multiplied = int(leastCommon3[0][0]) * int(leastCommon3[1][0]) * int(leastCommon3[2][0])
  print(f"leastCommon3: {leastCommon3[0][0]}*{leastCommon3[1][0]}*{leastCommon3[2][0]} = {leastCommon3Multiplied}")


## Run program
if __name__ == '__main__':
  print("__START a__")
  run_a()
  print("__START b__")
  run_b()
  print("__FINISHED__")
