import os.path

from generator import select_clues, _sort_list, place_words, number_words
from grid import create_grid, trim_grid, hide_words, grid_to_string
from file_handler import read_file, export_solution, export_puzzle

def welcome():
    print("Welcome to CrissCross!")
    #TODO: word_file = input("Please enter the words file as txt: ")
    word_file = "words.txt"

    if not os.path.isfile(word_file):
        print(f"The input {word_file} is not a file")
        exit(-1)
    return word_file

def main():
    grid = create_grid(1000, 1000)

    # Dictionary containing all successfully placed words.
    # Each key is a word, and it's value is another dict:
    # x: starting x cord of the word
    # y: starting y cord of the word
    # horizontal: True for across, false for down
    # clue: randomly selected clue
    # number: crossword clue number displayed for clue/tip
    #
    # The dictionary allows direct access to each words position, orientation and clue.
    placed_words = {}

    word_file = welcome()

    try:
        lines = read_file(word_file, len(grid[0]))
    except ValueError as error:
        print(f"Invalid input: {error}")
        return
    except OSError as error:
        print(f"Could not read file: {error}")
        return

    lines_selected = select_clues(lines)
    lines_selected.sort(key=_sort_list, reverse=True)

    place_words(grid, placed_words, lines_selected)
    grid = trim_grid(grid, placed_words)

    export_solution(grid)

    number_words(placed_words)
    hide_words(grid, placed_words)
    export_puzzle(grid, placed_words)

    print(grid_to_string(grid))


if __name__ == "__main__":
    main()
