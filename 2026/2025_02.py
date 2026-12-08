### https://adventofcode.com/2025/day/2

### Globals
## Input and output
import re
from os import path
import os
import csv

## Input files
input_filename = "2025_02_input_initial.txt"
# input_filename = "2025_02_input.txt"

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


def is_valid_id_v1(number: int) -> bool:
    """True, if the id is valid. False otherwise."""
    numberStr = str(number)
    numLength = len(numberStr)

    ## Skip numbers with odd length. E.g. 1, 222, 33333, 4444444, etc.
    if numLength % 2 != 0:
        return True

    ## Split the number into two parts
    firstHalf = numberStr[0:numLength//2]
    secondHalf = numberStr[numLength//2:]

    ## This is a false id, if the two parts are equal
    if firstHalf == secondHalf:
        return False

    return True


def is_valid_id_v2(number: int) -> bool:
    """True, if the id is valid. False otherwise."""
    numberStr = str(number)
    numLen = len(numberStr)

    for noOfParts in range(2, numLen + 1):
        ## The number must be split in parts of equal length.
        ##   Skip, if the number cannot be split into parts of equal length (e.g. 22222 split three times into [22, 22, 2]) is not split into parts of equal length.
        if (numLen % noOfParts) != 0:
            continue

        ## Split into equal sized parts
        splitLen = int(numLen / noOfParts)
        parts = [numberStr[i:i + splitLen] for i in range(0, numLen, splitLen)]

        ## This is a false id, if all parts are equal.
        ##   Return False on the first occurrence where all parts are equal [to the first index], True otherwise
        if all(x == parts[0] for x in parts):
            return False

    return True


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

        # print(f"ranges[0]: {numbers[0]}. ranges[1]: {numbers[1]}")

        for x in range(int(numbers[0]), int(numbers[1]) + 1):
            if not is_valid_id_v1(x):
                print(f"INVALID: {x}")
                invalidAccumulated += x

    print(f"Invalid ids accumulated: {invalidAccumulated}")


def run_b():
    """Run assignment b."""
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

        # print(f"ranges[0]: {numbers[0]}. ranges[1]: {numbers[1]}")

        for x in range(int(numbers[0]), int(numbers[1]) + 1):
            if not is_valid_id_v2(x):
                print(f"INVALID: {x}")
                invalidAccumulated += x

    print(f"Invalid ids accumulated: {invalidAccumulated}")


## Run program
if __name__ == '__main__':
    print("__START a__")
    run_a()
    print("__START b__")
    run_b()
    print("__FINISHED__")
