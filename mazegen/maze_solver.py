from .maze_imperfect import DIRECTIONS
from collections import deque


def get_walkable_neighbors(
    grid: list[list[int]],
    position: tuple[int, int]
) -> list[tuple[int, int]]:
    """Find accessible neighboring cells from a given position.

    Args:
        grid: Maze grid.
        position: Current cell coordinates (x, y).

    Returns:
        A list of neighboring coordinates connected by open passages.
    """
    x, y = position
    cell = grid[y][x]
    height = len(grid)
    width = len(grid[0])
    neighbors: list[tuple[int, int]] = []
    for (dx, dy), bit in DIRECTIONS.items():
        nx, ny = x + dx, y + dy
        opposite = DIRECTIONS[(-dx, -dy)]
        if (
            0 <= nx < width and
            0 <= ny < height and
            cell & bit == 0 and
            grid[ny][nx] != 15 and
            grid[ny][nx] & opposite == 0
        ):
            neighbors.append((nx, ny))
    return neighbors


def solve_maze(
        grid: list[list[int]],
        entry: tuple[int, int],
        exit: tuple[int, int],
) -> list[tuple[int, int]]:
    """Find the shortest path using Breadth-First Search (BFS).

    Args:
        grid: Maze grid.
        entry: Entrance coordinates (x, y).
        exit: Exit coordinates (x, y).

    Returns:
        An ordered list of coordinates representing the shortest
        path from the entrance to the exit.
    """
    queue: deque[tuple[int, int]] = deque([entry])
    visited: set[tuple[int, int]] = {entry}
    predecessor: dict[tuple[int, int], tuple[int, int]] = {}
    new_snake_body: list[tuple[int, int]] = []
    while queue:  # equivalente a len(queue) > 0
        current = queue.popleft()
        if current == exit:
            break
        neighbors = get_walkable_neighbors(grid, current)
        for neighbor in neighbors:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)
                predecessor[neighbor] = current
    current = exit
    new_snake_body.append(current)
    while current != entry:
        new_snake_body.append(predecessor[current])
        current = predecessor[current]
    new_snake_body.reverse()
    return new_snake_body
