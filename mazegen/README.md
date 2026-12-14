*This project has been created as part of the 42 curriculum by hequeiro, jcorrea.*

# mazegen

A reusable Python package for generating and solving perfect and non-perfect mazes.

## Requirements

Python 3.10 or higher. No external runtime dependencies.

## Installation

```bash
python3 -m pip install mazegen-1.0.0-py3-none-any.whl
```

## Usage

```python
from mazegen import MazeGenerator

generator = MazeGenerator(
    width=20,
    height=15,
    entry=(0, 0),
    exit=(19, 14),
    perfect=True,
    seed=42
)

grid, path = generator.generate()
```

## Parameters

| Parameter | Description |
|---|---|
| `width` | Maze width, minimum 3 |
| `height` | Maze height, minimum 3 |
| `entry` | Entrance coordinates (x, y) |
| `exit` | Exit coordinates (x, y) |
| `perfect` | True for a perfect maze, False for a non-perfect maze |
| `seed` | Optional integer for reproducible generation |

Coordinates are zero-based. Entry and exit must be different and within the maze boundaries.

The 42 pattern is omitted when the maze is smaller than 9 columns or 7 rows.

## Return values

`generate()` returns a tuple containing:

- `grid`: a two-dimensional list of integers representing the maze.
- `path`: a list of coordinate tuples representing the shortest path from entry to exit.

Each cell uses four bits to represent its walls:

| Direction | Bit value |
|---|---:|
| North | 1 |
| East | 2 |
| South | 4 |
| West | 8 |

A set bit represents a closed wall.

## Regeneration

Call `generator.generate()` again to generate another maze.

Separate generators initialized with identical parameters and seeds produce identical sequences of mazes.

## License

MIT License.