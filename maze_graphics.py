from copy import deepcopy
from maze_colors import Theme, Color, get_colors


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


# def draw_top(row: list[int]) -> None:
def draw_top(row: list[int], colors: dict[str, Color]) -> None:
    print(f"{colors['background']}{colors['wall_chars']}⢰", end="")
    for cell in row:
        num = cell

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


# def draw_middle(row: list[int]) -> None:
def draw_middle(row: list[int], colors: dict[str, Color]) -> None:
    print(f"{colors['background']}{colors['wall_chars']}⢸", end="")
    for cell in row:
        num = cell

        if check_left(num):
            print("⡇", end="")
        else:
            print(" ", end="")

        if num & (1 << 5):
            print(f"{colors['snake_head']}▣{colors['wall_chars']}", end="")
        elif num & (1 << 4):
            print(f"{colors['snake_body']}▣{colors['wall_chars']}", end="")
        elif num == 15:
            print(f"{colors['hexa_chars']}▣{colors['wall_chars']}", end="")
        else:
            print(" ", end="")

        if check_right(num):
            print("⢸", end="")
        else:
            print(" ", end="")
    print(f"⡇{Color.RESET}")


def draw_bottom(
        current_row: list[int],
        next_row: list[int],
        colors: dict[str, Color]) -> None:
    print(f"{colors['background']}{colors['wall_chars']}⢸", end="")
    for index, cell in enumerate(current_row):
        num = cell

        next_cell = next_row[index]
        next_num = next_cell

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


def draw_last_bottom(row: list[int], colors: dict[str, Color]) -> None:
    print(f"{colors['background']}{colors['wall_chars']}⠸", end="")
    for cell in row:
        num = cell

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
        snake_body: list[tuple[int, int]] = [],
        theme: Theme = Theme.DEFAULT) -> None:
    colors = get_colors(theme)
    grid_copy = deepcopy(grid)
    if len(snake_body) > 0:
        for coord in snake_body:
            if coord == snake_body[-1]:
                grid_copy[coord[1]][coord[0]] |= 0b100000
            else:
                grid_copy[coord[1]][coord[0]] |= 0b010000

    draw_top(grid_copy[0], colors)
    for index, row in enumerate(grid_copy[:-1]):
        draw_middle(row, colors)
        draw_bottom(row, grid_copy[index+1], colors)
    draw_middle(grid_copy[len(grid_copy) - 1], colors)
    draw_last_bottom(grid_copy[len(grid_copy) - 1], colors)
    print(Color.RESET)
