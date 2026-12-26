# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Tutorial 3 (part 2): State space of the 8-puzzle.

Formulation
  State      : a 3x3 arrangement of tiles 1-8 and the blank (0)
  Initial    : any solvable arrangement (given below)
  Actions    : move the blank Up / Down / Left / Right (if possible)
  Transition : swap the blank with the neighbouring tile
  Goal test  : state == goal
  Path cost  : 1 per move
Reachable states = 9!/2 = 181,440.   Branching factor: 2 (corner blank), 3 (edge), 4 (centre).

This script prints the first levels of the state-space tree from a given start state.
Run:  python T03_8puzzle_state_space.py
"""
START = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)
MOVES = {"Up": -3, "Down": 3, "Left": -1, "Right": 1}


def successors(state):
    b = state.index(0)
    for name, d in MOVES.items():
        n = b + d
        if n < 0 or n > 8 or (name == "Left" and b % 3 == 0) or (name == "Right" and b % 3 == 2):
            continue
        s = list(state)
        s[b], s[n] = s[n], s[b]
        yield name, tuple(s)


def board(state):
    return ["".join(" _" if v == 0 else f" {v}" for v in state[r * 3:r * 3 + 3]) for r in range(3)]


def show(state, indent):
    for row in board(state):
        print(" " * indent + row)


def expand(state, depth, max_depth, indent=0, seen=None):
    seen = seen or {state}
    if depth == max_depth:
        return
    for name, nxt in successors(state):
        if nxt in seen:
            continue
        print(" " * indent + f"--{name}-->")
        show(nxt, indent)
        expand(nxt, depth + 1, max_depth, indent + 8, seen | {nxt})


def main():
    print("Start state:")
    show(START, 0)
    print(f"\nChildren of the start state (blank in centre -> 4 moves):")
    expand(START, 0, 2)


if __name__ == "__main__":
    main()
