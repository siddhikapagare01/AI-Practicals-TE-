import heapq


def a_star(graph, start, goal, heuristic):
    """
    graph: dict where keys are node names and values are lists of tuples (neighbor, cost)
    start: starting node
    goal: goal node
    heuristic: function(node) -> estimated cost to goal
    """

    open_set = []
    heapq.heappush(open_set, (0 + heuristic(start), 0, start, None))  # (f_score, g_score, node, parent)
    came_from = {}
    g_score = {start: 0}

    while open_set:
        f, current_g, current_node, parent = heapq.heappop(open_set)

        # Track path
        if current_node not in came_from:
            came_from[current_node] = parent

        if current_node == goal:
            # Reconstruct path
            path = []
            while current_node:
                path.append(current_node)
                current_node = came_from[current_node]
            return path[::-1], g_score[goal]

        for neighbor, cost in graph.get(current_node, []):
            tentative_g_score = current_g + cost
            if tentative_g_score < g_score.get(neighbor, float('inf')):
                g_score[neighbor] = tentative_g_score
                f_score = tentative_g_score + heuristic(neighbor)
                heapq.heappush(open_set, (f_score, tentative_g_score, neighbor, current_node))

    return None, float('inf')  # No path found


# Example usage

if __name__ == "__main__":
    # Graph representation:
    # Each node maps to a list of (neighbor, cost)
    graph = {
        'S': [('A', 6), ('C', 10), ('B', 5)],
        'A': [('S', 6), ('E', 6)],
        'B': [('S', 5), ('E', 6), ('D', 7)],
        'C': [('S', 10), ('D', 6)],
        'E': [('A', 6), ('F', 4), ('B', 6)],
        'D': [('B', 7), ('C', 6), ('F', 6)],
        'F': [('D', 6), ('E', 4), ('G', 3)],
        'G': [('F', 3)]

    }

    # Heuristic function (straight-line distance estimate to goal 'D')
    heuristic_values = {
        'S': 17,
        'A': 10,
        'B': 13,
        'C': 4,
        'E': 4,
        'D': 2,
        'F': 1,
        'G': 0,
    }


    def heuristic(node):
        return heuristic_values.get(node, float('inf'))


    path, cost = a_star(graph, 'S', 'G', heuristic)
    if path:
        print("Path found:", " -> ".join(path))
        print("Total cost:", cost)
    else:
        print("No path found.")

'''output:
Path found: S -> A -> E -> F -> G
Total cost: 18

'''