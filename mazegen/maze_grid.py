from ._generator_config import _GeneratorConfig


def draw_four(maze: list[list[int]], center_ft: int, between_ft: int) -> None:
    """Draw the digit 4 using fully closed maze cells.

    Args:
        maze: Maze grid to modify.
        center_ft: Vertical center of the 42 pattern.
        between_ft: Horizontal center of the 42 pattern.
    """
    maze[center_ft-2][between_ft-3] = 15
    maze[center_ft-1][between_ft-3] = 15
    maze[center_ft-2][between_ft-1] = 15
    maze[center_ft-1][between_ft-1] = 15
    maze[center_ft][between_ft-1] = 15
    maze[center_ft][between_ft-2] = 15
    maze[center_ft][between_ft-3] = 15
    maze[center_ft+1][between_ft-1] = 15
    maze[center_ft+2][between_ft-1] = 15


def draw_two(maze: list[list[int]], center_ft: int, between_ft: int) -> None:
    """Draw the digit 2 using fully closed maze cells.

    Args:
        maze: Maze grid to modify.
        center_ft: Vertical center of the 42 pattern.
        between_ft: Horizontal center of the 42 pattern.
    """
    maze[center_ft][between_ft+1] = 15
    maze[center_ft][between_ft+2] = 15
    maze[center_ft][between_ft+3] = 15
    maze[center_ft-2][between_ft+1] = 15
    maze[center_ft-2][between_ft+2] = 15
    maze[center_ft-2][between_ft+3] = 15
    maze[center_ft-1][between_ft+3] = 15
    maze[center_ft+1][between_ft+1] = 15
    maze[center_ft+2][between_ft+1] = 15
    maze[center_ft+2][between_ft+2] = 15
    maze[center_ft+2][between_ft+3] = 15


def insert_ft_entry_exit(
        maze: list[list[int]],
        config: _GeneratorConfig
        ) -> bool:
    """Insert the 42 pattern and check for coordinate conflicts.

    Args:
        maze: Maze grid to modify.
        config: Internal maze generation configuration.

    Returns:
        True if the pattern is inserted without overlapping
        the entrance or exit, otherwise False.
    """

    if (
            not isinstance(config.width, int) or
            not isinstance(config.height, int) or
            not isinstance(config.entry, tuple) or
            not isinstance(config.exit, tuple)):
        return False
    between_ft = (config.width // 2)
    center_ft = (config.height // 2)
    draw_four(maze, center_ft, between_ft)
    draw_two(maze, center_ft, between_ft)
    if (maze[config.entry[1]][config.entry[0]] != 0 or
            maze[config.exit[1]][config.exit[0]] != 0):
        return False
    return True


def grid_generator(config: _GeneratorConfig) -> list[list[int]]:
    """Initialize the maze grid and insert the 42 pattern.

    Args:
        config: Internal maze generation configuration.

    Returns:
        The initialized maze grid, or an empty list if
        initialization fails.
    """
    if (
            not isinstance(config.width, int) or
            not isinstance(config.height, int)):
        return []
    maze = []
    for y in range(config.height):
        row = []
        for x in range(config.width):
            row.append(0)
        maze.append(row)

    if config.width < 9 or config.height < 7:
        print("Warning: Maze is too small to include the 42 pattern.")
    elif not insert_ft_entry_exit(maze, config):
        print("Error: ENTRY or EXIT overlaps the 42 pattern.")
        return []

    return maze
