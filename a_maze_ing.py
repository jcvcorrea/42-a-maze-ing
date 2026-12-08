from maze_config import MazeConfig
from maze_grid import maze_generator
from maze_perfect import apply_perfect
from maze_imperfect import apply_imperfect
from maze_graphics import draw_maze


import sys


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

    snakebody = apply_perfect(grid, config)
    if config.perfect == False:
        apply_imperfect(grid)
        # snake_body = Resolve o labirinto
    draw_maze(grid)
    
    menu(grid, config)


def menu(grid: list[list[int]], config: MazeConfig) -> None:
    choice = "0"
    print_menu()
    while True:
        choice = input("Select an option: ")
        match choice:
            case "1":
                print("Regenerating...")
                grid = maze_generator(config)
                if len(grid) == 0:
                    break
                apply_perfect(grid, config)
                print_menu()
            case "2":
                print("Toggling path")
            case "3":
                print("Changing colors")
            case "4":
                break
            case _:
                print("Invalid")


def print_menu() -> None:
    print("=== A-Maze-ing ===")
    print("1. Re-generate a new maze")
    print("2. Show / Hide the shortest path")
    print("3. Rotate the wall colors")
    print("4. Quit")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt as e:
        print(e)
