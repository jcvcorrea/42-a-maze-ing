from maze_imperfect import DIRECTIONS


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