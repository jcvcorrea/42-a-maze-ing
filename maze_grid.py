from maze_config import MazeConfig


def draw_four(maze: list[list[int]], center_ft: int, between_ft: int) -> None:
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
        config: MazeConfig
        ) -> bool:

    if (
            not isinstance(config.width, int) or
            not isinstance(config.height, int) or
            not isinstance(config.entry, dict) or
            not isinstance(config.entry["x"], int) or
            not isinstance(config.entry["y"], int) or
            not isinstance(config.exit, dict) or
            not isinstance(config.exit["x"], int) or
            not isinstance(config.exit["y"], int)):
        return False
    between_ft = (config.width // 2)
    center_ft = (config.height // 2)
    draw_four(maze, center_ft, between_ft)
    draw_two(maze, center_ft, between_ft)
    if (maze[config.entry["y"]][config.entry["x"]] != 0 or
            maze[config.exit["y"]][config.exit["x"]] != 0):
        return False
    maze[config.entry["y"]][config.entry["x"]] = 77
    maze[config.exit["y"]][config.exit["x"]] = 88
    return True


def maze_generator(config: MazeConfig) -> list[list[int]]:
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

    if not insert_ft_entry_exit(maze, config):
        print("Erro: Entrada ou Saída coincide com 42")
        return []

    return maze
