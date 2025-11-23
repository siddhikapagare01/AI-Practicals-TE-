from collections import deque


# Depth-First Search (DFS) - Recursive
def dfs_recursive(graph, start, visited=None):
    if visited is None:
        visited = set()
    visited.add(start)
    print(start, end=' ')
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)

# Breadth-First Search (BFS)
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    while queue:
        vertex = queue.popleft()
        print(vertex, end=' ')
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
graph = {
    0: [1, 4],
    1: [0, 2, 3],
    2: [1, 5],
    3: [1],
    4: [0, 6],
    5: [2, 6],
    6: [4, 5, 7],
    7: [6]
}
# --- Run the traversals ---
print("DFS (Recursive) starting from node 0:")
dfs_recursive(graph, 0)
print("\n\nBFS starting from node 0:")
bfs(graph, 0)


''' output : student@ioe-comp-24:~$ python Ai_prac_1.py
DFS (Recursive) starting from node 0:
0 1 2 5 6 4 7 3 

BFS starting from node 0:
0 1 4 2 3 6 5 7 student@ioe-comp-24:~$ ^C
student@ioe-comp-24:~$ '''





