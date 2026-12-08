### https://adventofcode.com/2026/day/1

### Globals
## Input and output
import re
from os import path
import os
import csv

## Input files
input_filename = "template_input_initial.txt"
# input_filename = "template_input.txt"

## Print debug messages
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
  invalidAccumulated = 0

  ## Read each line and add to list
  lines = get_input_csv(input_filename, ",")
  for line in lines:
    # print(f"line: {line}")
    numbers = re.findall(r'\d+', line)

    ## Skip, if no numbers were located
    if not numbers:
      print(f"No numbers located in line: {line}")
      continue

    print(f"numbers: {numbers}")


def run_b():
  """Run assignment b."""

  ## Read each line and add to list
  lines = get_input_csv(input_filename, ",")
  for line in lines:
    # print(f"line: {line}")
    numbers = re.findall(r'\d+', line)

    ## Skip, if no numbers were located
    if not numbers:
      print(f"No numbers located in line: {line}")
      continue

    print(f"numbers: {numbers}")


## Run program
if __name__ == '__main__':
  print("__START a__")
  run_a()
  print("__START b__")
  run_b()
  print("__FINISHED__")
