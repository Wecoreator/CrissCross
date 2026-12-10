import random

from grid import is_empty, UNUSED_CELL


def select_clues(lines):
    output = []

    for line in lines:
        clues = line.get("clues")
        selected = clues[random.randint(0, len(clues)-1)]

        line["clue"] = selected

        output.append(line)

    return output

def _sort_list(dic):
    return len(dic["word"])


def find_placement(grid, placed_words, word):
    for placed_word in placed_words:
        intersections = find_intersections(placed_word, word)

        # randomly shuffles a list
        random.shuffle(intersections)

        for intersect_pos, intersect_target_pos in intersections:
            new_x, new_y, horizontal = calculate_positions(placed_words, placed_word, intersect_pos, intersect_target_pos)

            if can_place_word(grid, word, new_x, new_y, horizontal):
                return new_x, new_y, horizontal

    return None


def place_words(grid, placed_words, lines_selected):
    size_y = len(grid)
    size_x = len(grid[0])

    first_word = lines_selected[0].get("word")
    pos_x = (size_x - len(first_word)) // 2
    pos_y = size_y // 2

    place_word(grid, placed_words, first_word, pos_x, pos_y, horizontal=True, clue=lines_selected[0].get("clue"))
    lines_selected.remove(lines_selected[0])

    # Repeat until all words are placed or no progress is made
    for j in range(100):
        previous_length = len(lines_selected)

        for line in lines_selected.copy():
            word = line.get("word")
            position = find_placement(grid, placed_words, word)

            # Check if valid position was found
            if position is not None:
                new_x, new_y, horizontal = position

                place_word(grid, placed_words, word, new_x, new_y, horizontal, clue=line.get("clue"))
                lines_selected.remove(line)

        if not lines_selected:
            break

        # Stop when no progress made
        if len(lines_selected) == previous_length:
            break

    # Report words that could not be placed
    for line in lines_selected:
        print("Could not place:", line.get("word"))


def place_word(grid, placed_words, word, pos_x, pos_y, horizontal, clue):
    for i in range(len(word)):
        if horizontal:
            grid[pos_y][pos_x + i] = word[i]
        else:
            grid[pos_y + i][pos_x] = word[i]

    placed_words[word] = {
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


def calculate_positions(placed_words, placed_word_str, intersect_placed_word, intersect_new_word):
    placed_word = placed_words[placed_word_str]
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


def can_place_word(grid, word, pos_x, pos_y, horizontal: bool):
    size_x = len(grid[0])
    size_y = len(grid)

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
        if not is_empty(grid, pos_x - 1, pos_y):
            return False
        if not is_empty(grid, pos_x + len(word), pos_y):
            return False
    else:
        if not is_empty(grid, pos_x, pos_y - 1):
            return False
        if not is_empty(grid, pos_x, pos_y + len(word)):
            return False

    intersections = 0
    new_letters = 0

    for c in word:
        cell = grid[pos_y][pos_x]

        if cell == UNUSED_CELL:
            # Check neighbour cells
            if horizontal:
                if not is_empty(grid, pos_x, pos_y - 1):
                    return False
                if not is_empty(grid, pos_x, pos_y + 1):
                    return False
            else:
                if not is_empty(grid, pos_x - 1, pos_y):
                    return False
                if not is_empty(grid, pos_x + 1, pos_y):
                    return False

            new_letters += 1

        elif cell == c:
            # Prevent overlap in same direction
            if horizontal:
                if not is_empty(grid, pos_x - 1, pos_y):
                    return False
                if not is_empty(grid, pos_x + 1, pos_y):
                    return False
            else:
                if not is_empty(grid, pos_x, pos_y - 1):
                    return False
                if not is_empty(grid, pos_x, pos_y + 1):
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


def get_position(item):
    data = item[1]
    return data["y"], data["x"]


def number_words(placed_words):
    sorted_words = sorted(placed_words.items(), key=get_position)

    num = 0
    prev_pos = None

    for word, data in sorted_words:
        position = (data["y"], data["x"])

        if position != prev_pos:
            num+=1

        data["number"] = num
        prev_pos = position


