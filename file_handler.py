from grid import grid_to_string


def read_file(word_file, max_word_length):
    output = []
    words = []
    line_number = 0

    with open(word_file, "r", encoding="utf-8") as file:
        for line in file:
            line_number += 1
            line = line.strip()

            # Skip empty lines
            if not line:
                continue

            # Format: Word;clue1;clue2;...
            split = line.split(";")

            if len(split) < 2:
                raise ValueError(f"Missing clue in line {line_number}")

            word = split[0].strip().upper()

            # Check minimum word length
            if len(word) < 2:
                raise ValueError(f"Word too short in line {line_number}")

            # Check maximum word length
            if len(word) > max_word_length:
                raise ValueError(f"Word too long in line {line_number}")

            # Check if word contains only letters A-Z
            for c in word:
                if c not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                    raise ValueError(f"Invalid word in line {line_number}")

            # Check for duplicate words
            if word in words:
                raise ValueError(f"Duplicate word: {word}")

            # Check clues
            clues = []

            for clue in split[1:]:
                clue = clue.strip()

                if not clue:
                    raise ValueError(f"Empty clue in line {line_number}")

                clues.append(clue)

            dic = {
                "word": word,
                "clues": clues
            }

            output.append(dic)
            words.append(word)

    # Check if file contains any words
    if not output:
        raise ValueError("The input file contains no words")

    return output


def get_number(item):
    data = item[1]
    return data["number"]



def export_puzzle(grid, placed_words):
    with open("puzzle.txt", "w", encoding="utf-8") as file:
        file.write(grid_to_string(grid))

        sorted_words = sorted(placed_words.items(), key=get_number)

        file.write("\nACROSS\n")

        for word, data in sorted_words:
            if data["horizontal"]:
                file.write("%d: %s\n" % (data["number"], data["clue"]))

        file.write("\nDOWN\n")

        for word, data in sorted_words:
            if not data["horizontal"]:
                file.write("%d: %s\n" % (data["number"], data["clue"]))

def export_solution(grid):
    with open("solution.txt", "w", encoding="utf-8") as file:
        file.write(grid_to_string(grid))


