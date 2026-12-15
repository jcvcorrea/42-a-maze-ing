from ._generator_config import _GeneratorConfig
import random


def get_neighbors(
    position: tuple[int, int],
    width: int,
    height: int,
    maze: list[list[int]],
) -> list[tuple[int, int]]:
    """Find valid neighboring cells for a random walk.

    Args:
        position: Current cell coordinates (x, y).
        width: Maze width in cells.
        height: Maze height in cells.
        maze: Maze grid.

    Returns:
        Neighboring coordinates within the maze boundaries,
        excluding fully closed cells.
    """
    x, y = position
    options = [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]
    valid_options: list[tuple[int, int]] = []
    for nx, ny in options:
        if (
            0 <= nx < width and
            0 <= ny < height and
            maze[ny][nx] != 15
        ):
            valid_options.append((nx, ny))
    return valid_options


def maze_move(
    config: _GeneratorConfig,
    path: list[tuple[int, int]],
    grid: list[list[int]],
    rng: random.Random
) -> None:
    """Perform a random walk step and erase any resulting loop.

    Args:
        config: Internal maze generation configuration.
        path: Current random walk path to modify.
        grid: Maze grid.
        rng: Random number generator.
    """
    if not isinstance(config.width, int) or not isinstance(config.height, int):
        return
    options = get_neighbors(path[-1], config.width, config.height, grid)
    next_position = rng.choice(options)
    if next_position in path:
        i = path.index(next_position)
        path[:] = path[:i + 1]
    else:
        path.append(next_position)


def build_path_walls(
    grid: list[list[int]],
    path: list[tuple[int, int]]
) -> None:
    """Build walls and open passages along the given path.

    Args:
        grid: Maze grid to modify.
        path: List of connected cell coordinates.
    """
    directions: dict[tuple[int, int], int] = {
        (0, -1): 1,
        (1, 0): 2,
        (0, 1): 4,
        (-1, 0): 8
    }
    for i, current in enumerate(path):
        open_mask = 0
        previous = path[i - 1] if i > 0 else None
        following = path[i + 1] if i < len(path) - 1 else None
        if following is not None:
            dir_fx = following[0] - current[0]
            dir_fy = following[1] - current[1]
            open_mask |= directions[(dir_fx, dir_fy)]
        if previous is not None:
            dir_px = previous[0] - current[0]
            dir_py = previous[1] - current[1]
            open_mask |= directions[(dir_px, dir_py)]
        wall_mask = 15 & ~open_mask
        x, y = current
        if grid[y][x] == 0:
            grid[y][x] = wall_mask
        else:
            grid[y][x] &= ~open_mask


def apply_perfect(
        grid: list[list[int]],
        config: _GeneratorConfig,
        rng: random.Random) -> list[tuple[int, int]]:
    """Generate a perfect maze using Wilson's algorithm.

    Args:
        grid: Maze grid to modify.
        config: Internal maze generation configuration.
        rng: Random number generator.

    Returns:
        The unique path from the entrance to the exit,
        or an empty list if the coordinates are invalid.
    """
    if (
            not isinstance(config.entry, tuple) or
            not isinstance(config.exit, tuple)):
        return []
    snake_body = [(config.entry[0], config.entry[1])]
    while snake_body[-1] != (config.exit[0], config.exit[1]):
        maze_move(config, snake_body, grid, rng)
    build_path_walls(grid, snake_body)
    complete_maze_branchs(grid, snake_body, config, rng)
    return snake_body


def complete_maze_branchs(
        grid: list[list[int]],
        snake_body: list[tuple[int, int]],
        config: _GeneratorConfig,
        rng: random.Random) -> None:
    """Connect remaining cells using loop-erased random walks.

    Args:
        grid: Maze grid to modify.
        snake_body: Initial path connecting the entrance and exit.
        config: Internal maze generation configuration.
        rng: Random number generator.
    """
    unconnected: list[tuple[int, int]] = []
    connected: set[tuple[int, int]] = set(snake_body)
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if grid[y][x] == 0:
                unconnected.append((x, y))
    while len(unconnected) > 0:
        random_start = rng.choice(unconnected)
        branch_path: list[tuple[int, int]] = [random_start]
        x, y = branch_path[-1]
        while (x, y) not in connected:
            maze_move(config, branch_path, grid, rng)
            x, y = branch_path[-1]
        build_path_walls(grid, branch_path)
        connected.update(branch_path)
        unconnected = []
        for y, row in enumerate(grid):
            for x, cell in enumerate(row):
                if grid[y][x] == 0 and (x, y) not in connected:
                    unconnected.append((x, y))
