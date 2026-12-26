# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 24: Alpha-Beta Pruning vs plain Min-Max (efficiency comparison).

Part A - a given game tree (nested lists; numbers are leaf utilities)
Part B - Tic-Tac-Toe from the empty board

Run:  python P24_alpha_beta_pruning.py
"""
import math

# ---------------------------------------------------------------- Part A: given tree
#            MAX
#        /    |    \
#     MIN    MIN    MIN
#    / | \  / | \  / | \
#   3 12 8  2 4 6 14 5 2
TREE = [[3, 12, 8], [2, 4, 6], [14, 5, 2]]
BIG_TREE = [[[3, 5], [6, 9]], [[1, 2], [0, -1]], [[7, 4], [5, 3]], [[8, 6], [2, 1]]]

count = {"minimax": 0, "alphabeta": 0}


def minimax(node, maximizing):
    count["minimax"] += 1
    if not isinstance(node, list):
        return node
    vals = [minimax(c, not maximizing) for c in node]
    return max(vals) if maximizing else min(vals)


def alphabeta(node, maximizing, alpha=-math.inf, beta=math.inf, depth=0, log=None):
    count["alphabeta"] += 1
    if not isinstance(node, list):
        return node
    if maximizing:
        value = -math.inf
        for i, c in enumerate(node):
            value = max(value, alphabeta(c, False, alpha, beta, depth + 1, log))
            alpha = max(alpha, value)
            if alpha >= beta:
                if log is not None and len(node) - i - 1 > 0:
                    log.append(f"{'  ' * depth}MAX prunes {len(node) - i - 1} sibling(s) (alpha={alpha} >= beta={beta})")
                break
        return value
    value = math.inf
    for i, c in enumerate(node):
        value = min(value, alphabeta(c, True, alpha, beta, depth + 1, log))
        beta = min(beta, value)
        if alpha >= beta:
            if log is not None and len(node) - i - 1 > 0:
                log.append(f"{'  ' * depth}MIN prunes {len(node) - i - 1} sibling(s) (alpha={alpha} >= beta={beta})")
            break
    return value


def compare_tree(name, tree):
    count["minimax"] = count["alphabeta"] = 0
    log = []
    v1 = minimax(tree, True)
    v2 = alphabeta(tree, True, log=log)
    print(f"\n{name}: {tree}")
    print(f"  Min-Max value = {v1}  | Alpha-Beta value = {v2}  (same answer: {v1 == v2})")
    print(f"  Nodes visited: Min-Max = {count['minimax']}, Alpha-Beta = {count['alphabeta']}")
    for line in log:
        print("   ", line)


# ---------------------------------------------------------------- Part B: Tic-Tac-Toe
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
ttt = {"mm": 0, "ab": 0}


def winner(b):
    for i, j, k in LINES:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None


def free(b):
    return [i for i, c in enumerate(b) if c == " "]


def ttt_minimax(b, player):
    ttt["mm"] += 1
    w = winner(b)
    if w:
        return 1 if w == "X" else -1
    if not free(b):
        return 0
    vals = []
    for m in free(b):
        b[m] = player
        vals.append(ttt_minimax(b, "O" if player == "X" else "X"))
        b[m] = " "
    return max(vals) if player == "X" else min(vals)


def ttt_alphabeta(b, player, alpha, beta):
    ttt["ab"] += 1
    w = winner(b)
    if w:
        return 1 if w == "X" else -1
    if not free(b):
        return 0
    if player == "X":
        v = -math.inf
        for m in free(b):
            b[m] = "X"
            v = max(v, ttt_alphabeta(b, "O", alpha, beta))
            b[m] = " "
            alpha = max(alpha, v)
            if alpha >= beta:
                break
        return v
    v = math.inf
    for m in free(b):
        b[m] = "O"
        v = min(v, ttt_alphabeta(b, "X", alpha, beta))
        b[m] = " "
        beta = min(beta, v)
        if alpha >= beta:
            break
    return v


def main():
    print("PART A: Given game trees")
    compare_tree("Tree 1 (depth 2)", TREE)
    compare_tree("Tree 2 (depth 3)", BIG_TREE)

    print("\nPART B: Tic-Tac-Toe from the empty board")
    board = [" "] * 9
    v1 = ttt_minimax(board, "X")
    v2 = ttt_alphabeta(board, "X", -math.inf, math.inf)
    saved = 100 * (1 - ttt["ab"] / ttt["mm"])
    print(f"  Min-Max   : value {v1}, nodes = {ttt['mm']:,}")
    print(f"  Alpha-Beta: value {v2}, nodes = {ttt['ab']:,}")
    print(f"  Alpha-Beta examined {saved:.1f}% fewer nodes with the identical result.")


if __name__ == "__main__":
    main()
