# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
r"""Practical 20: Bayesian Network - the Burglary-Alarm problem (Russell & Norvig).

        Burglary --\                 /--> JohnCalls
                    >--> Alarm  ----<
        Earthquake -/                \--> MaryCalls

Joint probability = product of  P(node | parents).
Implemented with plain probability tables and inference by enumeration
(no external library needed; the same model can be built in pgmpy).

Run:  python P20_bayesian_network.py
"""
from itertools import product

# ---------------- Conditional Probability Tables (CPTs) ----------------
P_B = 0.001                                   # P(Burglary)
P_E = 0.002                                   # P(Earthquake)
P_A = {(True, True): 0.95, (True, False): 0.94,    # P(Alarm | Burglary, Earthquake)
       (False, True): 0.29, (False, False): 0.001}
P_J = {True: 0.90, False: 0.05}               # P(JohnCalls | Alarm)
P_M = {True: 0.70, False: 0.01}               # P(MaryCalls | Alarm)

VARS = ["B", "E", "A", "J", "M"]


def pr(p_true, value):
    return p_true if value else 1 - p_true


def joint(b, e, a, j, m):
    """P(B=b, E=e, A=a, J=j, M=m) via the chain rule of the network."""
    return (pr(P_B, b) * pr(P_E, e) * pr(P_A[(b, e)], a) *
            pr(P_J[a], j) * pr(P_M[a], m))


def query(target, evidence):
    """P(target=True | evidence) by summing the joint over all hidden variables."""
    totals = {True: 0.0, False: 0.0}
    for values in product([True, False], repeat=5):
        world = dict(zip(VARS, values))
        if all(world[k] == v for k, v in evidence.items()):
            totals[world[target]] += joint(*values)
    return totals[True] / (totals[True] + totals[False])


def main():
    print("1) Specific joint probability")
    p = joint(b=False, e=False, a=True, j=True, m=True)
    print(f"   P(J, M, A, ~B, ~E) = 0.90 x 0.70 x 0.001 x 0.999 x 0.998 = {p:.8f}")

    print("\n2) Sum of the whole joint distribution (sanity check):",
          round(sum(joint(*v) for v in product([True, False], repeat=5)), 10))

    print("\n3) Marginal probabilities")
    print(f"   P(Alarm)          = {query('A', {}):.6f}")
    print(f"   P(JohnCalls)      = {query('J', {}):.6f}")

    print("\n4) Posterior (diagnostic) probabilities")
    print(f"   P(Burglary | JohnCalls)                 = {query('B', {'J': True}):.6f}")
    print(f"   P(Burglary | JohnCalls, MaryCalls)      = {query('B', {'J': True, 'M': True}):.6f}")
    print(f"   P(Alarm    | JohnCalls, MaryCalls)      = {query('A', {'J': True, 'M': True}):.6f}")
    print(f"   P(Earthquake | JohnCalls, MaryCalls)    = {query('E', {'J': True, 'M': True}):.6f}")

    print("\n5) Explaining away")
    print(f"   P(Burglary | Alarm)                     = {query('B', {'A': True}):.6f}")
    print(f"   P(Burglary | Alarm, Earthquake)         = {query('B', {'A': True, 'E': True}):.6f}")
    print("   -> Learning an earthquake happened makes a burglary LESS likely.")

    print("\n6) Predictive probability")
    print(f"   P(JohnCalls | Burglary)                 = {query('J', {'B': True}):.6f}")


if __name__ == "__main__":
    main()
