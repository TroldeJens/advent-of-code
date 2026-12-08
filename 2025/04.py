### https://adventofcode.com/2024/day/4

### Globals
## Input and output
# input_filename    = "04_input_initial.txt"
input_filename    = "04_input.txt"

## Print debug messages
debug               = False

import os
from os import path
import re
import numpy as np
from typing import Tuple

def get_input(filename: str) -> list[str]:
    """Get input from a file and return it as a list, where each index is a full line."""
    ## Get data directory (using getcwd() is needed to support running example in generated IPython notebook).
    d = path.dirname(__file__) if "__file__" in locals() else os.getcwd()

    ## Read file and add each line to a list.
    lines = []
    with open(path.join(d, filename)) as fileinput:
        lines = fileinput.read().splitlines()
    
    return lines    

def create_kernel(word: str):
    """
        Create kernel over the word.
        For a 4-letter word the kernal will be:
          1 0 0 0
          0 1 0 0 
          0 0 1 0 
          0 0 0 1

        In reality, this is just an identity matrix.
    """
    return np.identity(len(word), dtype=int)

def search_word(grid_of_chars: np.ndarray[str], word: str) -> Tuple[np.ndarray, int]:
    
    word_occurrences = 0

    ## Transform grid from containing letters to containing their Unicode code points (ucp) equivalents. In effect, a grid of integers.
    grid_ucp = np.array([[ord(char) for char in row] for row in grid_of_chars])

    word_length = len(word)
    rows, cols = grid_ucp.shape
    letters = list(word)
    letters_reverse = letters[::-1]
    letters_ucp = np.array([ord(char) for char in word])
    letters_ucp_reverse = letters_ucp[::-1]

    ## Create a grid of .'s of the same shape as grid_ucp.
    resultGrid = np.full(grid_ucp.shape, '.', dtype=str)

    def check_horizontal():
        nonlocal word_occurrences
        for row_idx, row in enumerate(grid_ucp):
            for i in range(cols - word_length + 1):
                if np.array_equal(row[i:i+word_length], letters_ucp):
                    word_occurrences += 1
                    resultGrid[row_idx, i:i+word_length] = letters
                if np.array_equal(row[i:i+word_length], letters_ucp_reverse):
                    word_occurrences += 1
                    resultGrid[row_idx, i:i+word_length] = letters_reverse
        return False

    def check_vertical():
        nonlocal word_occurrences
        for col_idx, col in enumerate(grid_ucp.T):
            for i in range(rows - word_length + 1):
                if np.array_equal(col[i:i+word_length], letters_ucp):
                    word_occurrences += 1
                    resultGrid[i:i+word_length, col_idx] = letters
                if np.array_equal(col[i:i+word_length], letters_ucp_reverse):
                    word_occurrences += 1
                    resultGrid[i:i+word_length, col_idx] = letters_reverse
        return False

    def check_diagonal():
        nonlocal word_occurrences
        ## Check main diagonals (top-left to bottom-right)
        for row in range(rows - word_length + 1):
            for col in range(cols - word_length + 1):
                diag = [grid_ucp[row + i, col + i] for i in range(word_length)]
                if np.array_equal(diag, letters_ucp):
                    word_occurrences += 1
                    for i in range(word_length):
                        resultGrid[row + i, col + i] = letters[i]
                if np.array_equal(diag, letters_ucp_reverse):
                    word_occurrences += 1
                    for i in range(word_length):
                        resultGrid[row + i, col + i] = letters_reverse[i]

        ## Check anti-diagonals (top-right to bottom-left)
        for row in range(rows - word_length + 1):
            for col in range(word_length - 1, cols):
                diag = [grid_ucp[row + i, col - i] for i in range(word_length)]
                if np.array_equal(diag, letters_ucp):
                    word_occurrences += 1
                    for i in range(word_length):
                        resultGrid[row + i, col - i] = letters[i]
                if np.array_equal(diag, letters_ucp_reverse):
                    word_occurrences += 1
                    for i in range(word_length):
                        resultGrid[row + i, col - i] = letters_reverse[i]

    check_horizontal()
    check_vertical()
    check_diagonal()

    return resultGrid, word_occurrences

def run_a():
    """Run assignment a."""
    ## Read each line and add to list
    lines = get_input(input_filename)

    # Convert to numpy array for easy manipulation
    grid = np.array([list(line) for line in lines])
    print(f"Grid initial: \n{grid}. \nShape: {grid.shape}")
    word = 'XMAS'

    resultGrid, word_occurrences = search_word(grid, word)
    print(f"Word: {word}, occurrences: {word_occurrences}, resultGrid: \n{resultGrid}")


def search_pattern_3x3(grid: np.ndarray[str], word: str) -> Tuple[np.ndarray, int]:
    if len(word) != 3:
        raise ValueError("The word must be exactly 3 characters long.")
    
    pattern_occurrences = 0

    rows, cols = grid.shape
    resultGrid = np.full(grid.shape, '.', dtype=str)

    def matches_pattern(subgrid: np.ndarray[str]):
        return (subgrid[1, 1] == word[1]
                ((subgrid[0, 0] == word[0] and subgrid[1, 1] == word[1] and subgrid[2, 2] == word[2] and
                  subgrid[0, 2] == word[0] and subgrid[2, 0] == word[2]) or
                 (subgrid[0, 0] == word[2] and subgrid[1, 1] == word[1] and subgrid[2, 2] == word[0] and
                  subgrid[0, 2] == word[2] and subgrid[2, 0] == word[0]) or
                 (subgrid[0, 0] == word[0] and subgrid[1, 1] == word[1] and subgrid[2, 2] == word[2] and
                  subgrid[0, 2] == word[2] and subgrid[2, 0] == word[0]) or
                 (subgrid[0, 0] == word[2] and subgrid[1, 1] == word[1] and subgrid[2, 2] == word[0] and
                  subgrid[0, 2] == word[0] and subgrid[2, 0] == word[2])))
                # ((subgrid[0, 0] == word[0] and subgrid[2, 2] == word[2]) or ## Look along main diagonals (top-left to bottom-right) for the word
                #  (subgrid[0, 0] == word[2] and subgrid[2, 2] == word[0]) or ## Look along main diagonals (top-left to bottom-right) for the reverse word
                #  (subgrid[0, 2] == word[0] and subgrid[2, 0] == word[2]) or ## Look along anti-diagonals (top-right to bottom-left) for the word
                #  (subgrid[0, 2] == word[2] and subgrid[2, 0] == word[0])))  ## Look along anti-diagonals (top-right to bottom-left) for the reverse word

    for row in range(rows - 2):
        for col in range(cols - 2):
            subgrid = grid[row:row+3, col:col+3]
            if matches_pattern(subgrid):
                pattern_occurrences += 1
                resultGrid[row, col] = subgrid[0, 0]
                resultGrid[row, col+2] = subgrid[0, 2]
                resultGrid[row+1, col+1] = subgrid[1, 1]
                resultGrid[row+2, col] = subgrid[2, 0]
                resultGrid[row+2, col+2] = subgrid[2, 2]

    return resultGrid, pattern_occurrences

def run_b():
    """Run assignment b."""
    ## Read each line and add to list
    lines = get_input(input_filename)

    # Convert to numpy array for easy manipulation
    grid = np.array([list(line) for line in lines])
    print(f"Grid initial: \n{grid}. \nShape: {grid.shape}")
    word = 'SAM'

    resultGrid, word_occurrences = search_pattern_3x3(grid, word)
    print(f"Word: {word}, occurrences: {word_occurrences}, resultGrid: \n{resultGrid}")

## Run program
if __name__ == '__main__':
    print("__START a__")
    run_a()
    print("__START b__")
    run_b()
    print("__FINISHED__")