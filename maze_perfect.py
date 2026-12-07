from maze_config import MazeConfig
from maze_graphics import draw_maze

import random
import os
import time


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
        if grid[y][x] == 0:
            grid[y][x] = wall_mask
        else:
            grid[y][x] &= ~open_mask



def apply_perfect(grid: list[list[int]], config: MazeConfig) -> None:
    # if config.seed is not None:
    #     print("foi Seedado")
    #     time.sleep(2)
    #     random.seed(config.seed)
    if (
            not isinstance(config.entry, dict) or
            not isinstance(config.entry, dict) or
            not isinstance(config.exit, dict) or
            not isinstance(config.exit, dict)):
        return
    snake_body = [(config.entry["x"], config.entry["y"])]
    i = 0
    while snake_body[-1] != (config.exit["x"], config.exit["y"]):
        maze_move(config, snake_body, grid)
        i += 1
        # if (i % 5) == 0:
            # time.sleep(0.05)
            # os.system("clear")
            # draw_maze(grid, snake_body)
            # print(f"Counter: {i}\n")
    os.system("clear")
    build_path_walls(grid, snake_body)
    draw_maze(grid)
    complete_maze_branchs(grid, snake_body, config)
    print(f"Counter: {i}\n")


def complete_maze_branchs(
    grid: list[list[int]],
    snake_body: list[tuple[int, int]],
    config: MazeConfig) -> None:
    unconnected: list[tuple[int, int]] = []
    connected: set[tuple[int, int]] = set(snake_body)
    print(connected)
    time.sleep(1)
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if grid[y][x] == 0:
                unconnected.append((x,y))
    while len(unconnected) > 0:
        random_start = random.choice(unconnected)
        branch_path: list[tuple[int, int]] = [random_start]
        x,y = branch_path[-1]
        while (x, y) not in connected:
            maze_move(config, branch_path, grid)
            x,y = branch_path[-1]        
            # time.sleep(0.05)
            # os.system("clear")
            # draw_maze(grid, branch_path)
        build_path_walls(grid, branch_path)
        connected.update(branch_path)
        unconnected: list[tuple[int, int]] = []
        for y, row in enumerate(grid):
            for x, cell in enumerate(row):
                if grid[y][x] == 0 and (x, y) not in connected:
                    unconnected.append((x,y))
        # os.system("clear")
        # draw_maze(grid)
        # time.sleep(1)
    draw_maze(grid)
    print(branch_path)
