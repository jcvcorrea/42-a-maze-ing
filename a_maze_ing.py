from maze_config import MazeConfig
from maze_grid import maze_generator
from maze_graphics import draw_maze, draw_maze_with_snake
import sys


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

    snake_body = [(0, 0), (0, 1)]
    draw_maze_with_snake(grid, snake_body)

    draw_maze(grid)


if __name__ == "__main__":
    main()
