import os.path
import random

FILLABLE_CELL = "□"
UNUSED_CELL =  "■"
GRID = []
PLACED_WORDS = {}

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
            if len(word) > len(GRID[0]):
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

def select_clues(lines):
    output = []

    for line in lines:
        clues = line.get("clues")
        selected = clues[random.randint(0, len(clues)-1)]

        line["clue"] = selected

        output.append(line)

    return output

def create_grid(size_x, size_y):
    for y in range(size_y):
        row = []
        for x in range(size_x):
            row.append(UNUSED_CELL)
        GRID.append(row)


def grid_to_string():
    output = ""

    for row in GRID:
        for cell in row:
            # center(4) makes every cell occupy exactly four characters
            output += cell.center(4)

        output += "\n"

    return output


def _sort_list(dic):
    return len(dic["word"])


def find_placement(word):
    for placed_word in PLACED_WORDS:
        intersections = find_intersections(placed_word, word)
        random.shuffle(intersections)

        for intersect_pos, intersect_target_pos in intersections:
            new_x, new_y, horizontal = calculate_positions(placed_word, intersect_pos, intersect_target_pos)

            if can_place_word(word, new_x, new_y, horizontal):
                return new_x, new_y, horizontal

    return None


def place_words(lines_selected):
    size_y = len(GRID)
    size_x = len(GRID[0])

    first_word = lines_selected[0].get("word")
    pos_x = (size_x - len(first_word)) // 2
    pos_y = size_y // 2

    place_word(first_word, pos_x, pos_y, horizontal=True, clue=lines_selected[0].get("clue"))
    lines_selected.remove(lines_selected[0])

    # Repeat until all words are placed or no progress is made
    for j in range(100):
        previous_length = len(lines_selected)

        for line in lines_selected.copy():
            word = line.get("word")
            position = find_placement(word)

            # Check if valid position was found
            if position is not None:
                new_x, new_y, horizontal = position

                place_word(word, new_x, new_y, horizontal, clue=line.get("clue"))
                lines_selected.remove(line)

        if not lines_selected:
            break

        # Stop when no progress made
        if len(lines_selected) == previous_length:
            break

    # Report words that could not be placed
    for line in lines_selected:
        print("Could not place:", line.get("word"))


def place_word(word, pos_x, pos_y, horizontal, clue):
    for i in range(len(word)):
        if horizontal:
            GRID[pos_y][pos_x + i] = word[i]
        else:
            GRID[pos_y + i][pos_x] = word[i]

    PLACED_WORDS[word] = {
        "x": pos_x,
        "y": pos_y,
        "horizontal": horizontal,
        "clue": clue,
        "number": None # will be assigned later
    }


def find_intersections(word, word_target):
    # returns intersection positions in format [(pos_word, pos_word_target)]
    intersections = []
    for i in range(len(word)):
        for j in range(len(word_target)):
            if word[i] == word_target[j]:
                intersections.append((i, j))
    return intersections


def calculate_positions(placed_word_str, intersect_placed_word, intersect_new_word):
    placed_word = PLACED_WORDS[placed_word_str]
    x = placed_word["x"]
    y = placed_word["y"]

    if placed_word["horizontal"]:
        new_x = x + intersect_placed_word
        new_y = y - intersect_new_word
        horizontal = False
    else:
        new_x = x - intersect_new_word
        new_y = y + intersect_placed_word
        horizontal = True

    return new_x, new_y, horizontal


def is_empty(pos_x, pos_y):
    size_x = len(GRID[0])
    size_y = len(GRID)

    # Positions outside the grid count as empty
    if pos_x < 0 or pos_x >= size_x:
        return True
    if pos_y < 0 or pos_y >= size_y:
        return True

    return GRID[pos_y][pos_x] == UNUSED_CELL


def can_place_word(word, pos_x, pos_y, horizontal: bool):
    size_x = len(GRID[0])
    size_y = len(GRID)

    # Check minimum word length
    if len(word) < 2:
        return False

    # Check starting position
    if pos_x < 0 or pos_x >= size_x:
        return False
    if pos_y < 0 or pos_y >= size_y:
        return False

    # Chekc if word fits into grid
    if horizontal:
        if pos_x + len(word) > size_x:
            return False
    else:
        if pos_y + len(word) > size_y:
            return False

    # Check if start and end of word are free
    if horizontal:
        if not is_empty(pos_x - 1, pos_y):
            return False
        if not is_empty(pos_x + len(word), pos_y):
            return False
    else:
        if not is_empty(pos_x, pos_y - 1):
            return False
        if not is_empty(pos_x, pos_y + len(word)):
            return False

    intersections = 0
    new_letters = 0

    for c in word:
        cell = GRID[pos_y][pos_x]

        if cell == UNUSED_CELL:
            # Check neighbour cells
            if horizontal:
                if not is_empty(pos_x, pos_y - 1):
                    return False
                if not is_empty(pos_x, pos_y + 1):
                    return False
            else:
                if not is_empty(pos_x - 1, pos_y):
                    return False
                if not is_empty(pos_x + 1, pos_y):
                    return False

            new_letters += 1

        elif cell == c:
            # Prevent overlap in same direction
            if horizontal:
                if not is_empty(pos_x - 1, pos_y):
                    return False
                if not is_empty(pos_x + 1, pos_y):
                    return False
            else:
                if not is_empty(pos_x, pos_y - 1):
                    return False
                if not is_empty(pos_x, pos_y + 1):
                    return False

            intersections += 1

        else:
            # Letters do not match
            return False

        if horizontal:
            pos_x += 1
        else:
            pos_y += 1

    # Word needs an intersection and new letters
    return intersections > 0 and new_letters > 0


def trim_grid():
    global GRID

    # Find min_x, max_x, min_y, max_y
    x_positions = []
    y_positions = []

    for word in PLACED_WORDS:
        x = PLACED_WORDS[word]["x"]
        y = PLACED_WORDS[word]["y"]

        x_positions.append(x)
        y_positions.append(y)

        # Include the ending position of the word
        if PLACED_WORDS[word]["horizontal"]:
            x_positions.append(x + len(word) - 1)
        else:
            y_positions.append(y + len(word) - 1)

    min_x = min(x_positions)
    max_x = max(x_positions)
    min_y = min(y_positions)
    max_y = max(y_positions)

    dim_x = max_x - min_x + 1
    dim_y = max_y - min_y + 1

    NEW_GRID = []

    for y in range(min_y, max_y + 1):
        row = []

        for x in range(min_x, max_x + 1):
            row.append(GRID[y][x])

        NEW_GRID.append(row)

    GRID = NEW_GRID

    # Update word coordinates
    for word in PLACED_WORDS:
        PLACED_WORDS[word]["x"] -= min_x
        PLACED_WORDS[word]["y"] -= min_y


def get_position(item):
    data = item[1]
    return data["y"], data["x"]


def number_words():
    sorted_words = sorted(PLACED_WORDS.items(), key=get_position)

    num = 0
    prev_pos = None

    for word, data in sorted_words:
        position = (data["y"], data["x"])

        if position != prev_pos:
            num+=1

        data["number"] = num
        prev_pos = position


def hide_words():
    for y in range(len(GRID)):
        for x in range(len(GRID[y])):
            if GRID[y][x] != UNUSED_CELL:
                GRID[y][x] = FILLABLE_CELL

    for word in PLACED_WORDS:
        data = PLACED_WORDS[word]
        x = data["x"]
        y = data["y"]
        number = data["number"]
        #zfill places 0 before 0-9 to occupy 2 spaces
        GRID[y][x] = str(number).zfill(2)


def get_number(item):
    data = item[1]
    return data["number"]


def export_puzzle():
    with open("puzzle.txt", "w", encoding="utf-8") as file:
        file.write(grid_to_string())

        sorted_words = sorted(PLACED_WORDS.items(), key=get_number)

        file.write("\nACROSS\n")
        for word, data in sorted_words:
            if data["horizontal"]:
                file.write(f"{data['number']}: {data['clue']} ({len(word)})\n")

        file.write("\nDOWN\n")
        for word, data in sorted_words:
            if not data["horizontal"]:
                file.write(f"{data['number']}: {data['clue']} ({len(word)})\n")


def export_solution():
    with open("solution.txt", "w", encoding="utf-8") as file:
        file.write(grid_to_string())


def main():
    # size doesnt really matter since it will be trimmed down later
    create_grid(1000, 1000)

    word_file = welcome()
    try:
        lines = read_file(word_file)
    except ValueError as error:
        print(f"Invalid input: {error}")
        return
    except OSError as error:
        print(f"Could not read file: {error}")
        return

    lines_selected = select_clues(lines)
    lines_selected.sort(key=_sort_list, reverse=True)
    place_words(lines_selected)
    trim_grid()

    export_solution()

    number_words()
    hide_words()
    export_puzzle()
    print(grid_to_string())


if __name__ == "__main__":
    main()