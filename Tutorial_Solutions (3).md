# Unit 3 - Tutorial Solutions
**Name:** Prakash Kumar | **Roll No:** ERP:RU-25-10985
*Knowledge Representation and Reasoning*

---

## Tutorial 7 - Converting English sentences to propositional and predicate logic

**Symbols:** `->` implies, `&` and, `|` or, `~` not, `A` for all, `E` there exists.

| # | English sentence | Propositional logic | Predicate (First-Order) logic |
|---|------------------|---------------------|-------------------------------|
| 1 | If it rains, then the ground is wet. | R -> W  (R: it rains, W: ground is wet) | Rains -> Wet(Ground) |
| 2 | Ravi is a student and he is hardworking. | S & H  (S: Ravi is a student, H: Ravi is hardworking) | Student(Ravi) & Hardworking(Ravi) |
| 3 | All students are intelligent. | *(not expressible - needs quantifiers)* | Ax ( Student(x) -> Intelligent(x) ) |
| 4 | Some birds cannot fly. | *(not expressible)* | Ex ( Bird(x) & ~Fly(x) ) |
| 5 | Every person has a mother. | *(not expressible)* | Ax ( Person(x) -> Ey Mother(y, x) ) |
| 6 | Either the engine is faulty or the fuel is empty, but not both. | (E | F) & ~(E & F) | Faulty(Engine) XOR Empty(Fuel) |
| 7 | No student is both lazy and successful. | *(not expressible)* | ~Ex ( Student(x) & Lazy(x) & Successful(x) ) |

**Remarks**
* Propositional logic handles whole statements (true/false) and connectives only.
* Predicate logic adds objects, predicates/relations, functions and the quantifiers A and E, so it can express generalisations.
* "All ... are ..." uses **A with ->** (never A with &); "Some ... are ..." uses **E with &**.

---

## Tutorial 8 - Resolution refutation

**Method:** Convert all premises to CNF (clauses), add the **negation of the theorem**, and repeatedly resolve pairs of clauses until the **empty clause** `[]` appears. That is a contradiction, so the theorem is proved.

### Example A (propositional)
**Given:** (1) P -> Q  (2) Q -> R  (3) P     **Prove:** R

CNF clauses:

| No. | Clause | Source |
|-----|--------|--------|
| 1 | ~P v Q | premise 1 |
| 2 | ~Q v R | premise 2 |
| 3 | P | premise 3 |
| 4 | ~R | negated goal |

Resolution steps:

| Step | Resolve | Result |
|------|---------|--------|
| 5 | clause 4 (~R) with clause 2 (~Q v R) | ~Q |
| 6 | clause 5 (~Q) with clause 1 (~P v Q) | ~P |
| 7 | clause 6 (~P) with clause 3 (P) | **[ ] (empty clause)** |

Contradiction reached, so **R is proved**.

### Example B (first-order logic, with unification)
**Given:** (1) All humans are mortal. (2) Socrates is human.   **Prove:** Mortal(Socrates)

| No. | Clause | Source |
|-----|--------|--------|
| 1 | ~Human(x) v Mortal(x) | Ax(Human(x) -> Mortal(x)) |
| 2 | Human(Socrates) | fact |
| 3 | ~Mortal(Socrates) | negated goal |

* Resolve 3 with 1: unify Mortal(Socrates) with Mortal(x), substitution **{x/Socrates}**, giving `~Human(Socrates)`.
* Resolve `~Human(Socrates)` with 2 -> **[ ]**. Theorem proved.

(Practical 15 `P15_resolution_unification.py` automates this, including the "John likes peanuts" problem.)

---

## Tutorial 9 - Five IF-THEN rules for car trouble diagnosis

| Rule | IF (conditions) | THEN (conclusion / action) |
|------|-----------------|----------------------------|
| R1 | the engine does not crank AND the headlights are dim | the battery is weak -> recharge or jump-start the battery |
| R2 | the engine cranks AND the car will not start AND the fuel gauge shows empty | the car is out of fuel -> refuel the vehicle |
| R3 | the engine cranks AND the car will not start AND there is a smell of petrol | the engine is flooded -> wait 15 minutes, then restart |
| R4 | the engine is overheating AND the coolant level is low | there is a coolant leak -> take the car to a mechanic |
| R5 | there is a squealing noise when braking AND the brake pedal feels soft | the brake pads are worn -> replace brake pads immediately |

**Notes**
* These are *production rules*; an expert system's inference engine applies them with **forward chaining** (data-driven, from symptoms to causes) or **backward chaining** (goal-driven, from a suspected cause back to symptoms).
* Conflict resolution decides which rule fires first when several match (priority, specificity, recency).
* Implemented in `P18_fault_diagnosis_expert.py`.
