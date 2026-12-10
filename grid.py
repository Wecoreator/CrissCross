FILLABLE_CELL = "□"
UNUSED_CELL =  "■"


def create_grid(size_x, size_y):
    grid = []
    for y in range(size_y):
        row = []
        for x in range(size_x):
            row.append(UNUSED_CELL)
        grid.append(row)
    return grid


def grid_to_string(grid):
    output = ""

    for row in grid:
        for cell in row:
            # center(4) makes every cell occupy exactly four characters
            output += cell.center(4)

        output += "\n"

    return output


def is_empty(grid, pos_x, pos_y):
    size_x = len(grid[0])
    size_y = len(grid)

    # Positions outside the grid count as empty
    if pos_x < 0 or pos_x >= size_x:
        return True
    if pos_y < 0 or pos_y >= size_y:
        return True

    return grid[pos_y][pos_x] == UNUSED_CELL


def trim_grid(grid, placed_words):
    # Find min_x, max_x, min_y, max_y
    x_positions = []
    y_positions = []

    for word in placed_words:
        x = placed_words[word]["x"]
        y = placed_words[word]["y"]

        x_positions.append(x)
        y_positions.append(y)

        # Include the ending position of the word
        if placed_words[word]["horizontal"]:
            x_positions.append(x + len(word) - 1)
        else:
            y_positions.append(y + len(word) - 1)

    min_x = min(x_positions)
    max_x = max(x_positions)
    min_y = min(y_positions)
    max_y = max(y_positions)

    dim_x = max_x - min_x
    dim_y = max_y - min_y

    print(dim_x, dim_y)

    NEW_GRID = []

    for y in range(min_y, max_y + 1):
        row = []

        for x in range(min_x, max_x + 1):
            row.append(grid[y][x])

        NEW_GRID.append(row)

    grid = NEW_GRID

    # Update word coordinates
    for word in placed_words:
        placed_words[word]["x"] -= min_x
        placed_words[word]["y"] -= min_y

    return grid


def hide_words(grid, placed_words):
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] != UNUSED_CELL:
                grid[y][x] = FILLABLE_CELL

    for word in placed_words:
        data = placed_words[word]
        x = data["x"]
        y = data["y"]
        number = data["number"]
        #zfill places 0 before 0-9 to occupy 2 spaces
        grid[y][x] = str(number).zfill(2)


