from copy import deepcopy
from maze_colors import Theme, Color, get_colors

import os


class Direction():
    """Define bit masks for the four cardinal wall directions."""
    UP = 0b0001
    RIGHT = 0b0010
    DOWN = 0b0100
    LEFT = 0b1000


def check_up(cell: int) -> bool:
    """Check whether the north wall is closed.

    Args:
        cell: Integer representing a maze cell.

    Returns:
        True if the north wall is closed, otherwise False.
    """
    return (cell & Direction.UP) == Direction.UP


def check_right(cell: int) -> bool:
    """Check whether the east wall is closed.

    Args:
        cell: Integer representing a maze cell.

    Returns:
        True if the east wall is closed, otherwise False.
    """
    return (cell & Direction.RIGHT) == Direction.RIGHT


def check_down(cell: int) -> bool:
    """Check whether the south wall is closed.

    Args:
        cell: Integer representing a maze cell.

    Returns:
        True if the south wall is closed, otherwise False.
    """
    return (cell & Direction.DOWN) == Direction.DOWN


def check_left(cell: int) -> bool:
    """Check whether the west wall is closed.

    Args:
        cell: Integer representing a maze cell.

    Returns:
        True if the west wall is closed, otherwise False.
    """
    return (cell & Direction.LEFT) == Direction.LEFT


def draw_top(row: list[int], colors: dict[str, str]) -> None:
    """Draw the upper walls of a maze row.

    Args:
        row: List of maze cells.
        colors: Color settings for terminal visualization.
    """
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


def draw_middle(row: list[int], colors: dict[str, str]) -> None:
    """Draw vertical walls, path markers and fully closed cells.

    Args:
        row: List of maze cells.
        colors: Color settings for terminal visualization.
    """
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
        colors: dict[str, str]) -> None:
    """Draw the wall connections between two consecutive maze rows.

    Args:
        current_row: Current row of maze cells.
        next_row: Following row of maze cells.
        colors: Color settings for terminal visualization.
    """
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


def draw_last_bottom(row: list[int], colors: dict[str, str]) -> None:
    """Draw the bottom boundary of the maze.

    Args:
        row: Last row of maze cells.
        colors: Color settings for terminal visualization.
    """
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
    """Display the maze using Unicode characters and ANSI colors.

    Args:
        grid: Original maze grid.
        snake_body: Coordinates to highlight in the maze.
        theme: Selected color theme.

    The original grid is preserved by using a deep copy.
    """
    colors = get_colors(theme)
    grid_copy = deepcopy(grid)
    if len(snake_body) > 0:
        for coord in snake_body:
            if coord == snake_body[-1]:
                grid_copy[coord[1]][coord[0]] |= 0b100000
            else:
                grid_copy[coord[1]][coord[0]] |= 0b010000

    os.system("clear")
    draw_top(grid_copy[0], colors)
    for index, row in enumerate(grid_copy[:-1]):
        draw_middle(row, colors)
        draw_bottom(row, grid_copy[index+1], colors)
    draw_middle(grid_copy[len(grid_copy) - 1], colors)
    draw_last_bottom(grid_copy[len(grid_copy) - 1], colors)
    print(Color.RESET)
