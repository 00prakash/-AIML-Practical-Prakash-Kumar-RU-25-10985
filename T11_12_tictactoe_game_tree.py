# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Tutorials 11 & 12: 2-level Tic-Tac-Toe game tree, optimal moves, Min-Max and Alpha-Beta trace.

Position (X to move; X = MAX, O = MIN):          index map
        X | O | X                                 0 1 2
        O | X | .                                 3 4 5
        . | . | O                                 6 7 8

Leaf evaluation:  terminal win = +100 (X) / -100 (O)
                  otherwise  E = (#lines still open for X) - (#lines still open for O)
                  (a line is "open" for a player if the opponent has no mark on it)

Run:  python T11_12_tictactoe_game_tree.py
"""
import math

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
BOARD = ["X", "O", "X",
         "O", "X", " ",
         " ", " ", "O"]


def winner(b):
    for i, j, k in LINES:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None


def heuristic(b):
    w = winner(b)
    if w:
        return 100 if w == "X" else -100                 # large values so wins dominate heuristics
    open_x = sum(all(b[i] != "O" for i in line) for line in LINES)
    open_o = sum(all(b[i] != "X" for i in line) for line in LINES)
    return open_x - open_o


def show(b, pad=""):
    for r in range(3):
        print(pad + " ".join(c if c != " " else "." for c in b[3 * r:3 * r + 3]))


def children(b, player):
    for i, c in enumerate(b):
        if c == " ":
            nb = b[:]
            nb[i] = player
            yield i, nb


# ------------------------------------------------------------------ build + evaluate
def build_tree():
    """Return {X_move: (node_board, [(O_move, leaf_board, value)])}  (depth limit = 2 plies)."""
    tree = {}
    for xm, xb in children(BOARD, "X"):
        if winner(xb):
            tree[xm] = (xb, [])
        else:
            tree[xm] = (xb, [(om, ob, heuristic(ob)) for om, ob in children(xb, "O")])
    return tree


def node_value(xb, kids):
    return heuristic(xb) if not kids else min(v for _, _, v in kids)


def minimax(tree):
    print("=== MIN-MAX ===")
    best_move, best_val = None, -math.inf
    for xm, (xb, kids) in tree.items():
        val = node_value(xb, kids)
        label = "X wins immediately" if not kids else "O will choose the minimum of " + str([v for _, _, v in kids])
        print(f"  X plays square {xm}: value = {val:>4}   ({label})")
        if val > best_val:
            best_move, best_val = xm, val
    print(f"  -> MAX chooses square {best_move} (value {best_val})")
    print("  Optimal replies for MIN (O) to each X move:")
    for xm, (xb, kids) in tree.items():
        if kids:
            om, _, v = min(kids, key=lambda t: t[2])
            print(f"     after X -> {xm}: O plays square {om} (value {v})")
        else:
            print(f"     after X -> {xm}: game over")
    return best_move


def alphabeta(tree):
    print("\n=== ALPHA-BETA PRUNING ===")
    alpha, beta, best_val, best_move, pruned, visited = -math.inf, math.inf, -math.inf, None, 0, 0
    for xm, (xb, kids) in tree.items():
        visited += 1
        print(f"  MAX node: X plays {xm}   (alpha={alpha}, beta={beta})")
        if not kids:
            val = heuristic(xb)
            print(f"      terminal position, value {val}")
        else:
            val = math.inf
            for n, (om, ob, v) in enumerate(kids):
                visited += 1
                val = min(val, v)
                print(f"      MIN node: O plays {om}  -> leaf value {v}   (running min = {val})")
                if val <= alpha:
                    skipped = len(kids) - n - 1
                    pruned += skipped
                    print(f"      PRUNE: min {val} <= alpha {alpha}; {skipped} remaining leaf/leaves skipped")
                    break
        if val > best_val:
            best_val, best_move = val, xm
        alpha = max(alpha, best_val)
    print(f"  -> MAX chooses square {best_move} (value {best_val}); leaves pruned = {pruned}")


def main():
    print("Current position (X to move):")
    show(BOARD, "   ")
    tree = build_tree()

    print("\n=== 2-LEVEL GAME TREE ===")
    for xm, (xb, kids) in tree.items():
        print(f"\nX -> square {xm}")
        show(xb, "      ")
        if not kids:
            print("      (X has three in a row: terminal, value +100)")
        for om, ob, v in kids:
            print(f"      O -> square {om}   E = {v}")
            show(ob, "            ")

    minimax(tree)
    alphabeta(tree)

    print("\nOptimal play for O: whenever X does not win at once, O picks the reply with the LOWEST value;")
    print("here every other X move allows O to block, so X's best move is the immediate win.")


if __name__ == "__main__":
    main()
