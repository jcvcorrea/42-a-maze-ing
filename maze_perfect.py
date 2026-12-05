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
    if not isinstance(config.width, int) or not isinstance(config.height, int):
        return
    options = get_neighbors(path[-1], config.width, config.height, grid)
    next_position = random.choice(options)
    if next_position in path:
        i = path.index(next_position)
        path[:] = path[:i + 1]
    else:
        path.append(next_position)


def build_path_walls(
    grid: list[list[int]],
    path: list[tuple[int, int]]
) -> None:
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
        grid[y][x] = wall_mask
