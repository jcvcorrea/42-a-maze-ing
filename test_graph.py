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


class Direction():
    UP = 0b0001
    RIGHT = 0b0010
    DOWN = 0b0100
    LEFT = 0b1000


def check_up(cell: int) -> bool:
    return (cell & Direction.UP) == Direction.UP


def check_right(cell: int) -> bool:
    return (cell & Direction.RIGHT) == Direction.RIGHT


def check_down(cell: int) -> bool:
    return (cell & Direction.DOWN) == Direction.DOWN


def check_left(cell: int) -> bool:
    return (cell & Direction.LEFT) == Direction.LEFT


def draw_top(row: list[int | str]) -> None:
    print("⢰", end="")
    for cell in row:
        if isinstance(cell, str):
            num = int(cell, 16)
        else:
            num = cell

        if num == 16 or num == 17:
            num = 0

        if num < 0 or num > 0b1111:
            print(f"{Color.GREEN}XXX{Color.RED}", end="")
            continue

        if check_left(num) and check_up(num):
            print("⡶", end="")
        elif check_left(num) and not check_up(num):
            print("⡆", end="")
        else:
            print("⠶", end="")

        if check_up(num):
            print("⠶", end="")
        else:
            print(" ", end="")

        if check_right(num) and check_up(num):
            print("⢶", end="")
        elif check_right(num) and not check_up(num):
            print("⢰", end="")
        else:
            print("⠶", end="")
    print("⡆")


def draw_middle(row: list[int | str]) -> None:
    print("⢸", end="")
    for cell in row:
        if isinstance(cell, str):
            num = int(cell, 16)
        else:
            num = cell

        if num == 16:
            print(f"{Color.YELLOW} ● {Color.RED}", end="")
            continue

        if num == 17:
            print(f"{Color.GREEN} ● {Color.RED}", end="")
            continue

        if num < 0 or num > 0b1111:
            print(f"{Color.GREEN}{num:03d}{Color.RED}", end="")
            continue

        if check_left(num):
            print("⡇", end="")
        else:
            print(" ", end="")

        # if num == 15:
        #     print(f"{Color.YELLOW}●{Color.RED}", end="")
        # else:
        print(f"{Color.BLUE}{num:x}{Color.RED}", end="")
            # print(" ", end="")

        if check_right(num):
            print("⢸", end="")
        else:
            print(" ", end="")
    print("⡇")


def draw_bottom(
        current_row: list[int | str],
        next_row: list[int | str]) -> None:
    print("⢸", end="")
    for index, cell in enumerate(current_row):
        if isinstance(cell, str):
            num = int(cell, 16)
        else:
            num = cell

        if num == 16 or num == 17:
            num = 0

        if num < 0 or num > 0b1111:
            print(f"{Color.GREEN}XXX{Color.RED}", end="")
            continue

        next_cell = next_row[index]
        if isinstance(next_cell, str):
            next_num = int(next_cell, 16)
        else:
            next_num = next_cell

        if next_num == 16 or next_num == 17:
            next_num = 0

        if (num & 0b1100) == 0b1100 and (next_num & 0b1001) == 0b1001:
            print("⡷", end="")
        elif (
            check_left(num) and not check_down(num)
            and check_left(next_num) and not check_up(next_num)
        ):
            print("⡇", end="")
        elif (
            check_down(num) and not check_left(num)
            and check_up(next_num) and not check_left(next_num)
        ):
            print("⠶", end="")
        elif (
            not check_left(num) and not check_down(num)
            and not check_left(next_num) and not check_up(next_num)
        ):
            print(" ", end="")
        elif (
            check_down(num) and not check_left(num)
            and (next_num & 0b1001) == 0b1001
        ):
            print("⡶", end="")
        elif (
            not check_down(num) and not check_left(num)
            and check_left(next_num) and not check_up(next_num)
        ):
            print("⡆", end="")
        elif (
            not check_down(num) and check_left(num)
            and not check_left(next_num) and not check_up(next_num)
        ):
            print("⠇", end="")
        elif (
            (num & 0b1100) == 0b1100 and check_up(next_num)
            and not check_left(next_num)
        ):
            print("⠷", end="")
        elif not (num & 0b1100) == 0b1100 and (next_num & 0b1001) == 0b1001:
            print("⡤", end="")
        elif (num & 0b1100) == 0b1100 and not (next_num & 0b1001) == 0b1001:
            print("⠓", end="")
        else:
            print("A", end="")

        if check_down(num) and check_up(next_num):
            print("⠶", end="")
        elif not check_down(num) and not check_up(next_num):
            print(" ", end="")
        elif not check_down(num) and check_up(next_num):
            print("⠤", end="")
        elif check_down(num) and not check_up(next_num):
            print("⠒", end="")
        else:
            print("B", end="")

        if (num & 0b0110) == 0b0110 and (next_num & 0b1010) == 0b1010:
            print("⢾", end="")
        elif (
            check_down(num) and not check_right(num)
            and check_up(next_num) and not check_right(next_num)
        ):
            print("⠶", end="")
        elif (
            check_down(num) and not check_right(num)
            and (next_num & 0b0011) == 0b0011
        ):
            print("⢶", end="")
        elif (
            (num & 0b0110) == 0b0110 and check_up(next_num)
            and not check_right(next_num)
        ):
            print("⠾", end="")
        elif (
            not check_right(num) and not check_down(num)
            and check_right(next_num) and not check_up(next_num)
        ):
            print("⢰", end="")
        elif (
            check_right(num) and not check_down(num)
            and check_right(next_num) and not check_up(next_num)
        ):
            print("⢸", end="")
        elif (
            check_right(num) and not check_down(num)
            and not check_right(next_num) and not check_up(next_num)
        ):
            print("⠸", end="")
        elif (
            (num & 0b0110) == 0b0110 and (next_num & 0b0011) == 0b0011
        ):
            print("⢾", end="")
        elif (
            not (num & 0b0110) == 0b0110
            and not (next_num & 0b0011) == 0b0011
        ):
            print(" ", end="")
        elif not (num & 0b0110) == 0b0110 and (next_num & 0b0011) == 0b0011:
            print("⢤", end="")
        elif (num & 0b0110) == 0b0110 and not (next_num & 0b0011) == 0b0011:
            print("⠚", end="")
        else:
            print("C", end="")
    print("⡇")


def draw_last_bottom(row: list[int | str]) -> None:
    print("⠸", end="")
    for cell in row:
        if isinstance(cell, str):
            num = int(cell, 16)
        else:
            num = cell

        if num == 16 or num == 17:
            num = 0

        if num < 0 or num > 0b1111:
            print(f"{Color.GREEN}XXX{Color.RED}", end="")
            continue

        if check_left(num):
            print("⠷", end="")
        else:
            print("⠶", end="")

        if check_down(num):
            print("⠶", end="")
        else:
            print("B", end="")

        if check_right(num):
            print("⠾", end="")
        else:
            print("⠶", end="")
    print("⠇")


def draw_maze(grid: list[list[int | str]]) -> None:
    print(Color.RED, end="")
    draw_top(grid[0])
    for index, row in enumerate(grid[:-1]):
        draw_middle(row)
        draw_bottom(row, grid[index+1])
    draw_middle(grid[len(grid) - 1])
    draw_last_bottom(grid[len(grid) - 1])
    print(Color.RESET)


def draw_maze_with_snake(grid: list[list[int | str]], snake_body: list[tuple[int, int]]) -> None:
    grid_copy = grid
    for coord in snake_body:
        if coord == snake_body[-1]:
            grid_copy[coord[1]][coord[0]] = 17
        else:
            grid_copy[coord[1]][coord[0]] = 16
    draw_maze(grid_copy)


def main() -> None:
    grid: list[list[int | str]] = [
        ['d', '5', '3', '9', '5', '5', '3', '9', '5',  10],
        ['9', '3', 'c', '6', 'd', '3', 'c', '6', 'b', 'a'],
        ['a', 'c', '5', '3', '9', '2', '9', '5', '2', 'a'],
        ['a', 'd', '5', '4', '6', 'e', 'c', '3', 'c', '6'],
        ['a', 16, '5', '5', '5', '1', '3', 'a', 'd', '3'],
        ['8', '6', '9', '3', '9', '6', 'e', 'a', '9', '2'],
        ['c', '5', '6', 'a', 'c', '5', '3', 'c', '6', 'a'],
        ['9', '7', '9', '6', 'd', '3', 'c', '5', '5', '6'],
        ['a', '9', '6', '9', '5', '4', '5', '5', '3', 'b'],
        ['c', '4', '5', '6', 'd', '5', '5', '5', '4',  17],
    ]
    # grid: list[list[int]] = [
    #     [1, 5, 8, 9],
    #     [1, 5, 8, 9],
    #     [1, 5, 8, 9],
    #     [1, 5, 8, 9],
    # ]

    draw_maze(grid)


if __name__ == "__main__":
    main()
