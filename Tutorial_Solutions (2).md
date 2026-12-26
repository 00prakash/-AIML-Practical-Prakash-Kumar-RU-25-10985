# Unit 2 - Tutorial Solutions
**Name:** Prakash Kumar | **Roll No:** ERP:RU-25-10985
*Problem Solving and Searching*

---

## Tutorial 4 - Manhattan distance for the 8-puzzle and Greedy Best-First trace

**Heuristic:** `h(n) = sum over tiles 1-8 of ( |row - goal_row| + |col - goal_col| )` (the blank is ignored).

```
START          GOAL
2 8 3          1 2 3
1 6 4          8 _ 4
7 _ 5          7 6 5
```

| Tile | Start (r,c) | Goal (r,c) | Distance |
|------|-------------|------------|----------|
| 1 | (1,0) | (0,0) | 1 |
| 2 | (0,0) | (0,1) | 1 |
| 3 | (0,2) | (0,2) | 0 |
| 4 | (1,2) | (1,2) | 0 |
| 5 | (2,2) | (2,2) | 0 |
| 6 | (1,1) | (2,1) | 1 |
| 7 | (2,0) | (2,0) | 0 |
| 8 | (0,1) | (1,0) | 2 |
| | | **h(start)** | **5** |

**Greedy Best-First trace** (always expand the node with the lowest h):

| Step | State expanded | h | Move |
|------|----------------|---|------|
| 1 | 2 8 3 / 1 6 4 / 7 _ 5 | 5 | start |
| 2 | 2 8 3 / 1 _ 4 / 7 6 5 | 4 | Up |
| 3 | 2 _ 3 / 1 8 4 / 7 6 5 | 3 | Up |
| 4 | _ 2 3 / 1 8 4 / 7 6 5 | 2 | Left |
| 5 | 1 2 3 / _ 8 4 / 7 6 5 | 1 | Down |
| 6 | 1 2 3 / 8 _ 4 / 7 6 5 | 0 | Right -> **GOAL** |

Solution path: Up, Up, Left, Down, Right (5 moves, 6 nodes expanded).
*Note:* Greedy is fast but not guaranteed optimal or complete in general (it ignores the cost already paid, g(n)).
Run `T04_manhattan_greedy_8puzzle.py` to reproduce.

---

## Tutorial 5 - Hill-Climbing trace and the local-maxima problem

State-space values (x = 0 to 20):

| x | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|----|----|----|----|----|----|----|----|----|----|----|
| f | 3 | 5 | 8 | 12 | **15** | 14 | 10 | 7 | 9 | 13 | 17 | **20** | 18 | 14 | 11 | 16 | 22 | **30** | 27 | 20 | 15 |

**Trace from x = 0:** 0(3) -> 1(5) -> 2(8) -> 3(12) -> 4(15). At x=4 both neighbours (12 and 14) are lower, so the algorithm **stops at f = 15** - a **local maximum**. The global maximum is f(17) = 30.

**Trace from x = 14:** 14(11) -> 15(16) -> 16(22) -> 17(30) -> stops at the **global maximum**.

**Conclusion:** hill climbing reaches the global optimum only if it starts on the "right slope".
Problems: **local maxima**, **plateaus** (flat regions give no improving move), **ridges**.
Remedies: random-restart hill climbing, simulated annealing, stochastic hill climbing.
(See `T05_hill_climbing_trace.py`.)

---

## Tutorial 6 - Map-Coloring as a CSP with backtracking

**Variables:** WA, NT, SA, Q, NSW, V, T
**Domains:** {red, green, blue} for every variable
**Constraints (binary, "not equal"):** WA != NT, WA != SA, NT != SA, NT != Q, SA != Q, SA != NSW, SA != V, Q != NSW, NSW != V (Tasmania has no neighbours).

**Constraint graph (adjacency list):**

| Region | Neighbours |
|--------|-----------|
| WA | NT, SA |
| NT | WA, SA, Q |
| SA | WA, NT, Q, NSW, V |
| Q | NT, SA, NSW |
| NSW | Q, SA, V |
| V | SA, NSW |
| T | (none) |

**Backtracking search (order WA, NSW, V, NT, Q, SA, T):**
1. WA = red, NSW = red, V = green (V = red rejected: neighbour NSW is red).
2. NT = green (red rejected: WA), Q = blue (red rejected: NSW; green rejected: NT).
3. SA: red conflicts with WA/NSW, green with NT/V, blue with Q -> **no value: BACKTRACK** (undo Q).
4. Try other values for NT and V, backtracking repeatedly, until NSW = red fails completely and NSW = green is tried.
5. NSW = green, V = red, NT = green, Q = red, SA = blue, T = red -> **solution**.

Final answer: WA=red, NT=green, SA=blue, Q=red, NSW=green, V=red, T=red.
Improvements: choose the variable order by **MRV** (fewest legal values) / degree heuristic, and use **forward checking** to detect dead ends early.
(Run `T06_csp_backtracking_trace.py` for the full trace.)
