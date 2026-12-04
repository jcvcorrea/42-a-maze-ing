import random
from maze_config import MazeConfig


def get_neighbors(
    position: tuple[int, int],
    width: int,
    height: int,
    maze: list[list[int]],
) -> list[tuple[int, int]]:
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
    config: MazeConfig,
    path: list[tuple[int, int]],
    grid: list[list[int]]
) -> None:
    options = get_neighbors(path[-1], config.width, config.height, grid)
    next_position = random.choice(options)
    if next_position in path:
        i = path.index(next_position)
        path[:] = path[:i + 1]
    else:
        path.append(next_position)
