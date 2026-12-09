### https://adventofcode.com/2026/day/2

### Globals
## Input and output
import re
from os import path
import os
import csv
from collections import Counter

## Input files
# input_filename = "02_input_initial.txt"
input_filename = "02_input.txt"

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
    csvReader = csv.reader(fileinput, delimiter=delimeter, lineterminator="\n")

    for line in csvReader:
      for csv_data in line:
        lines.append(csv_data)

  return lines


distances = {
    'r': {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5},
    'o': {'r': 5, 'o': 6, 'y': 1, 'g': 2, 'b': 3, 'v': 4},
    'y': {'r': 4, 'o': 5, 'y': 6, 'g': 1, 'b': 2, 'v': 3},
    'g': {'r': 3, 'o': 4, 'y': 5, 'g': 6, 'b': 1, 'v': 2},
    'b': {'r': 2, 'o': 3, 'y': 4, 'g': 5, 'b': 6, 'v': 1},
    'v': {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6},
}


def run_a():
  """Run assignment a."""

  print(f"distances_r: {distances['r']}. distances r: {distances['r']['r']}")

  ## Read the line from the input file
  line = get_input(input_filename)[0]
  instruction = line
  # instruction = "obbvb"
  # instruction = "roygbv"
  # instruction = "vbgyor"
  # instruction = "vvvvvv"

  print(f"instruction: {instruction}")
  traveledTotal = 0
  currentPos = 'r'
  for character in instruction:
    traveled = distances[currentPos][character]
    traveledTotal = traveledTotal + traveled
    print(f"currentPos: {currentPos}. Char: {character}, traveled = {traveled}, traveledTotal: {traveledTotal}")
    currentPos = character


def run_b():
  """Run assignment b."""

  print(f"distances_r: {distances['r']}. distances r: {distances['r']['r']}")

  ## Read the line from the input file
  line = get_input(input_filename)[0]
  instruction = line
  # instruction = "vrvbvg"
  # instruction = "groovyyoyo"
  # instruction = "roygbvroygbvroygbv"

  sortAlphabet = "rvbgyo"
  sortedInstructionArr = sorted(instruction, key=lambda instruction_word: [sortAlphabet.index(c) for c in instruction_word])
  sortedInstruction = "".join(sortedInstructionArr)

  print(f"instruction: {instruction}, sortedInstruction: {sortedInstruction}")
  traveledTotal = 0
  currentPos = 'r'
  for character in sortedInstruction:
    traveled = distances[currentPos][character]
    traveledTotal = traveledTotal + traveled
    print(f"currentPos: {currentPos}. Char: {character}, traveled = {traveled}, traveledTotal: {traveledTotal}")
    currentPos = character


## Run program
if __name__ == '__main__':
  print("__START a__")
  run_a()
  print("__START b__")
  run_b()
  print("__FINISHED__")
