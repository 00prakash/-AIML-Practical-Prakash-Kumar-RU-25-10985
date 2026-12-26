# Unit 4 - Tutorial Solutions
**Name:** Prakash Kumar | **Roll No:** ERP:RU-25-10985
*Reasoning Under Uncertainty and Game Playing*

---

## Tutorial 10 - Prior, conditional and posterior probabilities (diagnostic scenario)

**Scenario:** A factory sensor monitors machines. 5% of machines are faulty. If a machine is faulty the alarm rings 90% of the time; if it is fine the alarm still rings 8% of the time (false alarm).

| Quantity | Meaning | Value |
|----------|---------|-------|
| P(F) | **Prior** - machine is faulty | 0.05 |
| P(~F) | prior - machine is fine | 0.95 |
| P(A \| F) | **Conditional** (likelihood) - alarm given fault | 0.90 |
| P(A \| ~F) | conditional - false alarm | 0.08 |

**Step 1 - Total probability of the alarm**
P(A) = P(A|F)P(F) + P(A|~F)P(~F) = 0.90 x 0.05 + 0.08 x 0.95 = 0.045 + 0.076 = **0.121**

**Step 2 - Posterior by Bayes' theorem**
P(F|A) = P(A|F)P(F) / P(A) = 0.045 / 0.121 = **0.372 (37.2%)**

**Step 3 - No alarm**
P(F|~A) = P(~A|F)P(F) / P(~A) = (0.10 x 0.05) / 0.879 = **0.0057 (0.57%)**

**Interpretation:** the alarm raises the belief in a fault from 5% to 37%, but because faulty machines are rare most alarms are still false alarms (P(~F|A) = 62.8%).
(Reproduce with `T10_probability_calculations.py`.)

---

## Tutorial 11 - 2-level Tic-Tac-Toe game tree and optimal moves

A full tree from the empty board has 9 x 8 = 72 leaves at two plies (only 3 distinct first moves after using symmetry: corner, edge, centre), so a mid-game position is used for hand-tracing.

```
Position, X to move (X = MAX, O = MIN)
   X | O | X
   O | X | .        empty squares: 5, 6, 7  (numbered 0-8, row by row)
   . | . | O
```

Evaluation at depth 2: **E = (lines still open for X) - (lines still open for O)**; a win = +100 / -100.

```
                         MAX (X to move)
              ____________|_______________
             |            |               |
          X->5         X->6            X->7
           MIN        X WINS (+100)       MIN
          /    \      (diagonal 2-4-6)   /    \
     O->6      O->7                 O->5      O->6
      -1         0                    1         0
```

| X move | O replies (value) | Value of node (MIN of children) |
|--------|-------------------|----------------------------------|
| 5 | O->6 (-1), O->7 (0) | -1 |
| 6 | - (X completes 2-4-6) | +100 |
| 7 | O->5 (1), O->6 (0) | 0 |

**Optimal moves:** X plays **square 6** (immediate win). If X had played 5, O's optimal reply is 6 (value -1, blocks the diagonal); if X had played 7, O's optimal reply is 6 (value 0).

---

## Tutorial 12 - Min-Max and Alpha-Beta Pruning trace (same tree)

**Min-Max (bottom-up):** MIN nodes take the smallest child value, the MAX root takes the largest.
Node values: X->5 = **-1**, X->6 = **+100**, X->7 = **0**. Root = max(-1, 100, 0) = **100** -> play square 6.

**Alpha-Beta (left to right, alpha = best for MAX so far, beta = best for MIN so far):**

| Step | Node | alpha | beta | Action |
|------|------|-------|------|--------|
| 1 | X->5, leaf O->6 = -1 | -inf | +inf | min = -1 |
| 2 | X->5, leaf O->7 = 0 | -inf | +inf | min stays -1; node value -1; root alpha = -1 |
| 3 | X->6 (terminal) | -1 | +inf | value 100; root alpha = 100 |
| 4 | X->7, leaf O->5 = 1 | 100 | +inf | min = 1 <= alpha (100) -> **PRUNE** leaf O->6 |

Result: same optimal move (square 6, value 100) with **1 leaf pruned** out of 5. On bigger trees pruning grows dramatically (see Practical 24: 549,946 nodes with Min-Max versus 18,297 with Alpha-Beta for full Tic-Tac-Toe).

**Rule:** prune a MIN node as soon as its value <= alpha; prune a MAX node as soon as its value >= beta. Good move ordering = more pruning.
(Reproduce with `T11_12_tictactoe_game_tree.py`.)
