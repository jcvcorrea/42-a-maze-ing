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
    x, y = position
    dx, dy = direction
    bit = DIRECTIONS[(dx, dy)]
    opposite = DIRECTIONS[(-dx, -dy)]
    nx, ny = x + dx, y + dy
    grid[y][x] &= ~bit
    grid[ny][nx] &= ~opposite


def apply_imperfect(grid: list[list[int]]) -> None:
    dead_ends = get_dead_ends(grid)
    # print("Dead ends before:", len(dead_ends))
    for position in dead_ends:
        x, y = position
        if grid[y][x].bit_count() != 3:
            continue
        options = get_openable_walls(grid, position)
        if len(options) > 0:
            direction = random.choice(options)
            open_wall(grid, position, direction)
            if has_open_area(grid):
                close_wall(grid, position, direction)
    # print("Dead ends after:", len(get_dead_ends(grid)))


def has_open_area(grid: list[list[int]]) -> bool:
    height = len(grid)
    width = len(grid[0])
    for y in range(height - 2):
        for x in range(width - 2):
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
    x, y = position
    dx, dy = direction
    bit = DIRECTIONS[(dx, dy)]
    opposite = DIRECTIONS[(-dx, -dy)]
    nx, ny = x + dx, y + dy
    grid[y][x] |= bit
    grid[ny][nx] |= opposite
