from maze_config import MazeConfig
from maze_grid import maze_generator
from maze_graphics import draw_maze_with_snake, draw_maze
from maze_perfect import maze_move, build_path_walls

import sys
import os
import time


def main() -> None:
    if len(sys.argv) != 2:
        return print("falta arquivo")

    config = MazeConfig()

    try:
        with open(sys.argv[1], "r") as file:
            lines = file.readlines()  # ["linha1", "linha2", ..., ""]
    except FileNotFoundError as file_error:
        return print(file_error)
    except PermissionError as perm_error:
        return print(perm_error)

    if not config.parse(lines):
        return
    if not config.validate():
        return
    # config.print_config()

    grid = maze_generator(config)
    if len(grid) == 0:
        return

    i = 0
    snake_body = [(config.entry["x"], config.entry["y"])]
    os.system("clear")
    draw_maze_with_snake(grid, snake_body)
    while snake_body[-1] != (config.exit["x"], config.exit["y"]):
        time.sleep(0.01)
        os.system("clear")
        maze_move(config, snake_body, grid)
        i += 1
        draw_maze_with_snake(grid, snake_body)
        print(f"Counter: {i}\n")
    build_path_walls(grid, snake_body)
    draw_maze(grid)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt as e:
        print(e)
