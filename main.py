import os.path
from plistlib import InvalidFileException
from typing import List


def welcome():
    print("Welcome to CrissCross!")
    word_file = input("Please enter the words file as txt: ")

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

            dict = {
                "word": split[0],
                "clues": split[1:]
            }
            output.append(dict)
    return output




def main():
    word_file = welcome()
    lines = read_file(word_file)


if __name__ == "__main__":
    main()