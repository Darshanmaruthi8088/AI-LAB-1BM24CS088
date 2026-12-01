graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

def dls(node, goal, depth):
    print(node, end=" ")

    if node == goal:
        return True

    if depth == 0:
        return False

    for child in graph[node]:
        if dls(child, goal, depth - 1):
            return True

    return False

def iddfs(start, goal, max_depth):
    for depth in range(max_depth + 1):
        print("\nDepth", depth, ":", end=" ")

        if dls(start, goal, depth):
            print("\nGoal found at depth", depth)
            return

    print("\nGoal not found")

iddfs('A', 'G', 3)