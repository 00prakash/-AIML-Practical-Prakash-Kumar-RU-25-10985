# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Tutorial 6: Model Map-Coloring as a CSP and trace backtracking search.

CSP  =  (Variables, Domains, Constraints)
  Variables  : WA, NT, SA, Q, NSW, V, T
  Domains    : {red, green, blue}  for every variable
  Constraints: neighbouring regions must have different colours

Run:  python T06_csp_backtracking_trace.py
"""
VARIABLES = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]
DOMAIN = ["red", "green", "blue"]
# variable ordering chosen so that the trace shows a real BACKTRACK
ORDER = ["WA", "NSW", "V", "NT", "Q", "SA", "T"]
NEIGHBOURS = {
    "WA": ["NT", "SA"], "NT": ["WA", "SA", "Q"], "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"], "NSW": ["Q", "SA", "V"], "V": ["SA", "NSW"], "T": [],
}
steps = {"assign": 0, "backtrack": 0}


def consistent(var, colour, assignment):
    return all(assignment.get(n) != colour for n in NEIGHBOURS[var])


def backtrack(assignment, depth=0):
    if len(assignment) == len(VARIABLES):
        return assignment
    var = next(v for v in ORDER if v not in assignment)
    pad = "  " * depth
    for colour in DOMAIN:
        if consistent(var, colour, assignment):
            steps["assign"] += 1
            print(f"{pad}assign {var} = {colour}")
            assignment[var] = colour
            result = backtrack(assignment, depth + 1)
            if result:
                return result
            del assignment[var]
            steps["backtrack"] += 1
            print(f"{pad}backtrack: remove {var} = {colour}")
        else:
            clash = [n for n in NEIGHBOURS[var] if assignment.get(n) == colour]
            print(f"{pad}{var} = {colour} rejected (conflicts with {clash})")
    return None


def main():
    print("Variables  :", VARIABLES)
    print("Order tried:", ORDER)
    print("Domains    :", DOMAIN)
    print("Constraints:", "WA!=NT, WA!=SA, NT!=SA, NT!=Q, SA!=Q, SA!=NSW, SA!=V, Q!=NSW, NSW!=V\n")
    solution = backtrack({})
    print("\nSolution:", solution)
    print(f"Assignments tried: {steps['assign']}, backtracks: {steps['backtrack']}")


if __name__ == "__main__":
    main()
