*This project has been created as part of the 42 curriculum by hequeiro, jcorrea.*

# A-Maze-ing

## Description

A-Maze-ing is a maze generator and solver developed in Python. It generates perfect and non-perfect mazes, calculates the shortest path and provides an interactive terminal visualization.

The project explores graph theory, random walks, bitwise operations and modular programming.

## Instructions

### Installation and execution

Requirements: Python 3.10+, Make and pip.

```bash
make install
make run
```

Alternatively:

```bash
python3 a_maze_ing.py config.txt
```

### Makefile

| Command | Description |
|---|---|
| `make install` | Install dependencies |
| `make run` | Run the program |
| `make debug` | Run with pdb |
| `make lint` | Run flake8 and mypy |
| `make lint-strict` | Run strict linting |
| `make clean` | Remove cache files |

## Configuration

The configuration file uses the `KEY=VALUE` format. Lines starting with `#` are ignored.

```ini
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=19,14
OUTPUT_FILE=maze.txt
PERFECT=False
SEED=0
THEME=gruvbox
```

| Key | Description | Required |
|---|---|---|
| `WIDTH` | Maze width in cells | Yes |
| `HEIGHT` | Maze height in cells | Yes |
| `ENTRY` | Entrance coordinates (x, y) | Yes |
| `EXIT` | Exit coordinates (x, y) | Yes |
| `OUTPUT_FILE` | Output filename | Yes |
| `PERFECT` | Enable perfect maze generation | Yes |
| `SEED` | Integer seed for reproducibility | No |
| `THEME` | Color theme | No |

Coordinates start at zero. The x-axis represents columns and the y-axis represents rows.

## Maze Representation

Each cell is represented by an integer containing four wall bits:

| Direction | Value |
|---|---|
| North | 1 |
| East | 2 |
| South | 4 |
| West | 8 |

A set bit represents a closed wall. A cleared bit represents an open passage.

The "42" pattern is represented by fully closed cells with value `15` (`F` in hexadecimal).

The output file contains the hexadecimal grid, an empty line, the entrance and exit coordinates, and the shortest path using N, E, S and W.

## Algorithms

### Perfect maze

We chose Wilson's algorithm because it generates a connected maze without cycles using loop-erased random walks.

The first walk connects the entrance to the exit. Additional walks connect the remaining cells to the existing maze until all accessible cells are connected.

### Non-perfect maze

Starting from a perfect maze, the algorithm identifies dead ends and randomly removes selected walls to create cycles.

Connectivity, shared walls, external borders and the "42" pattern are preserved. Openings that create fully open 3x3 areas are reverted.

This approach allows us to reuse the perfect maze generator.

### Shortest path

Breadth-First Search (BFS) was chosen because all movements have the same cost.

Using a FIFO queue, a set of visited cells and a predecessor dictionary, BFS explores the maze in increasing order of distance and reconstructs the shortest path.

## Visualization

The maze is displayed in the terminal using Unicode Braille characters and ANSI colors.

### Interactive menu

1. Regenerate the maze.
2. Show or hide the shortest path.
3. Change the color theme.
4. Quit.

### Additional features

- Reproducible generation using a seed.
- Seven color themes: `default`, `kanagawa`, `tokyo_night`, `synthwave`, `dracula`, `everforest` and `gruvbox`.

## Code Reusability

The maze generation and solving algorithms are encapsulated in the `mazegen` package, independently of the interactive interface and configuration file.

### Package installation

```bash
python3 -m pip install mazegen-1.0.0-py3-none-any.whl
```

### Building the package

```bash
make build
```

The wheel is generated at the root of the repository.

### Usage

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

### Custom parameters

The generator accepts custom dimensions, entrance and exit coordinates, generation mode and an optional seed.

The minimum maze size is 3x3. The 42 pattern is omitted when the maze is smaller than 9x7.

### Accessing the maze and solution

- `grid`: two-dimensional list of integers representing the maze walls.
- `path`: list of coordinate tuples representing the shortest path.

Calling `generate()` again produces another maze while preserving the generator's random state.

Additional documentation is available in [mazegen/README.md](mazegen/README.md).

### MazeGenerator

A standalone generator class is being finalized to allow other Python projects to generate and solve mazes without depending on the interactive interface.

### Package installation and build

The reusable module will be distributed as a `mazegen` package, installable through pip.

The package and the source files required to rebuild it will be available in the repository.

### Usage example

A basic example of importing, instantiating and using the generator will be provided once the public interface is finalized.

### Custom parameters

The generator will support custom parameters, including maze dimensions, entrance, exit, generation mode and seed.

### Accessing the maze and solution

The public interface will provide access to the generated maze structure and its solution.

## Team and Project Management

### Responsibilities

**jcorrea:** configuration, initial grid, maze generation algorithms, BFS and integration.

**hequeiro:** terminal visualization, interactive menu, color themes, output and integration.

Both members contributed to testing, debugging and technical decisions.

### Planning and evolution

We initially divided the project between maze generation and visualization.

Development progressed from configuration and perfect maze generation to non-perfect mazes, shortest-path calculation, interactive features and packaging.

### What worked well

The modular structure, algorithm reuse and incremental development helped simplify implementation and integration.

### What could be improved

Automated testing, generation performance and separation between generation and visualization.

### Tools

Python, Git, GitHub, Make, flake8, mypy and pdb.

## License

This project is distributed under the MIT License, allowing reuse, modification and distribution.

See [LICENSE.md](LICENSE.md).

## Resources

- [Python Documentation](https://docs.python.org/3/)
- [Wilson's Algorithm](https://en.wikipedia.org/wiki/Maze_generation_algorithm#Wilson's_algorithm)
- [Breadth-First Search](https://en.wikipedia.org/wiki/Breadth-first_search)
- [Python Collections](https://docs.python.org/3/library/collections.html)
- [Python Packaging](https://packaging.python.org/)
- A-Maze-ing subject v2.3.

### AI Usage

AI was used as a learning aid for understanding algorithms, Python concepts and debugging.