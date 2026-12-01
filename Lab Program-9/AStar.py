import heapq

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 3), ('E', 5)],
    'C': [('E', 1)],
    'D': [('G', 2)],
    'E': [('G', 3)],
    'G': []
}

h = {'A': 5, 'B': 4, 'C': 3,
     'D': 2, 'E': 2, 'G': 0}

def astar(start, goal):
    queue = [(h[start], 0, start, [start])]
    visited = set()

    while queue:
        f, g, node, path = heapq.heappop(queue)

        if node == goal:
            print("Shortest path:", " -> ".join(path))
            print("Total cost:", g)
            return

        if node in visited:
            continue

        visited.add(node)

        for child, cost in graph[node]:
            new_g = g + cost
            new_f = new_g + h[child]

            heapq.heappush(queue, (new_f, new_g,
                                 child, path + [child]))

    print("Goal not found")

astar('A', 'G')