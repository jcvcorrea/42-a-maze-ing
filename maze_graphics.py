from copy import deepcopy


class Color():
    BACKGROUND = "\033[48;2;107;39;55m"

    WINE = "\033[38;2;107;039;055m"
    WINE_BG = "\033[48;2;107;039;055m"
    RED = "\033[38;2;255;000;000m"
    GREEN = "\033[38;2;000;255;000m"
    LIGHT_GREEN = "\033[38;2;179;222;193m"
    DARK_GREEN = "\033[38;2;068;156;062m"
    BLUE = "\033[38;2;144;213;255m"
    YELLOW = "\033[38;2;248;244;166m"
    WHITE = "\033[38;2;255;255;255m"
    ORANGE = "\033[38;2;224;142;045m"
    ORANGE_BG = "\033[38;2;224;142;045m"
    PURPLE = "\033[38;2;180;020;194m"

    BOLD = "\033[1m"
    RESET = "\033[0m"


colors: dict[str, Color | str] = {
        "foreground": Color.ORANGE,
        "background": Color.WINE_BG,
        "snake_body": Color.DARK_GREEN,
        "snake_head": Color.BLUE,
        "exit_point": Color.PURPLE,
        "hexa_chars": Color.ORANGE,
        }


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


def draw_top(row: list[int]) -> None:
    print(f"{colors["background"]}{colors["foreground"]}⢰", end="")
    for cell in row:
        num = cell

        if num < 0 or num > 0b1111:
            num = 0

        if check_left(num) and check_up(num):
            print("⡶", end="")
        elif check_left(num) and not check_up(num):
            print("⡆", end="")
        elif not check_up(num) and not check_left(num):
            print("⠒", end="")
        else:
            print("⠶", end="")

        if check_up(num):
            print("⠶", end="")
        if not check_up(num):
            print("⠒", end="")

        if check_right(num) and check_up(num):
            print("⢶", end="")
        elif check_right(num) and not check_up(num):
            print("⢰", end="")
        elif not check_right(num) and not check_up(num):
            print("⠒", end="")
        else:
            print("⠶", end="")
    print("⡆" + Color.RESET)


def draw_middle(row: list[int]) -> None:
    print(f"{colors["background"]}{colors["foreground"]}⢸", end="")
    for cell in row:
        num = cell

        if num == 16:
            print(f"{colors["snake_body"]} ┃ {colors["foreground"]}", end="")
            continue

        if num == 17:
            print(f"{colors["snake_head"]} █ {colors["foreground"]}", end="")
            continue

        if num < 0 or num > 0b1111:
            print(f"{colors["exit_point"]}{num:03d}"
                  f"{colors["foreground"]}", end="")
            continue

        if check_left(num):
            print("⡇", end="")
        else:
            print(" ", end="")

        if num == 15:
            print(f"{colors["hexa_chars"]}▣{colors["foreground"]}", end="")
        else:
            print(" ", end="")

        if check_right(num):
            print("⢸", end="")
        else:
            print(" ", end="")
    print(f"⡇{Color.RESET}")


def draw_bottom(
        current_row: list[int],
        next_row: list[int]) -> None:
    print(f"{colors["background"]}{colors["foreground"]}⢸", end="")
    for index, cell in enumerate(current_row):
        num = cell

        if num < 0 or num > 0b1111:
            num = 0

        next_cell = next_row[index]
        next_num = next_cell

        if next_num < 0 or next_num > 0b1111:
            next_num = 0

        if (num & 0b1100) == 0b1100 and (next_num & 0b1001) == 0b1001:
            print("⡷", end="")
        elif (
                check_left(num) and not check_down(num)
                and check_left(next_num) and not check_up(next_num)):
            print("⡇", end="")
        elif (
                check_down(num) and not check_left(num)
                and check_up(next_num) and not check_left(next_num)):
            print("⠶", end="")
        elif (
                not check_left(num) and not check_down(num)
                and not check_left(next_num) and not check_up(next_num)):
            print(" ", end="")
        elif (
                check_down(num) and not check_left(num)
                and (next_num & 0b1001) == 0b1001):
            print("⡶", end="")
        elif (
                not check_down(num) and not check_left(num)
                and check_left(next_num) and not check_up(next_num)):
            print("⡆", end="")
        elif (
                not check_down(num) and check_left(num)
                and not check_left(next_num) and not check_up(next_num)):
            print("⠇", end="")
        elif (
                (num & 0b1100) == 0b1100 and check_up(next_num)
                and not check_left(next_num)):
            print("⠷", end="")
        elif not (num & 0b1100) == 0b1100 and (next_num & 0b1001) == 0b1001:
            print("⡤", end="")
        elif (num & 0b1100) == 0b1100 and not (next_num & 0b1001) == 0b1001:
            print("⠓", end="")
        elif check_left(num) and check_down(num):
            print("⠒", end="")
        elif (
                not (num & 0b1100) == 0b1100 and
                not check_left(next_num) and
                check_up(next_num)):
            print("⠤", end="")
        elif (
                not check_left(num) and
                check_down(num) and
                not (next_num & 0b1001) == 0b1001):
            print("⠒", end="")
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
            not check_right(num)
            and check_down(num)
            and not (next_num & 0b0011) == 0b0011
        ):
            print("⠒", end="")
        elif not (num & 0b0110) == 0b0110 and (next_num & 0b0011) == 0b0011:
            print("⢤", end="")
        elif (num & 0b0110) == 0b0110 and not (next_num & 0b0011) == 0b0011:
            print("⠚", end="")
        elif (num & 0b0110) == 0b0110 and not (next_num & 0b0011) == 0b0011:
            print("⠚", end="")
        elif (
                not (num & 0b0110) == 0b0110 and
                check_up(next_num) and
                not check_right(next_num)):
            print("⠤", end="")
        elif (
                not (num & 0b0110) == 0b0110 and
                not (next_num & 0b0011) == 0b0011):
            print(" ", end="")
        else:
            print("C", end="")
    print(f"⡇{Color.RESET}")


def draw_last_bottom(row: list[int]) -> None:
    print(f"{colors["background"]}{colors["foreground"]}⠸", end="")
    for cell in row:
        num = cell

        if num < 0 or num > 0b1111:
            num = 0

        if check_left(num):
            print("⠷", end="")
        elif check_down(num):
            print("⠶", end="")
        else:
            print("⠤", end="")

        if check_down(num):
            print("⠶", end="")
        if not check_down(num):
            print("⠤", end="")

        if check_right(num):
            print("⠾", end="")
        elif check_down(num):
            print("⠶", end="")
        else:
            print("⠤", end="")
    print(f"⠇{Color.RESET}")


def draw_maze(
        grid: list[list[int]],
        snake_body: list[tuple[int, int]] = []) -> None:
    grid_copy = deepcopy(grid)
    if len(snake_body) > 0:
        for coord in snake_body:
            if coord == snake_body[-1]:
                grid_copy[coord[1]][coord[0]] = 17
            else:
                grid_copy[coord[1]][coord[0]] = 16

    draw_top(grid_copy[0])
    for index, row in enumerate(grid_copy[:-1]):
        draw_middle(row)
        draw_bottom(row, grid_copy[index+1])
    draw_middle(grid_copy[len(grid_copy) - 1])
    draw_last_bottom(grid_copy[len(grid_copy) - 1])
    print(Color.RESET)
