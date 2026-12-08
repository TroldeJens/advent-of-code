### https://adventofcode.com/2025/day/1
### Globals
## Input and output
# input_filename    = "01_input_initial.txt"
input_filename    = "01_input.txt"

## Print debug messages
debug               = False

import os
from os import path
import re
import math
from numpy import sort

def get_input(filename: str) -> list[str]:
    """Get input from a file and return it as a list, where each index is a full line."""
    ## Get data directory (using getcwd() is needed to support running example in generated IPython notebook).
    d = path.dirname(__file__) if "__file__" in locals() else os.getcwd()

    ## Read file and add each line to a list.
    lines = []
    with open(path.join(d, filename)) as fileinput:
        lines = fileinput.read().splitlines()
    
    return lines
    
def run_a():
    """Run assignment a."""
    current_dial = 50
    number_of_0s = 0

    ## Read each line and add to list
    lines = get_input(input_filename)
    for line in lines:
        direction = line[0] ## L or R
        numbers = re.findall(r'\d+', line)

        ## Skip, if no digits were located
        if not numbers:
            print(f"No numbers located in line: {line}")
            continue

        number = int(numbers[0])
        match direction:
            case "L": current_dial = (current_dial - number) % 100
            case "R": current_dial = (current_dial + number) % 100
            case _: print("Direction could not be parsed")

        print(f"Direction: '{direction}'. Number: {number}. New dial: {current_dial}")

        if (current_dial == 0) :
            number_of_0s += 1

    print(f"Finishing dial: {current_dial}. Number of 0s: {number_of_0s}")

def run_b():
    """Run assignment a."""
    current_dial = 50
    number_of_0s = 0

    print(f"Starting dial: {current_dial}")

    ## Read each line and add to list
    lines = get_input(input_filename)
    for line in lines:
        direction = line[0] ## L or R
        numbers = re.findall(r'\d+', line)
        old_dial = current_dial

        ## Skip, if no digits were located
        if not numbers:
            print(f"No numbers located in line: {line}")
            continue

        number = int(numbers[0])
        match direction:
            case "L": current_dial -= number
            case "R": current_dial += number
            case _: print("Direction could not be parsed")

        add_0s = 0
        ## Add 1 if going below 0 (but not if the previous dial was 0)
        if (old_dial != 0 and current_dial < 0):
           add_0s += 1
        ## Add 1 if dial is 0
        if current_dial == 0:
            add_0s += 1
        ## If the dial is e.g. 720 or -720, then add seven 0's
        add_0s += math.floor(abs(current_dial) / 100)

        current_dial_before_modulu = current_dial
        current_dial = current_dial % 100

        print(f"Direction: '{direction}'. OldDial: {old_dial}. Number: {number}. New dial before modulu: {current_dial_before_modulu}. New dial: {current_dial}. Added 0s: {add_0s}")
      
        number_of_0s += add_0s

    print(f"Finishing dial: {current_dial}. Number of 0s: {number_of_0s}")

## Run program
if __name__ == '__main__':
    print("__START a__")
    run_a()
    print("__START b__")
    run_b()
    print("__FINISHED__")