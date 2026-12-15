from mazegen import MazeGenerator
from maze_config import MazeConfig
from maze_graphics import draw_maze
from maze_colors import themes_menu


import sys


def main() -> None:
    """Run the maze application.

    Read and validate the configuration file, initialize the maze
    generator, display the generated maze, write the output file
    and start the interactive menu.
    """
    if len(sys.argv) != 2:
        return print("Error: Missing configuration file argument.")

    config = MazeConfig()

    try:
        with open(sys.argv[1], "r") as file:
            lines = file.readlines()  # ["line1", "line2", ..., ""]
    except FileNotFoundError as file_error:
        return print(file_error)
    except PermissionError as perm_error:
        return print(perm_error)

    if not config.parse(lines):
        return
    if not config.validate():
        return
    if (
        config.width is None or
        config.height is None or
        config.entry is None or
        config.exit is None or
        config.perfect is None
    ):
        return

    try:
        generator = MazeGenerator(
            config.width,
            config.height,
            config.entry,
            config.exit,
            config.perfect,
            config.seed
        )
        grid, snake_body = generator.generate()
    except (ValueError, TypeError) as e:
        print(e)
        return

    write_output(grid, snake_body, config)

    draw_maze(grid, snake_body, config.theme)

    if len(grid[0]) < 9 or len(grid) < 7:
        print("Warning: Maze is too small to include the 42 pattern.")

    menu(grid, snake_body, config, generator)


def menu(
        grid: list[list[int]],
        snake_body: list[tuple[int, int]],
        config: MazeConfig,
        generator: MazeGenerator) -> None:
    """Handle user interactions with the maze application.

    Args:
        grid: Current maze grid.
        snake_body: Coordinates of the shortest path.
        config: Application configuration.
        generator: Maze generator instance used for regeneration.

    Allow maze regeneration, path visibility changes, theme
    selection and application termination.
    """
    if (
            not isinstance(config.entry, tuple) or
            not isinstance(config.exit, tuple)):
        return
    path_shown = True
    choice = "0"
    print_menu()
    while True:
        choice = input("Select an option: ")
        match choice:
            case "1":
                try:
                    grid, snake_body = generator.generate()
                except (ValueError, TypeError) as e:
                    print(e)
                    continue
                write_output(grid, snake_body, config)
                if path_shown is True:
                    draw_maze(grid, snake_body, config.theme)
                else:
                    draw_maze(grid, [config.entry, config.exit], config.theme)
                if len(grid[0]) < 9 or len(grid) < 7:
                    print("Warning: Maze is too small to include the 42 "
                          "pattern.")
                print_menu()
            case "2":
                if path_shown is True:
                    draw_maze(grid, [config.entry, config.exit], config.theme)
                    path_shown = False
                else:
                    draw_maze(grid, snake_body, config.theme)
                    path_shown = True
                print_menu()
            case "3":
                if path_shown is True:
                    draw_maze(grid, snake_body, config.theme)
                else:
                    draw_maze(grid, [config.entry, config.exit], config.theme)
                themes_menu(config)
                if path_shown is True:
                    draw_maze(grid, snake_body, config.theme)
                else:
                    draw_maze(grid, [config.entry, config.exit], config.theme)
                print_menu()
            case "4":
                break
            case _:
                print("Invalid")


def print_menu() -> None:
    """Display the available interactive menu options."""
    print("=== A-Maze-ing ===")
    print("1. Re-generate a new maze")
    print("2. Show / Hide the shortest path")
    print("3. Change theme")
    print("4. Quit")


def write_output(
        grid: list[list[int]],
        snake_body: list[tuple[int, int]],
        config: MazeConfig) -> None:
    """Write the maze and its solution to the output file.

    Args:
        grid: Maze grid containing wall bit masks.
        snake_body: Coordinates of the shortest path.
        config: Application configuration containing the output
            filename, entrance and exit coordinates.

    The maze is written in hexadecimal format and the shortest
    path is represented using cardinal directions (N, E, S, W).
    File system errors are handled by displaying error messages.
    """

    print(f"Saving maze to {config.output_file}...")
    DIRECTIONS: dict[tuple[int, int], str] = {
            (0, -1): "S",
            (1, 0): "W",
            (0, 1): "N",
            (-1, 0): "E"
        }

    if (
            not isinstance(config.output_file, str) or
            not isinstance(config.entry, tuple) or
            not isinstance(config.exit, tuple)):
        return
    try:
        with open(config.output_file, "w", encoding="utf-8") as file:
            for y, row in enumerate(grid):
                for x, cell in enumerate(row):
                    file.write(f"{cell:x}")
                file.write("\n")
            file.write("\n")
            file.write(f"{config.entry[0]},{config.entry[1]}\n")
            file.write(f"{config.exit[0]},{config.exit[1]}\n")
            for i in range(0, len(snake_body) - 1):
                dx = snake_body[i][0] - snake_body[i + 1][0]
                dy = snake_body[i][1] - snake_body[i + 1][1]
                file.write(f"{DIRECTIONS[(dx, dy)]}")
            file.write("\n")
    except FileNotFoundError:
        print("Error: The parent directory does not exist.")
    except PermissionError:
        print("Error: You do not have permission to write to"
              "this file or folder.")
    except IsADirectoryError:
        print("Error: The target path is a folder, not a file.")
    except OSError as e:
        # Catches disk full, invalid characters in filename, I/O errors, etc.
        print(f"File system error occurred: {e}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError) as e:
        print(e)
