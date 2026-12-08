### https://adventofcode.com/2024/day/5

### Globals
## Input and output
# input_filename    = "05_input_initial.txt"
input_filename    = "05_input.txt"

## Print debug messages
debug               = False

from math import floor
import os
from os import path
import re
from typing import Tuple
from collections import defaultdict

def get_input(filename: str) -> list[str]:
    """Get input from a file and return it as a list, where each index is a full line."""
    ## Get data directory (using getcwd() is needed to support running example in generated IPython notebook).
    d = path.dirname(__file__) if "__file__" in locals() else os.getcwd()

    ## Read file and add each line to a list.
    lines = []
    with open(path.join(d, filename)) as fileinput:
        lines = fileinput.read().splitlines()
    
    return lines    

def extract_page_ordering_rules(lines: list[str]) -> Tuple[int, dict[int, int], dict[int, int]]:
    """Returns the index for the end of the page ordering rules, as the extracted and cleaned list of page ordering rules."""

    page_ordering_rules__is_before = defaultdict(list[int])
    page_ordering_rules__is_after = defaultdict(list[int])
    for idx, line in enumerate(lines):
        ## Return, if empty line occurs. That indicates the end of the page ordering rules and the beginning of page number updates.
        if not line:
            print(f"Empty line located, index: {idx}")
            break
        
        numbers = re.findall(r'\d+', line)
        before = int(numbers[0])
        after = int(numbers[1])
        page_ordering_rules__is_before[before].append(after)
        page_ordering_rules__is_after[after].append(before)

    print(f"Returning end-index: {idx} and page_ordering_rules before: {page_ordering_rules__is_before}")
    print(f"Returning end-index: {idx} and page_ordering_rules after : {page_ordering_rules__is_after}")

    return idx, page_ordering_rules__is_before, page_ordering_rules__is_after

def extract_page_number_updates(lines: list[int, int], start_index: int) -> list[list[int]]:
    """Returns the extracted and cleaned list of page number updates."""
    page_number_updates: list = []
    for i in range(start_index, len(lines)):
        if not lines[i]:
            print(f"Empty line located, Skipping.")
            continue

        numbersAsStrings = re.findall(r'\d+', lines[i])
        
        ## Convert numbers from strings to ints.
        numbers = [int(level) for level in numbersAsStrings]
        page_number_updates.append(numbers)

    print(f"Returning page number updates: {page_number_updates}")
    return page_number_updates
        
def is_update_valid(update: list[int], page_ordering_rules__is_before: dict[int, list[int]], page_ordering_rules__is_after: dict[int, list[int]]):
    for update_idx, page_number in enumerate(update):
        before_rules = page_ordering_rules__is_before.get(page_number, [])
        after_rules = page_ordering_rules__is_after.get(page_number, [])

        ## Handle first index
        if update_idx == 0:
            for i in range(1, len(update)): 
                if update[i] in after_rules:
                    print(f"First index rule. updatePageNumber: {page_number}. Update: {update}. update[i] {update[i]} is in after_rules: {after_rules} which is not allowed")
                    return False
            continue

        ## Handle last index
        last_index = len(update) - 1
        if update_idx == last_index:
            for i in range(0, last_index):    
                if update[i] in before_rules:
                    print(f"Last index rule. updatePageNumber: {page_number}. Update: {update}. update[i] {update[i]} is in before_rules: {before_rules} which is not allowed")
                    return False
            continue

        ## Handle numbers before index
        for i in range(0, update_idx):
            if update[i] in before_rules:
                print(f"updatePageNumber: {page_number}. Update: {update}. update[i] {update[i]} is in after_rules: {after_rules} which is not allowed")
                return False

        ## Handle numbers after index
        for i in range(update_idx + 1, len(update)):
            if update[i] in after_rules:
                print(f"updatePageNumber: {page_number}. Update: {update}. update[i] {update[i]} is in after_rules: {after_rules} which is not allowed")
                return False
            
    return True

def run_a():
    """Run assignment a."""
    ## Read each line and add to list
    lines = get_input(input_filename)

    end_idx, page_ordering_rules__is_before, page_ordering_rules__is_after = extract_page_ordering_rules(lines)
    page_number_updates = extract_page_number_updates(lines, start_index=(end_idx + 1))

    center_values: list[int] = []
    center_total = 0
    for update in page_number_updates:

        if is_update_valid(update, page_ordering_rules__is_before=page_ordering_rules__is_before, page_ordering_rules__is_after=page_ordering_rules__is_after):
            print(f"Update {update} is valid")
            center_index = floor(len(update) / 2)
            center_value = update[center_index]
            center_values.append(center_value)
            center_total += center_value
        else:
            print(f"Update {update} is invalid")

    print(f"centervalues: {center_values}, centerTotal: {center_total}")

def run_b():
    """Run assignment b."""
    

## Run program
if __name__ == '__main__':
    print("__START a__")
    run_a()
    print("__START b__")
    # run_b()
    print("__FINISHED__")