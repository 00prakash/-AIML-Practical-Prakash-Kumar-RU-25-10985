# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 15: Resolution Principle + Unification for First-Order Logic.

Clauses are lists of literals. A literal is (negated?, predicate, args).
Variables are strings starting with '?'  (e.g. '?x'); constants are plain strings.
Resolution refutation: add the NEGATED theorem to the knowledge base and derive the
empty clause (a contradiction). Uses the Set-of-Support strategy.

Run:  python P15_resolution_unification.py
"""
import itertools

counter = itertools.count(1)


# ---------------------------------------------------------------- unification
def is_var(t):
    return isinstance(t, str) and t.startswith("?")


def substitute(t, s):
    if is_var(t):
        return substitute(s[t], s) if t in s else t
    if isinstance(t, tuple):
        return tuple(substitute(a, s) for a in t)
    return t


def occurs(v, t, s):
    t = substitute(t, s)
    return v == t or (isinstance(t, tuple) and any(occurs(v, a, s) for a in t))


def unify(a, b, s=None):
    """Return the most general unifier (dict) or None."""
    s = {} if s is None else s
    a, b = substitute(a, s), substitute(b, s)
    if a == b:
        return s
    if is_var(a):
        return None if occurs(a, b, s) else {**s, a: b}
    if is_var(b):
        return None if occurs(b, a, s) else {**s, b: a}
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b):
        for x, y in zip(a, b):
            s = unify(x, y, s)
            if s is None:
                return None
        return s
    return None


# ---------------------------------------------------------------- clauses
def lit(neg, pred, *args):
    return (neg, pred, tuple(args))


def rename(clause):
    """Standardise apart: give the clause fresh variable names."""
    n, mapping = next(counter), {}

    def r(t):
        if is_var(t):
            return mapping.setdefault(t, f"{t}_{n}")
        return tuple(r(a) for a in t) if isinstance(t, tuple) else t
    return tuple((neg, p, tuple(r(a) for a in args)) for (neg, p, args) in clause)


def canon(clause):
    """Canonical form (rename vars in order of appearance) for duplicate detection."""
    mapping = {}

    def r(t):
        if is_var(t):
            return mapping.setdefault(t, f"?v{len(mapping)}")
        return tuple(r(a) for a in t) if isinstance(t, tuple) else t
    return frozenset((neg, p, tuple(r(a) for a in args)) for (neg, p, args) in clause)


def show_term(t):
    if isinstance(t, tuple):
        return ",".join(show_term(a) for a in t)
    return t.split("_")[0] if is_var(t) else t


def show_clause(c):
    if not c:
        return "[] (empty clause)"
    return " v ".join(("~" if neg else "") + f"{p}({show_term(args)})" for (neg, p, args) in c)


def resolve(c1, c2):
    """All resolvents of two (already standardised-apart) clauses."""
    out = []
    for i, (n1, p1, a1) in enumerate(c1):
        for j, (n2, p2, a2) in enumerate(c2):
            if p1 == p2 and n1 != n2:
                s = unify(a1, a2)
                if s is not None:
                    rest = [l for k, l in enumerate(c1) if k != i] + [l for k, l in enumerate(c2) if k != j]
                    new = tuple((n, p, tuple(substitute(a, s) for a in args)) for (n, p, args) in rest)
                    new = tuple(dict.fromkeys(new))             # remove duplicate literals
                    out.append((new, s))
    return out


def prove(kb, negated_goal, max_clauses=3000):
    clauses = [(tuple(c), None, None, "KB") for c in kb]
    sos = [(tuple(negated_goal), None, None, "negated goal")]
    all_c = clauses + sos
    seen = {canon(c[0]) for c in all_c}
    sos_idx = [len(clauses)]
    queue_pos = 0
    while queue_pos < len(sos_idx) and len(all_c) < max_clauses:
        ci = sos_idx[queue_pos]
        queue_pos += 1
        for cj in range(len(all_c)):
            if cj == ci:
                continue
            for new, s in resolve(rename(all_c[ci][0]), rename(all_c[cj][0])):
                key = canon(new)
                if key in seen:
                    continue
                seen.add(key)
                all_c.append((new, ci, cj, "resolvent"))
                sos_idx.append(len(all_c) - 1)
                if not new:
                    return all_c
    return None


def print_proof(all_c):
    """Print only the clauses that contribute to the empty clause."""
    needed, stack = set(), [len(all_c) - 1]
    while stack:
        k = stack.pop()
        if k in needed:
            continue
        needed.add(k)
        _, a, b, _ = all_c[k]
        if a is not None:
            stack += [a, b]
    for k in sorted(needed):
        c, a, b, kind = all_c[k]
        src = kind if a is None else f"resolve({a + 1}, {b + 1})"
        print(f"  {k + 1:>2}. {show_clause(c):<48} [{src}]")


def run(title, kb, goal_neg, statement):
    print(f"\n=== {title} ===")
    print("Prove:", statement)
    result = prove(kb, goal_neg)
    if result:
        print("Proof by resolution refutation:")
        print_proof(result)
        print("  => Empty clause derived, so the theorem is PROVED.")
    else:
        print("  => No contradiction found: theorem NOT proved.")


def main():
    # ---------- Example 1: Socrates ----------
    kb1 = [
        [lit(True, "human", "?x"), lit(False, "mortal", "?x")],     # human(x) -> mortal(x)
        [lit(False, "human", "Socrates")],
    ]
    run("Example 1", kb1, [lit(True, "mortal", "Socrates")], "mortal(Socrates)")

    # ---------- Example 2: John likes peanuts ----------
    kb2 = [
        [lit(True, "food", "?x"), lit(False, "likes", "John", "?x")],
        [lit(False, "food", "Apple")],
        [lit(False, "food", "Vegetables")],
        [lit(True, "eats", "?x", "?y"), lit(False, "killed", "?x"), lit(False, "food", "?y")],
        [lit(False, "eats", "Anil", "Peanuts")],
        [lit(False, "alive", "Anil")],
        [lit(True, "eats", "Anil", "?x"), lit(False, "eats", "Harry", "?x")],
        [lit(True, "alive", "?x"), lit(True, "killed", "?x")],
        [lit(False, "killed", "?x"), lit(False, "alive", "?x")],
    ]
    run("Example 2 (classic food problem)", kb2, [lit(True, "likes", "John", "Peanuts")],
        "likes(John, Peanuts)")

    # ---------- unification demo ----------
    print("\n=== Unification demo ===")
    for a, b in [(("knows", "John", "?x"), ("knows", "?y", "Mary")),
                 (("p", "?x", ("f", "?y")), ("p", "A", ("f", "B"))),
                 (("q", "?x", "?x"), ("q", "A", "B")),
                 (("r", "?x"), ("r", ("f", "?x")))]:
        print(f"  unify({a}, {b}) -> {unify(a, b)}")


if __name__ == "__main__":
    main()
