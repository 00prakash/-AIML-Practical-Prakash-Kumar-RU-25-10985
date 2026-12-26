# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Tutorial 5: Trace Hill-Climbing on a state-space diagram and identify the local-maxima problem.

State-space: x = state (position), f(x) = objective value to MAXIMISE. The values are printed
as a table when the script runs; plot them (x on the horizontal axis) to see the peaks and valleys.

Run:  python T05_hill_climbing_trace.py
"""
LANDSCAPE = [3, 5, 8, 12, 15, 14, 10, 7, 9, 13, 17, 20, 18, 14, 11, 16, 22, 30, 27, 20, 15]
PLATEAU = [2, 4, 6, 6, 6, 6, 6, 9, 12]


def hill_climb(values, start):
    x, trace = start, []
    while True:
        nbrs = [n for n in (x - 1, x + 1) if 0 <= n < len(values)]
        best = max(nbrs, key=lambda n: values[n])
        trace.append(f"x={x:>2} f={values[x]:>2} | neighbours " +
                     ", ".join(f"x={n}:f={values[n]}" for n in nbrs))
        if values[best] <= values[x]:
            trace.append(f"   -> no neighbour is better: STOP at x={x}, f={values[x]}")
            return x, trace
        x = best


def classify(values, x):
    g = max(values)
    if values[x] == g and values.index(g) == x:
        return "GLOBAL maximum"
    return "LOCAL maximum (stuck)" if values[x] != g else "global maximum (plateau)"


def main():
    print("State-space values:")
    print("  x   :", *[f"{i:>2}" for i in range(len(LANDSCAPE))])
    print("  f(x):", *[f"{v:>2}" for v in LANDSCAPE])
    print(f"  Global maximum: f({LANDSCAPE.index(max(LANDSCAPE))}) = {max(LANDSCAPE)}")

    for start in (0, 6, 14):
        print(f"\n--- Hill climbing from x = {start} ---")
        x, trace = hill_climb(LANDSCAPE, start)
        print("\n".join(trace))
        print(f"   Result: {classify(LANDSCAPE, x)}")

    print("\n--- Plateau example: f =", PLATEAU, "---")
    x, trace = hill_climb(PLATEAU, 2)
    print("\n".join(trace))
    print("   A flat region gives no better neighbour, so the search stops even though higher values exist.")

    print("\nProblems of hill climbing: local maxima, plateaus, ridges.")
    print("Remedies: random restarts, simulated annealing, stochastic hill climbing.")


if __name__ == "__main__":
    main()
