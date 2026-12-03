from maze_config import MazeConfig
from maze_grid import maze_generator
from maze_graphics import draw_maze, draw_maze_with_snake
from maze_perfect import maze_move

import sys
import os
import time


def main() -> None:
    if len(sys.argv) != 2:
        return print("falta arquivo")

    config = MazeConfig()

    try:
        with open(sys.argv[1], "r") as file:
            lines = file.readlines() # ["linha1", "linha2", ..., ""]
    except FileNotFoundError as file_error:
        return print(file_error)
    except PermissionError as perm_error:
        return print(perm_error)

    if not config.parse(lines): return
    if not config.validate(): return 
    # config.print_config()

    # try:
    grid = maze_generator(config)
    if len(grid) == 0: return
        
    # except (ValueError) as maze_generator_error:
    #     return print(maze_generator_error)

    # print(grid)

    i = 0
    snake_body = [(config.entry["x"], config.entry["y"])]
    snake_body = maze_move(config, snake_body, grid)
    draw_maze_with_snake(grid, snake_body)
    while i < 1000:
        time.sleep(0.05)
        os.system("clear")
        snake_body = maze_move(config, snake_body, grid)
        draw_maze_with_snake(grid, snake_body)
        i += 1

    # snake_body = maze_move(config, snake_body, grid)
    #
    # draw_maze_with_snake(grid, snake_body)



if __name__ == "__main__":
    main()
