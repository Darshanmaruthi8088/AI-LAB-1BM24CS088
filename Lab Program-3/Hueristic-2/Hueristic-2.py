from heapq import heappush, heappop

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def heuristic(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            j = goal.index(state[i])
            distance += abs(i//3 - j//3) + abs(i%3 - j%3)

    return distance

def solve():
    queue = [(heuristic(start), 0, start, [])]
    visited = set()

    while queue:
        f, g, state, path = heappop(queue)

        if state in visited:
            continue

        visited.add(state)
        path = path + [state]

        if state == goal:
            for step in path:
                for i in range(0, 9, 3):
                    print(*step[i:i+3])
                print("Heuristic:", heuristic(step))
                print()
            print("Goal reached!")
            print("Total moves:", g)
            return

        z = state.index(0)
        r, c = divmod(z, 3)

        for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
            nr, nc = r + dr, c + dc

            if 0 <= nr < 3 and 0 <= nc < 3:
                n = nr * 3 + nc
                new = list(state)
                new[z], new[n] = new[n], new[z]
                new = tuple(new)

                heappush(queue, (g+1+heuristic(new),
                                 g+1, new, path))

solve()