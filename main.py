import os.path
from plistlib import InvalidFileException
import random
from typing import List

EMPTY_CELL = "■"
GRID = []

def welcome():
    print("Welcome to CrissCross!")
    #TODO: word_file = input("Please enter the words file as txt: ")
    word_file = "words.txt"

    if not os.path.isfile(word_file):
        print(f"The input {word_file} is not a file")
        exit(-1)
    return word_file

def read_file(word_file):
    output = []
    with open(word_file, "r") as file:
        for line in file:
            # Remove \n at end
            line = line.rstrip()
            # Format: Word;clue1;clue2;...
            split = line.split(";")

            if len(split) < 2:
                print("Each line needs at least the word and a clue!")
                raise InvalidFileException

            dic = {
                "word": split[0],
                "clues": split[1:]
            }
            output.append(dic)
    return output


def select_clues(lines):
    output = []
    for line in lines:
        clues = line.get("clues")
        selected = clues[random.randint(0, len(clues)-1)]
        line["clues"] = selected
        output.append(line)
    return output


def create_grid(size_x, size_y):
    for y in range(size_y):
        row = []
        for x in range(size_x):
            row.append(EMPTY_CELL)
        GRID.append(row)


def display_grid():
    for row in GRID:
        for cell in row:
            # without end=" " it would use new line as end
            print(cell, end=" ")
        # new line
        print()


def _sort_list(dic):
    return len(dic["word"])


def place_words(lines_selected):
    size_y = len(GRID)
    size_x = len(GRID[0])
    first_word = lines_selected[0].get("word")
    pos_x = size_x // 2 - len(first_word) // 2
    pos_y = size_y // 2
    place_word(first_word, pos_x, pos_y, horizontal=False)


def place_word(word, pos_x, pos_y, horizontal: bool):
    for c in word:
        GRID[pos_y][pos_x] = c
        if horizontal:
            pos_x += 1
        else:
            pos_y += 1

def main():
    create_grid(20, 20)

    word_file = welcome()
    lines = read_file(word_file)
    lines_selected = select_clues(lines)
    lines_selected.sort(key=_sort_list, reverse=True)
    place_words(lines_selected)
    display_grid()


if __name__ == "__main__":
    main()