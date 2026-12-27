import time
from grid import get_cost, get_neighbours

def heuristic(grid, row, col):
    gr = grid["goal"][0]
    gc = grid["goal"][1]
    return abs(row - gr) + abs(col - gc)

def astar_search(grid):
    start_time = time.time()
    start = grid["start"]
    goal = grid["goal"]
    h_start = heuristic(grid, start[0], start[1])

    open_list = [(h_start, h_start, 0, start, [start])]
    visited = []
    explored = []
    expanded = 0

    while open_list:

        best_index = 0
        for i in range(len(open_list)):
            if open_list[i][0] < open_list[best_index][0]:
                best_index = i
            elif open_list[i][0] == open_list[best_index][0]:
                if open_list[i][1] < open_list[best_index][1]:
                    best_index = i
        _, _, g, node, path = open_list.pop(best_index)

        if node in visited:
            continue
        visited.append(node)
        explored.append(node)
        expanded = expanded + 1

        if node == goal:
            return {
                "path": path,
                "cost": g,
                "expanded": expanded,
                "explored": explored,
                "time": time.time() - start_time,
            }

        for nb in get_neighbours(grid, node[0], node[1]):
            if nb in visited:
                continue
            new_g = g + get_cost(grid, nb[0], nb[1])
            new_h = heuristic(grid, nb[0], nb[1])
            new_f = new_g + new_h
            open_list.append((new_f, new_h, new_g, nb, path + [nb]))

    return {
        "path": None,
        "cost": None,
        "expanded": expanded,
        "explored": explored,
        "time": time.time() - start_time,
    }

def ucs_search(grid):
    start_time = time.time()
    start = grid["start"]
    goal = grid["goal"]

    open_list = [(0, start, [start])]
    visited = []
    explored = []
    expanded = 0

    while open_list:

        best_index = 0
        for i in range(len(open_list)):
            if open_list[i][0] < open_list[best_index][0]:
                best_index = i
        cost, node, path = open_list.pop(best_index)

        if node in visited:
            continue
        visited.append(node)
        explored.append(node)
        expanded = expanded + 1

        if node == goal:
            return {
                "path": path,
                "cost": cost,
                "expanded": expanded,
                "explored": explored,
                "time": time.time() - start_time,
            }

        for nb in get_neighbours(grid, node[0], node[1]):
            if nb in visited:
                continue
            new_cost = cost + get_cost(grid, nb[0], nb[1])
            open_list.append((new_cost, nb, path + [nb]))

    return {
        "path": None,
        "cost": None,
        "expanded": expanded,
        "explored": explored,
        "time": time.time() - start_time,
    }
