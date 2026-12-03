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


""" maze = [
    [0, 0, 0],
    [0, 15, 0],
    [0, 0, 0]
]
position = (0, 0)
path: list[tuple[int, int]] = [position]
exit_point = (2, 2)
print("Inicial Position:", position)
j=0
while position != exit_point: """

def maze_move(
    config: MazeConfig,
    path: list[tuple[int, int]],
    grid: list[list[int]]
) -> list[tuple[int, int]]:
    options = get_neighbors(path[-1], config.width, config.height, grid)
    next_position = random.choice(options)
    if next_position in path:
        i = path.index(next_position)
        path = path[:i + 1]
    else:
        path.append(next_position)
    # print("Current position:", next_position)
    # print("Path:", path)
    return path
