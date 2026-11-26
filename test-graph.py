class Color():
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

class Wall():
    HOR = "═"
    VER = "║"
    CORNER_0 = "╔"
    CORNER_1 = "╗"
    CORNER_2 = "╝"
    CORNER_3 = "╚"
    RIGHT = "╠"
    LEFT = "╣"
    TOP = "╩"
    DOWN = "╦"
    CROSS = "╬"
    SPACE = " "

class Wall_Braille():
    # HOR = "\u2836"
    HOR = "⠶"

    # HOR_T = "\u2809"
    HOR_T = "⠉"
    # HOR_T = "⠛"

    # HOR_D = "\u28C0"
    HOR_D = "⣀"
    # HOR_D = "⣤"

    # VER_L = "\u2847"
    VER_L = "⡇"

    # VER_R = "\u28B8"
    VER_R = "⢸"
    

    # CORNER_0 = "\u284F"
    # CORNER_1 = "\u28B6"
    # CORNER_2 = "\u283E"

def print_square() -> None:
    print(Color.RED, end="")
    print(f"{Wall.CORNER_0}{Wall.HOR}{Wall.CORNER_1}")
    print(f"{Wall.RIGHT}■{Wall.LEFT}")
    print(f"{Wall.CORNER_3}{Wall.HOR}{Wall.CORNER_2}")
    print("---------")
    print(f"{Wall_Braille.HOR_D}{Wall_Braille.HOR_D}{Wall_Braille.HOR_D}{Wall_Braille.HOR_D}{Wall_Braille.HOR_D}{Wall_Braille.HOR_D}")
    print(f"{Wall_Braille.VER_L}{Color.GREEN}■{Color.RED}{Wall_Braille.VER_R}{Wall_Braille.VER_L}{Color.GREEN}■{Color.RED}{Wall_Braille.VER_R}")
    print(f"{Wall_Braille.VER_L}{Color.GREEN}■{Wall.SPACE}{Wall.SPACE}■{Color.RED}{Wall_Braille.VER_R}")
    print(f"{Wall_Braille.HOR_T}{Wall_Braille.HOR_T}{Wall_Braille.HOR_T}{Wall_Braille.HOR_T}{Wall_Braille.HOR_T}{Wall_Braille.HOR_T}")
    print(Color.RESET, end="")

def draw_row_cells(walls: list[int]) -> None:
    for cell in walls:
        if (cell & 0b0001) == 0b0001: # If the NORTH bit is active
            for _ in range(3):
                print(f"{Wall_Braille.HOR_D}", end="")
        else:
            print("   ", end="")
    print()
    for cell in walls:
        if (cell & 0b1000) == 0b1000: # If the WEST bit is active
            print(f"{Wall_Braille.VER_L}", end="")
        else:
            print(" ", end="")
        print(" ", end="")
        if (cell & 0b0010) == 0b0010: # If the EAST bit is active
            print(f"{Wall_Braille.VER_R}", end="")
        else:
            print(" ", end="")
    print()
    for cell in walls:
        if (cell & 0b0100) == 0b0100: # If the SOUTH bit is active
            for _ in range(3):
                print(f"{Wall_Braille.HOR_T}", end="")
        else:
            print("   ", end="")
    print()


def draw_top(row: list[int]) -> None:
    # print("⡶⠶⢶⡶⠶⢶⡶⠶⢶")
    for cell in row:
        num = int(cell, 16)

        if (num & 0b1000) == 0b1000:
            print("⡶", end="")
        else:
            print("⠶", end="")

        # Redundant, but is good to confirm that is actually correct
        if (num & 0b0001) == 0b0001:
            print("⠶", end="")
        else:
            print(" ", end="")

        if (num & 0b0010) == 0b0010:
            print("⢶", end="")
        else:
            print("⠶", end="")
    print()


def draw_middle(row: list[int]) -> None:
    # print("⡇ ⢸⡇ ⢸⡇ ⢸")
    for cell in row:
        num = int(cell, 16)

        if (num & 0b1000) == 0b1000: # If the WEST bit is active
            print("⡇", end="")
        else:
            print(" ", end="")

        print(cell, end="")

        if (num & 0b0010) == 0b0010: # If the EAST bit is active
            print("⢸", end="")
        else:
            print(" ", end="")
    print()

def draw_bottom(current_row: int, next_row: int) -> None:
    # print("⡷ ⡇ ⠶ ⡶ ⡆ ⠇ ⠷")
    # print("⠶ ")
    # print("⢾ ⠶ ⢶ ⢸ ⠾ ⢰ ⡇ ⠸ ")

    # print("⡶⠶⢶⡶⠶⠾⠇ ⢸   ⡷")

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
        else:
            if index == (len(current_row) - 1):
                if (num & 0b0010) == 0b0010 and not (num & 0b0100) == 0b0100 and (next_num & 0b0010) == 0b0010 and not (next_num & 0b0001) == 0b0001:
                    print("⢸", end="")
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
    # for row in grid:
    #     for column in row:
    #         print(f"{column} decimal equivalent is {int(column, 16)}")
    draw_top(grid[0]) # Drawing the top only of the first row
    for index, row in enumerate(grid[:-1]):
        draw_middle(row)
        # for cell in walls:
        #     if (cell & 0b1000) == 0b1000: # If the WEST bit is active
        #         print(f"{Wall_Braille.VER_L}", end="")
        #     else:
        #         print(" ", end="")
        #     print(" ", end="")
        #     if (cell & 0b0010) == 0b0010: # If the EAST bit is active
        #         print(f"{Wall_Braille.VER_R}", end="")
        #     else:
        #         print(" ", end="")
        # print()
        draw_bottom(row, grid[index+1])
    # draw_middle(grid[1])
        # for cell in walls:
        #     if (cell & 0b0100) == 0b0100: # If the SOUTH bit is active
        #         for _ in range(3):
        #             print(f"{Wall_Braille.HOR_T}", end="")
        #     else:
        #         print("   ", end="")
        # print()
    draw_middle(grid[len(grid) - 1])
    draw_last_bottom(grid[len(grid) - 1])


def main() -> None:
    # grid = [
    #     ["9", "1", "3", "9", "5", "5", "1", "1", "1", "1", "5", "5", "5", "5", "1", "5", "5", "1", "5", "3", "9", "5", "1", "5", "3"],
    #     ["a", "c", "2", "a", "9", "1", "0", "2", "8", "2", "9", "1", "1", "3", "8", "5", "5", "6", "9", "2", "c", "3", "a", "9", "2"],
    #     ["8", "1", "4", "4", "0", "2", "a", "a", "c", "4", "2", "a", "c", "2", "a", "9", "1", "3", "8", "4", "5", "2", "a", "8", "6"],
    #     ["a", "8", "1", "1", "6", "a", "a", "8", "5", "5", "2", "8", "1", "2", "c", "0", "0", "2", "8", "1", "3", "8", "6", "8", "3"],
    #     ["8", "6", "8", "6", "9", "6", "8", "4", "5", "1", "4", "2", "a", "8", "3", "8", "6", "8", "4", "6", "c", "6", "9", "4", "2"],
    #     ["8", "1", "2", "9", "4", "1", "4", "3", "9", "4", "3", "a", "8", "2", "8", "4", "5", "2", "9", "5", "5", "3", "8", "1", "2"],
    #     ["8", "4", "4", "6", "9", "4", "3", "a", "8", "5", "2", "c", "2", "c", "4", "5", "1", "2", "a", "9", "5", "2", "8", "6", "a"],
    #     ["a", "9", "5", "1", "2", "9", "2", "c", "2", "f", "8", "1", "6", "f", "f", "f", "a", "a", "c", "2", "9", "6", "8", "5", "2"],
    #     ["8", "4", "1", "6", "c", "2", "8", "5", "2", "f", "c", "4", "1", "5", "7", "f", "8", "2", "9", "2", "8", "5", "4", "5", "2"],
    #     ["8", "1", "4", "5", "3", "a", "c", "S", "6", "f", "f", "f", "a", "f", "f", "f", "8", "6", "a", "a", "8", "1", "5", "3", "a"],
    #     ["8", "4", "1", "1", "2", "8", "1", "3", "9", "1", "3", "f", "a", "f", "d", "5", "0", "3", "c", "2", "a", "c", "l", "0", "2"],
    #     ["8", "1", "2", "a", "8", "2", "a", "c", "6", "c", "2", "f", "a", "f", "f", "f", "a", "c", "5", "4", "6", "9", "2", "a", "a"],
    #     ["a", "a", "a", "a", "a", "8", "4", "5", "3", "9", "4", "3", "c", "1", "1", "1", "4", "1", "3", "9", "5", "6", "a", "a", "a"],
    #     ["8", "6", "8", "2", "c", "4", "5", "3", "c", "4", "3", "c", "3", "c", "6", "c", "3", "a", "8", "2", "9", "1", "6", "c", "2"],
    #     ["8", "3", "a", "c", "1", "1", "1", "4", "5", "1", "6", "9", "2", "9", "1", "5", "2", "8", "6", "a", "8", "6", "9", "5", "6"],
    #     ["8", "2", "c", "3", "8", "6", "8", "1", "5", "4", "1", "6", "c", "4", "2", "9", "2", "a", "9", "6", "8", "5", "6", "9", "3"],
    #     ["8", "2", "9", "4", "2", "9", "6", "8", "1", "1", "4", "1", "1", "3", "8", "4", "4", "4", "2", "9", "4", "5", "5", "2", "a"],
    #     ["a", "c", "6", "9", "4", "4", "3", "a", "a", "8", "3", "a", "a", "8", "4", "1", "3", "9", "2", "c", "3", "9", "3", "8", "2"],
    #     ["8", "3", "9", "4", "5", "3", "a", "8", "2", "c", "4", "6", "8", "4", "5", "6", "8", "2", "8", "1", "2", "a", "a", "8", "2"],
    #     ["c", "4", "4", "5", "5", "6", "c", "6", "c", "5", "5", "5", "4", "5", "5", "5", "4", "6", "c", "4", "4", "6", "c", "4", "6"],
    # ]

    grid: list[list[str]] = [
        ['d', '5', '3', '9', '5', '5', '3', '9', '5', '3'],
        ['9', '3', 'c', '6', 'd', '3', 'c', '6', 'b', 'a'],
        ['a', 'c', '5', '3', '9', '2', '9', '5', '2', 'a'],
        ['a', 'd', '5', '4', '6', 'e', 'c', '3', 'c', '6'],
        ['a', '9', '5', '5', '5', '1', '3', 'a', 'd', '3'],
        ['8', '6', '9', '3', '9', '6', 'e', 'a', '9', '2'],
        ['c', '5', '6', 'a', 'c', '5', '3', 'c', '6', 'a'],
        ['9', '7', '9', '6', 'd', '3', 'c', '5', '5', '6'],
        ['a', '9', '6', '9', '5', '4', '5', '5', '3', 'b'],
        ['c', '4', '5', '6', 'd', '5', '5', '5', '4', '6'],
    ]

    print(Color.RED, end="")
    draw_maze(grid)
    print(Color.RESET)


if __name__ == "__main__":
    main()
