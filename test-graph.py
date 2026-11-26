class Color():
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    BOLD = "\033[1m"
    RESET = "\033[0m"
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"

def draw_top(row: list[int]) -> None:
    for cell in row:
        num = int(cell, 16)

        # First Part
        if (num & 0b1000) == 0b1000:
            print("⡶", end="")
        else:
            print("⠶", end="")

        # Second Part
        # Redundant, but is good to confirm that is actually correct
        if (num & 0b0001) == 0b0001:
            print("⠶", end="")
        else:
            print(" ", end="")

        # Third Part
        if (num & 0b0010) == 0b0010:
            print("⢶", end="")
        else:
            print("⠶", end="")
    print()


def draw_middle(row: list[int]) -> None:
    for cell in row:
        num = int(cell, 16)

        # First Part
        if (num & 0b1000) == 0b1000: # If the WEST bit is active
            print("⡇", end="")
        else:
            print(" ", end="")

        # Second Part
        # print(f"{Color.GREEN}{cell}{Color.RED}", end="")
        if num == 15:
            print(f"{Color.YELLOW}●{Color.RED}", end="")
        else:
            print(" ", end="")

        # Third Part
        if (num & 0b0010) == 0b0010: # If the EAST bit is active
            print("⢸", end="")
        else:
            print(" ", end="")
    print()

def draw_bottom(current_row: int, next_row: int) -> None:
    for index, cell in enumerate(current_row):
        num = int(cell, 16)
        next_num = int(next_row[index], 16)

        ## First part
        if (num & 0b1100) == 0b1100 and (next_num & 0b1001) == 0b1001:
            print("⡷", end="")
        elif (num & 0b1000) == 0b1000 and not (num & 0b0100) == 0b0100 and (next_num & 0b1000) == 0b1000 and not (next_num & 0b0001) == 0b0001:
            print("⡇", end="")
        elif (num & 0b0100) == 0b0100 and not (num & 0b1000) == 0b1000 and (next_num & 0b0001) == 0b0001 and not (next_num & 0b1000) == 0b1000:
            print("⠶", end="")
        elif not (num & 0b1000) == 0b1000 and not (num & 0b0100) == 0b0100 and not (next_num & 0b1000) == 0b1000 and not (next_num & 0b0001) == 0b0001:
            print(" ", end="")
        elif (num & 0b0100) == 0b0100 and not (num & 0b1000) == 0b1000 and (next_num & 0b1001) == 0b1001:
            print("⡶", end="")
        elif not (num & 0b0100) == 0b0100 and not (num & 0b1000) == 0b1000 and (next_num & 0b1000) == 0b1000 and not (next_num & 0b0001) == 0b1001:
            print("⡆", end="")
        elif not (num & 0b0100) == 0b0100 and (num & 0b1000) == 0b1000 and not (next_num & 0b1000) == 0b1000 and not (next_num & 0b0001) == 0b0001:
            print("⠇", end="")
        elif (num & 0b1100) == 0b1100 and (next_num & 0b0001) == 0b0001 and not (next_num & 0b1000) == 0b1000:
            print("⠷", end="")
        else:
            print("A", end="")

        ## Second part
        if (num & 0b0100) == 0b0100 and (next_num & 0b0001) == 0b0001:
            print("⠶", end="")
        elif not (num & 0b0100) == 0b0100 and not (next_num & 0b0001) == 0b0001:
            print(" ", end="")
        else:
            print("B", end="")

        ## Third part
        if (num & 0b0110) == 0b0110 and (next_num & 0b1010) == 0b1010:
            print("⢾", end="")
        elif (num & 0b0100) == 0b0100 and not (num & 0b0010) == 0b0010 and (next_num & 0b0001) == 0b0001 and not (next_num & 0b0010) == 0b0010:
            print("⠶", end="")
        elif (num & 0b0100) == 0b0100 and not (num & 0b0010) == 0b0010 and (next_num & 0b0011) == 0b0011:
            print("⢶", end="")
        elif (num & 0b0110) == 0b0110 and (next_num & 0b0001) == 0b0001 and not (next_num & 0b0010) == 0b0010:
            print("⠾", end="")
        elif not (num & 0b0010) == 0b0010 and not (num & 0b0100) == 0b0100 and (next_num & 0b0010) == 0b0010 and not (next_num & 0b0001) == 0b0001:
            print("⢰", end="")
        elif (num & 0b0010) == 0b0010 and not (num & 0b0100) == 0b0100 and (next_num & 0b0010) == 0b0010 and not (next_num & 0b0001) == 0b0001:
            print("⢸", end="")
        elif (num & 0b0010) == 0b0010 and not (num & 0b0100) == 0b0100 and not (next_num & 0b0010) == 0b0010 and not (next_num & 0b0001) == 0b0001:
            print("⠸", end="")
        elif (num & 0b0110) == 0b0110 and (next_num & 0b0011) == 0b0011:
            print("⢾", end="")
        elif not (num & 0b0110) == 0b0110 and not (next_num & 0b0011) == 0b0011:
            print(" ", end="")
        else:
            print("C", end="")
    print()

def draw_last_bottom(row: int) -> None:
    for cell in row:
        num = int(cell, 16)

        # First part
        if (num & 0b1000) == 0b1000:
            print("⠷", end="")
        else:
            print("⠶", end="")

        # Second part
        # Redundant, but is good to confirm that is actually correct
        if (num & 0b0100) == 0b0100:
            print("⠶", end="")
        else:
            print("B", end="")

        # Third part
        if (num & 0b0010) == 0b0010:
            print("⠾", end="")
        else:
            print("⠶", end="")
    print()

def draw_maze(grid: list[list[int]]) -> None:
    draw_top(grid[0]) # Drawing the top only of the first row
    for index, row in enumerate(grid[:-1]):
        draw_middle(row)
        draw_bottom(row, grid[index+1])
    draw_middle(grid[len(grid) - 1])
    draw_last_bottom(grid[len(grid) - 1])


def main() -> None:
    grid = [
        ["9", "1", "3", "9", "5", "5", "1", "1", "1", "1", "5", "5", "5", "5", "1", "5", "5", "1", "5", "3", "9", "5", "1", "5", "3"],
        ["a", "c", "2", "a", "9", "1", "0", "2", "8", "2", "9", "1", "1", "3", "8", "5", "5", "6", "9", "2", "c", "3", "a", "9", "2"],
        ["8", "1", "4", "4", "0", "2", "a", "a", "c", "4", "2", "a", "c", "2", "a", "9", "1", "3", "8", "4", "5", "2", "a", "8", "6"],
        ["a", "8", "1", "1", "6", "a", "a", "8", "5", "5", "2", "8", "1", "2", "c", "0", "0", "2", "8", "1", "3", "8", "6", "8", "3"],
        ["8", "6", "8", "6", "9", "6", "8", "4", "5", "1", "4", "2", "a", "8", "3", "8", "6", "8", "4", "6", "c", "6", "9", "4", "2"],
        ["8", "1", "2", "9", "4", "1", "4", "3", "9", "4", "3", "a", "8", "2", "8", "4", "5", "2", "9", "5", "5", "3", "8", "1", "2"],
        ["8", "4", "4", "6", "9", "4", "3", "a", "8", "5", "2", "c", "2", "c", "4", "5", "1", "2", "a", "9", "5", "2", "8", "6", "a"],
        ["a", "9", "5", "1", "2", "9", "2", "c", "2", "f", "8", "1", "6", "f", "f", "f", "a", "a", "c", "2", "9", "6", "8", "5", "2"],
        ["8", "4", "1", "6", "c", "2", "8", "5", "2", "f", "c", "4", "1", "5", "7", "f", "8", "2", "9", "2", "8", "5", "4", "5", "2"],
        ["8", "1", "4", "5", "3", "a", "c", "5", "6", "f", "f", "f", "a", "f", "f", "f", "8", "6", "a", "a", "8", "1", "5", "3", "a"],
        ["8", "4", "1", "1", "2", "8", "1", "3", "9", "1", "3", "f", "a", "f", "d", "5", "0", "3", "c", "2", "a", "c", "1", "0", "2"],
        ["8", "1", "2", "a", "8", "2", "a", "c", "6", "c", "2", "f", "a", "f", "f", "f", "a", "c", "5", "4", "6", "9", "2", "a", "a"],
        ["a", "a", "a", "a", "a", "8", "4", "5", "3", "9", "4", "3", "c", "1", "1", "1", "4", "1", "3", "9", "5", "6", "a", "a", "a"],
        ["8", "6", "8", "2", "c", "4", "5", "3", "c", "4", "3", "c", "3", "c", "6", "c", "3", "a", "8", "2", "9", "1", "6", "c", "2"],
        ["8", "3", "a", "c", "1", "1", "1", "4", "5", "1", "6", "9", "2", "9", "1", "5", "2", "8", "6", "a", "8", "6", "9", "5", "6"],
        ["8", "2", "c", "3", "8", "6", "8", "1", "5", "4", "1", "6", "c", "4", "2", "9", "2", "a", "9", "6", "8", "5", "6", "9", "3"],
        ["8", "2", "9", "4", "2", "9", "6", "8", "1", "1", "4", "1", "1", "3", "8", "4", "4", "4", "2", "9", "4", "5", "5", "2", "a"],
        ["a", "c", "6", "9", "4", "4", "3", "a", "a", "8", "3", "a", "a", "8", "4", "1", "3", "9", "2", "c", "3", "9", "3", "8", "2"],
        ["8", "3", "9", "4", "5", "3", "a", "8", "2", "c", "4", "6", "8", "4", "5", "6", "8", "2", "8", "1", "2", "a", "a", "8", "2"],
        ["c", "4", "4", "5", "5", "6", "c", "6", "c", "5", "5", "5", "4", "5", "5", "5", "4", "6", "c", "4", "4", "6", "c", "4", "6"],
    ]

    # grid: list[list[str]] = [
    #     ['d', '5', '3', '9', '5', '5', '3', '9', '5', '3'],
    #     ['9', '3', 'c', '6', 'd', '3', 'c', '6', 'b', 'a'],
    #     ['a', 'c', '5', '3', '9', '2', '9', '5', '2', 'a'],
    #     ['a', 'd', '5', '4', '6', 'e', 'c', '3', 'c', '6'],
    #     ['a', '9', '5', '5', '5', '1', '3', 'a', 'd', '3'],
    #     ['8', '6', '9', '3', '9', '6', 'e', 'a', '9', '2'],
    #     ['c', '5', '6', 'a', 'c', '5', '3', 'c', '6', 'a'],
    #     ['9', '7', '9', '6', 'd', '3', 'c', '5', '5', '6'],
    #     ['a', '9', '6', '9', '5', '4', '5', '5', '3', 'b'],
    #     ['c', '4', '5', '6', 'd', '5', '5', '5', '4', '6'],
    # ]

    print(Color.RED, end="")
    draw_maze(grid)
    print(Color.RESET)


if __name__ == "__main__":
    main()
