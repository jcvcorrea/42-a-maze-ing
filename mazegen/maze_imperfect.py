import random

DIRECTIONS: dict[tuple[int, int], int] = {
        (0, -1): 1,
        (1, 0): 2,
        (0, 1): 4,
        (-1, 0): 8
    }


def get_dead_ends(
    grid: list[list[int]]
) -> list[tuple[int, int]]:
    """Identify dead-end cells in the maze.

    Args:
        grid: Maze grid.

    Returns:
        A list of coordinates of cells with exactly three closed walls.
    """
    dead_ends: list[tuple[int, int]] = []
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell.bit_count() == 3:
                dead_ends.append((x, y))
    return dead_ends


def get_openable_walls(
    grid: list[list[int]],
    position: tuple[int, int]
) -> list[tuple[int, int]]:
    """Identify walls that can be removed from a cell.

    Args:
        grid: Maze grid.
        position: Current cell coordinates (x, y).

    Returns:
        A list of directions leading to valid neighboring cells
        through closed walls.
    """
    x, y = position
    cell = grid[y][x]
    height = len(grid)
    width = len(grid[0])
    openable_walls: list[tuple[int, int]] = []
    for (dx, dy), bit in DIRECTIONS.items():
        nx, ny = x + dx, y + dy
        if (
            cell & bit and
            0 <= nx < width and
            0 <= ny < height and
            grid[ny][nx] != 15
        ):
            openable_walls.append((dx, dy))
    return openable_walls


def open_wall(
    grid: list[list[int]],
    position: tuple[int, int],
    direction: tuple[int, int]
) -> None:
    """Open a passage between two neighboring cells.

    Args:
        grid: Maze grid to modify.
        position: Current cell coordinates (x, y).
        direction: Direction of the wall to remove.
    """
    x, y = position
    dx, dy = direction
    bit = DIRECTIONS[(dx, dy)]
    opposite = DIRECTIONS[(-dx, -dy)]
    nx, ny = x + dx, y + dy
    grid[y][x] &= ~bit
    grid[ny][nx] &= ~opposite


def apply_imperfect(
    grid: list[list[int]],
    rng: random.Random
) -> None:
    """Create cycles and reduce dead ends in a perfect maze.

    Args:
        grid: Maze grid to modify.
        rng: Random number generator.

    Wall removals that create fully open 3x3 areas are reverted.
    """
    dead_ends = get_dead_ends(grid)
    for position in dead_ends:
        x, y = position
        if grid[y][x].bit_count() != 3:
            continue
        options = get_openable_walls(grid, position)
        if len(options) > 0:
            direction = rng.choice(options)
            open_wall(grid, position, direction)
            if has_open_area(grid, position, direction):
                close_wall(grid, position, direction)


def has_open_area(
    grid: list[list[int]],
    position: tuple[int, int],
    direction: tuple[int, int]
) -> bool:
    """Check for a fully open 3x3 area after removing a wall.

    Only regions containing both affected cells are inspected.

    Args:
        grid: Maze grid.
        position: Coordinates of the cell whose wall was removed.
        direction: Direction of the removed wall.

    Returns:
        True if a fully open 3x3 area is found, otherwise False.
    """
    height = len(grid)
    width = len(grid[0])
    px, py = position
    dx, dy = direction
    tx, ty = px + dx, py + dy
    min_x = max(0, max(px, tx) - 2)
    max_x = min(min(px, tx), width - 3)
    min_y = max(0, max(py, ty) - 2)
    max_y = min(min(py, ty), height - 3)
    for y in range(min_y, max_y + 1):
        for x in range(min_x, max_x + 1):
            closed_walls = 0
            for ny in range(y, y + 3):
                for nx in range(x, x + 2):
                    if grid[ny][nx] & 2:
                        closed_walls += 1
            for ny in range(y, y + 2):
                for nx in range(x, x + 3):
                    if grid[ny][nx] & 4:
                        closed_walls += 1
            if closed_walls == 0:
                return True
    return False


def close_wall(
    grid: list[list[int]],
    position: tuple[int, int],
    direction: tuple[int, int]
) -> None:
    """Restore a wall between two neighboring cells.

    Args:
        grid: Maze grid to modify.
        position: Current cell coordinates (x, y).
        direction: Direction of the wall to restore.
    """
    x, y = position
    dx, dy = direction
    bit = DIRECTIONS[(dx, dy)]
    opposite = DIRECTIONS[(-dx, -dy)]
    nx, ny = x + dx, y + dy
    grid[y][x] |= bit
    grid[ny][nx] |= opposite
