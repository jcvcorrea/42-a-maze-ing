import random
from ._generator_config import _GeneratorConfig
from .maze_grid import grid_generator
from .maze_perfect import apply_perfect
from .maze_imperfect import apply_imperfect
from .maze_solver import solve_maze


class MazeGenerator:
    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit: tuple[int, int],
        perfect: bool,
        seed: int | None = None
    ) -> None:
        self.config = _GeneratorConfig(width, height, entry, exit,
                                       perfect, seed)
        self.config.validate()
        self.rng = random.Random(seed)

    def generate(
        self
    ) -> tuple[list[list[int]], list[tuple[int, int]]]:
        grid = grid_generator(self.config)
        if len(grid) == 0:
            raise ValueError("Unable to initialize maze grid.")

        snake_body = apply_perfect(grid, self.config, self.rng)
        if len(snake_body) == 0:
            raise ValueError("Unable to generate maze.")
        if self.config.perfect is False:
            apply_imperfect(grid, self.rng)
            snake_body = solve_maze(grid, self.config.entry, self.config.exit)
        
        return (grid, snake_body)