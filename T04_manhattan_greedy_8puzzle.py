# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Tutorial 4: Manhattan-distance heuristic for the 8-puzzle and a trace of Greedy Best-First Search.

h(n) = sum over tiles 1..8 of ( |row - goal_row| + |col - goal_col| )   (blank is not counted)

Run:  python T04_manhattan_greedy_8puzzle.py
"""
import heapq

START = (2, 8, 3,
         1, 6, 4,
         7, 0, 5)
GOAL = (1, 2, 3,
        8, 0, 4,
        7, 6, 5)
MOVES = {"Up": -3, "Down": 3, "Left": -1, "Right": 1}


def manhattan(state, verbose=False):
    total = 0
    for tile in range(1, 9):
        r, c = divmod(state.index(tile), 3)
        gr, gc = divmod(GOAL.index(tile), 3)
        d = abs(r - gr) + abs(c - gc)
        if verbose:
            print(f"   tile {tile}: ({r},{c}) -> goal ({gr},{gc})  distance = {d}")
        total += d
    return total


def successors(state):
    b = state.index(0)
    for name, d in MOVES.items():
        n = b + d
        if n < 0 or n > 8 or (name == "Left" and b % 3 == 0) or (name == "Right" and b % 3 == 2):
            continue
        s = list(state)
        s[b], s[n] = s[n], s[b]
        yield name, tuple(s)


def fmt(state):
    return " / ".join(" ".join("_" if v == 0 else str(v) for v in state[i:i + 3]) for i in (0, 3, 6))


def greedy(start):
    tie = 0
    frontier = [(manhattan(start), tie, start, [])]
    visited = set()
    step = 0
    while frontier:
        h, _, state, path = heapq.heappop(frontier)
        if state in visited:
            continue
        visited.add(state)
        step += 1
        print(f"Step {step:>2}: expand [{fmt(state)}]  h = {h}   via {path[-1] if path else 'start'}")
        if state == GOAL:
            print(f"\nGOAL reached in {len(path)} moves: {' -> '.join(path)}")
            print(f"Nodes expanded: {step}")
            return
        for name, nxt in successors(state):
            if nxt not in visited:
                tie += 1
                heapq.heappush(frontier, (manhattan(nxt), tie, nxt, path + [name]))


def main():
    print("Start:", fmt(START))
    print("Goal :", fmt(GOAL))
    print("\nManhattan distance of the start state:")
    h = manhattan(START, verbose=True)
    print(f"   h(start) = {h}\n")
    print("Greedy Best-First Search (always expands the node with the smallest h):")
    greedy(START)


if __name__ == "__main__":
    main()
