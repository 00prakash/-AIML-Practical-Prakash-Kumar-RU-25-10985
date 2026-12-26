# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 23: 3x3 Tic-Tac-Toe agent using the Min-Max algorithm (adversarial search).

X = MAX player (+1 if X wins), O = MIN player (-1 if O wins), draw = 0.

Run:  python P23_tictactoe_minmax.py          (demo: AI self-play + AI vs random)
      python P23_tictactoe_minmax.py -p       (you play X, AI plays O)
"""
import random
import sys

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
nodes = 0


def winner(b):
    for i, j, k in LINES:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None


def moves(b):
    return [i for i, c in enumerate(b) if c == " "]


def minimax(b, player):
    """Return the minimax value of board b with `player` to move."""
    global nodes
    nodes += 1
    w = winner(b)
    if w:
        return 1 if w == "X" else -1
    if not moves(b):
        return 0
    values = []
    for m in moves(b):
        b[m] = player
        values.append(minimax(b, "O" if player == "X" else "X"))
        b[m] = " "
    return max(values) if player == "X" else min(values)


def best_move(b, player):
    best, best_val = None, None
    for m in moves(b):
        b[m] = player
        val = minimax(b, "O" if player == "X" else "X")
        b[m] = " "
        better = best is None or (val > best_val if player == "X" else val < best_val)
        if better:
            best, best_val = m, val
    return best


def show(b):
    for r in range(3):
        print(" " + " | ".join(b[3 * r:3 * r + 3]))
        if r < 2:
            print("---+---+---")


def play(x_policy, o_policy, verbose=False):
    b, player = [" "] * 9, "X"
    while not winner(b) and moves(b):
        m = (x_policy if player == "X" else o_policy)(b, player)
        b[m] = player
        if verbose:
            print(f"\n{player} plays {m + 1}")
            show(b)
        player = "O" if player == "X" else "X"
    return winner(b) or "Draw", b


def ai(b, player):
    return best_move(b, player)


def rand(b, player):
    return random.choice(moves(b))


def human(b, player):
    show(b)
    while True:
        try:
            m = int(input("Your move (1-9): ")) - 1
            if m in moves(b):
                return m
        except ValueError:
            pass
        print("Invalid move, try again.")


def main():
    global nodes
    if "-p" in sys.argv:
        result, b = play(human, ai)
        show(b)
        print("Result:", "You win!" if result == "X" else "AI wins!" if result == "O" else "Draw")
        return

    random.seed(1)
    print("Game-tree size: nodes visited evaluating the empty board:", end=" ")
    nodes = 0
    v = minimax([" "] * 9, "X")
    print(f"{nodes:,}  (value of the game = {v}  -> perfect play is a draw)")

    print("\nAI (X) vs AI (O) self-play:")
    r, _ = play(ai, ai, verbose=True)
    print("\nResult:", r)

    print("\nAI as O versus 20 random X players:")
    tally = {"X": 0, "O": 0, "Draw": 0}
    for _ in range(20):
        tally[play(rand, ai)[0]] += 1
    print("  X(random) wins:", tally["X"], "| O(AI) wins:", tally["O"], "| draws:", tally["Draw"])


if __name__ == "__main__":
    main()
