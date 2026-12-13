from collections import deque

DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]

def neighbours(cell, cols, rows):
    x, y = cell
    result = []
    for dx, dy in DIRECTIONS:
        nx, ny = x + dx, y + dy
        if 0 <= nx < cols and 0 <= ny < rows:
            result.append((nx, ny))
    return result


def find_path(start, goal, blocked, cols, rows):
    queue = deque([start])
    came_from = {start: None}
    while queue:
        cell = queue.popleft()
        if cell == goal:
            path = []
            while cell != start:
                path.append(cell)
                cell = came_from[cell]
            path.reverse()
            return path
        for nxt in neighbours(cell, cols, rows):
            if nxt not in came_from and nxt not in blocked:
                came_from[nxt] = cell
                queue.append(nxt)
    return None

def path_to_tail(snake, cols, rows):
    return find_path(snake[0], snake[-1], set(snake[:-1]), cols, rows)


def next_move(snake, food, cols, rows):
    head = snake[0]
    path = find_path(head, food, set(snake[:-1]), cols, rows)
    if path:
        future = list(reversed(path)) + snake
        future = future[:len(snake) + 1] 
        if path_to_tail(future, cols, rows) is not None:
            return (path[0][0] - head[0], path[0][1] - head[1])
    best_cell, best_length = None, -1

    for cell in neighbours(head, cols, rows):
        if cell in snake[:-1]:
            continue
        grows = cell == food
        future = [cell] + (snake if grows else snake[:-1])
        route = path_to_tail(future, cols, rows)
        length = 0 if route is None else len(route)
        if length > best_length:
            best_cell, best_length = cell, length
    if best_cell is None:
        return None
    return (best_cell[0] - head[0], best_cell[1] - head[1])