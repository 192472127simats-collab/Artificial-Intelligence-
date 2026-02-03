from collections import deque

def water_jug_problem(x, y, z):
    queue = deque([(0, 0, [(0, 0)])])
    visited = set()

    while queue:
        a, b, path = queue.popleft()

        if (a, b) in visited:
            continue
        visited.add((a, b))

        # Goal state strictly (z, 0)
        if a == z and b == 0:
            return path

        states = []

        states.append((x, b))      # Fill jug 1
        states.append((a, y))      # Fill jug 2
        states.append((0, b))      # Empty jug 1
        states.append((a, 0))      # Empty jug 2

        amt = min(a, y - b)        # Pour jug 1 → jug 2
        states.append((a - amt, b + amt))

        amt = min(x - a, b)        # Pour jug 2 → jug 1
        states.append((a + amt, b - amt))

        for s in states:
            if s not in visited:
                queue.append((s[0], s[1], path + [s]))

    return None


solution = water_jug_problem(4, 3, 2)

if solution:
    for step in solution:
        print(step)
else:
    print("No solution found")
