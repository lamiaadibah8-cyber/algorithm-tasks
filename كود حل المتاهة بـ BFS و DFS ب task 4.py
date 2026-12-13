from collections import deque


def locate_points(grid):
    start_pos = None
    goal_pos = None

    for row_idx, row in enumerate(grid):
        for col_idx, cell in enumerate(row):
            if cell == "S":
                start_pos = (row_idx, col_idx)
            elif cell == "E":
                goal_pos = (row_idx, col_idx)

    return start_pos, goal_pos


def find_moves(grid, r, c):
    num_rows = len(grid)
    num_cols = len(grid[0]) if num_rows > 0 else 0
    directions = ((0, 1), (0, -1), (1, 0), (-1, 0))
    valid_moves = []

    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        in_bounds = 0 <= nr < num_rows and 0 <= nc < num_cols
        if in_bounds and grid[nr][nc] != "#":
            valid_moves.append((nr, nc))

    return valid_moves


def build_path(came_from, start, goal):
    if start is None or goal is None:
        return []
    if start == goal:
        return [start]
    if goal not in came_from:
        return []

    route = []
    curr = goal
    while curr != start:
        route.append(curr)
        curr = came_from[curr]

    route.append(start)
    route.reverse()
    return route


def explore_maze(grid, strategy="bfs"):
    start, goal = locate_points(grid)
    if start is None or goal is None:
        return [], 0

    frontier = deque([start])
    seen = {start}
    came_from = {}

    while frontier:
        current = frontier.popleft() if strategy == "bfs" else frontier.pop()
        if current == goal:
            break

        for nxt in find_moves(grid, current[0], current[1]):
            if nxt not in seen:
                seen.add(nxt)
                came_from[nxt] = current
                frontier.append(nxt)

    path = build_path(came_from, start, goal)
    return path, len(seen)


def bfs_search(maze):
    return explore_maze(maze, strategy="bfs")


def dfs_search(maze):
    return explore_maze(maze, strategy="dfs")


def print_report(title, path, explored):
    moves = max(0, len(path) - 1)
    print(title)
    print(f"Path: {path}")
    print(f"Moves: {moves}")
    print(f"Explored: {explored}")


example_maze = [
    "S..#",
    "##..",
    "...E"
]

bfs_result, bfs_count = bfs_search(example_maze)
dfs_result, dfs_count = dfs_search(example_maze)

print_report("BFS", bfs_result, bfs_count)
print()
print_report("DFS", dfs_result, dfs_count)