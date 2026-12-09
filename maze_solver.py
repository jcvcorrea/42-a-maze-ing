from maze_imperfect import DIRECTIONS
from collections import deque


def get_walkable_neighbors(
    grid: list[list[int]],
    position: tuple[int, int]
    ) -> list[tuple[int, int]]:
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
    queue: deque[tuple[int, int]] = deque([entry])
    visited: set[tuple[int, int]] = {entry}
    predecessor: dict[tuple[int, int]], tuple[int, int]= {}
    while queue: # equivalente a len(queue) > 0
        current = queue.popleft()
        neighbors = get_walkable_neighbors(grid, current)
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                predecessor()

