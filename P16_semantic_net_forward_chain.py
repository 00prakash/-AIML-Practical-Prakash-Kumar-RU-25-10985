# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 16: Semantic Network (graph/dictionary) + Forward Chaining inference.

Knowledge is stored as a labelled graph  node --relation--> node.
Forward chaining repeatedly applies rules to known facts until no new fact appears.

Run:  python P16_semantic_net_forward_chain.py
"""
from collections import defaultdict

# ---- the semantic network (as a dictionary of dictionaries of sets) ----
network = defaultdict(lambda: defaultdict(set))


def add(subject, relation, obj):
    network[subject][relation].add(obj)


for s, r, o in [
    ("canary", "is_a", "bird"), ("penguin", "is_a", "bird"), ("ostrich", "is_a", "bird"),
    ("bird", "is_a", "animal"), ("fish", "is_a", "animal"), ("salmon", "is_a", "fish"),
    ("animal", "has", "skin"), ("animal", "can", "breathe"),
    ("bird", "has", "wings"), ("bird", "can", "fly"), ("fish", "can", "swim"),
    ("canary", "color", "yellow"), ("canary", "can", "sing"),
    ("penguin", "cannot", "fly"), ("penguin", "can", "swim"), ("ostrich", "cannot", "fly"),
]:
    add(s, r, o)


def facts():
    return {(s, r, o) for s in network for r in network[s] for o in network[s][r]}


# ---- inference rules: each returns the facts it can derive from the current ones ----
def rule_transitive_is_a(F):
    """X is_a Y  and  Y is_a Z  =>  X is_a Z"""
    return {(x, "is_a", z) for (x, r1, y) in F if r1 == "is_a"
            for (y2, r2, z) in F if r2 == "is_a" and y2 == y}


def rule_inherit(F):
    """X is_a Y  and  Y has/can P  =>  X has/can P   (unless X explicitly cannot)"""
    new = set()
    for (x, r1, y) in F:
        if r1 != "is_a":
            continue
        for (y2, r2, p) in F:
            if y2 == y and r2 in ("has", "can", "color"):
                if r2 == "can" and (x, "cannot", p) in F:        # exception overrides inheritance
                    continue
                new.add((x, r2, p))
    return new


RULES = [("R1 transitivity of is_a", rule_transitive_is_a),
         ("R2 property inheritance", rule_inherit)]


def forward_chain():
    derived = []
    round_no = 0
    while True:
        round_no += 1
        F = facts()
        added = False
        for name, rule in RULES:
            for fact in sorted(rule(F) - F):
                add(*fact)
                derived.append((round_no, name, fact))
                added = True
        if not added:
            break
    return derived


def main():
    print(f"Initial facts: {len(facts())}")
    derived = forward_chain()
    print(f"Derived facts: {len(derived)}  (total {len(facts())})\n")
    for rnd, rule, (s, r, o) in derived:
        print(f"  round {rnd}: {s} --{r}--> {o}      [{rule}]")

    print("\nQueries after inference:")
    for q in [("canary", "can", "fly"), ("canary", "has", "skin"), ("penguin", "can", "fly"),
              ("salmon", "can", "breathe"), ("salmon", "can", "fly"), ("canary", "is_a", "animal")]:
        print(f"  {q[0]} {q[1]} {q[2]} ? ->", "YES" if q in facts() else "NO / unknown")


if __name__ == "__main__":
    main()
