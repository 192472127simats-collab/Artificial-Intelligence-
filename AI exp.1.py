from queue import PriorityQueue

# -------- GOAL STATE --------
goal_state = (1, 2, 3,
              4, 5, 6,
              7, 8, 0)

# -------- HEURISTIC (Manhattan Distance) --------
def heuristic(state):
    distance = 0
    for i in range(3):
        for j in range(3):
            tile = state[i * 3 + j]
            if tile != 0:
                x = (tile - 1) // 3
                y = (tile - 1) % 3
                distance += abs(x - i) + abs(y - j)
    return distance

# -------- SUCCESSOR FUNCTION --------
def successors(state):
    succ = []
    i = state.index(0)

    if i % 3 != 0:  # left
        new_state = list(state)
        new_state[i], new_state[i - 1] = new_state[i - 1], new_state[i]
        succ.append(tuple(new_state))

    if i % 3 != 2:  # right
        new_state = list(state)
        new_state[i], new_state[i + 1] = new_state[i + 1], new_state[i]
        succ.append(tuple(new_state))

    if i // 3 != 0:  # up
        new_state = list(state)
        new_state[i], new_state[i - 3] = new_state[i - 3], new_state[i]
        succ.append(tuple(new_state))

    if i // 3 != 2:  # down
        new_state = list(state)
        new_state[i], new_state[i + 3] = new_state[i + 3], new_state[i]
        succ.append(tuple(new_state))

    return succ

# -------- PRINT PUZZLE --------
def print_state(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()

# -------- A* SEARCH --------
def solve_astar(initial_state):
    frontier = PriorityQueue()
    frontier.put((heuristic(initial_state), 0, initial_state))
    
    parent = {initial_state: None}
    g_cost = {initial_state: 0}
    explored = set()

    while not frontier.empty():
        _, g, current = frontier.get()

        if current == goal_state:
            return reconstruct_path(parent, current)

        explored.add(current)

        for successor in successors(current):
            new_g = g + 1
            if successor not in g_cost or new_g < g_cost[successor]:
                g_cost[successor] = new_g
                f = new_g + heuristic(successor)
                frontier.put((f, new_g, successor))
                parent[successor] = current

    return None

# -------- PATH RECONSTRUCTION --------
def reconstruct_path(parent, state):
    path = []
    while state is not None:
        path.append(state)
        state = parent[state]
    return path[::-1]

# -------- MAIN --------
initial_state = (1, 2, 3,
                 4, 0, 6,
                 7, 5, 8)

path = solve_astar(initial_state)

if path:
    print("Solution found!\n")
    for step, state in enumerate(path):
        print(f"Step {step}:")
        print_state(state)
else:
    print("No solution found.")
