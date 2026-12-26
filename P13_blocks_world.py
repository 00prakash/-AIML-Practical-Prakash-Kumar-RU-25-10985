# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 13: Blocks World - represent the world with on / clear / on_table and
check the validity of stacking states and moves.

Run:  python P13_blocks_world.py
"""


class BlocksWorld:
    def __init__(self, blocks, on=None, on_table=None):
        self.blocks = set(blocks)
        self.on = set(on or [])              # (x, y)  : x is directly ON y
        self.on_table = set(on_table or [])  # x       : x is on the table

    # ---------- predicates ----------
    def is_on(self, x, y):
        return (x, y) in self.on

    def clear(self, x):
        """A block is clear if nothing is on top of it."""
        return not any(below == x for (_, below) in self.on)

    def is_on_table(self, x):
        return x in self.on_table

    # ---------- validity of a state ----------
    def validity_errors(self):
        errors = []
        for b in self.blocks:
            supports = [(x, y) for (x, y) in self.on if x == b]
            on_table = self.is_on_table(b)
            if len(supports) + int(on_table) != 1:
                errors.append(f"{b} must be supported by exactly one thing (table or block)")
        for y in self.blocks:
            above = [x for (x, below) in self.on if below == y]
            if len(above) > 1:
                errors.append(f"{y} has more than one block directly on it: {sorted(above)}")
        for (x, y) in self.on:
            if x == y:
                errors.append(f"{x} cannot be on itself")
            if x not in self.blocks or y not in self.blocks:
                errors.append(f"unknown block in on({x},{y})")
        # cycle check: following 'on' links downward must reach the table
        for b in self.blocks:
            seen, cur = set(), b
            while not self.is_on_table(cur):
                if cur in seen:
                    errors.append(f"cycle detected involving {b}")
                    break
                seen.add(cur)
                below = [y for (x, y) in self.on if x == cur]
                if not below:
                    break
                cur = below[0]
        return sorted(set(errors))

    def is_valid(self):
        return not self.validity_errors()

    # ---------- actions ----------
    def can_stack(self, x, y):
        return x != y and self.clear(x) and self.clear(y) and not self.is_on(x, y)

    def stack(self, x, y):
        """Move block x (must be clear) onto clear block y."""
        if not self.can_stack(x, y):
            print(f"  [INVALID] cannot stack {x} on {y} (both must be clear)")
            return False
        self.on_table.discard(x)
        self.on = {(a, b) for (a, b) in self.on if a != x}
        self.on.add((x, y))
        print(f"  stack({x},{y})")
        return True

    def unstack_to_table(self, x):
        if not self.clear(x):
            print(f"  [INVALID] {x} is not clear")
            return False
        self.on = {(a, b) for (a, b) in self.on if a != x}
        self.on_table.add(x)
        print(f"  put {x} on the table")
        return True

    # ---------- display ----------
    def towers(self):
        result = []
        for base in sorted(self.on_table):
            tower, cur = [base], base
            while True:
                above = [x for (x, y) in self.on if y == cur]
                if not above:
                    break
                cur = above[0]
                tower.append(cur)
            result.append(tower)
        return result

    def show(self):
        for t in self.towers():
            print("   ", " <- ".join(t), "  (bottom -> top)")
        print("    on      :", sorted(self.on))
        print("    on_table:", sorted(self.on_table))
        print("    clear   :", sorted(b for b in self.blocks if self.clear(b)))


def main():
    print("=== Initial state: A on B, B on table, C on table ===")
    w = BlocksWorld("ABC", on={("A", "B")}, on_table={"B", "C"})
    w.show()
    print("  valid state?", w.is_valid())

    print("\n=== Move sequence ===")
    w.stack("B", "C")           # invalid: B is not clear (A is on it)
    w.stack("A", "C")           # valid
    w.stack("B", "A")           # valid: B clear (A left), A clear
    w.show()
    print("  valid state?", w.is_valid())

    print("\n=== Invalid states ===")
    bad1 = BlocksWorld("ABC", on={("A", "C"), ("B", "C")}, on_table={"C"})
    print("State 1: A and B both on C ->", bad1.validity_errors())
    bad2 = BlocksWorld("AB", on={("A", "B"), ("B", "A")})
    print("State 2: A on B and B on A ->", bad2.validity_errors())
    bad3 = BlocksWorld("AB", on={("A", "B")}, on_table={"A", "B"})
    print("State 3: A on B and also on table ->", bad3.validity_errors())


if __name__ == "__main__":
    main()
