# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 17: Legal Eligibility Checker (voting, driving, employment) with rules.

Each rule is an IF-condition -> reason pair. A person is eligible only if ALL rules
for that activity are satisfied; failed rules are reported as reasons.

Run:  python P17_legal_eligibility.py          (demo)
      python P17_legal_eligibility.py -i       (interactive)
"""
import sys

RULES = {
    "voting": [
        ("Age must be at least 18",              lambda p: p["age"] >= 18),
        ("Must be a citizen",                    lambda p: p["citizen"]),
        ("Must be registered on the voter list", lambda p: p["registered"]),
        ("Must not be disqualified by a court",  lambda p: not p["disqualified"]),
    ],
    "driving": [
        ("Age must be at least 18 (16 for gearless two-wheelers)", lambda p: p["age"] >= 18 or (p["age"] >= 16 and p["gearless_only"])),
        ("Must have passed the driving test",    lambda p: p["passed_test"]),
        ("Must have adequate eyesight",          lambda p: p["eyesight_ok"]),
        ("Licence must not be suspended",        lambda p: not p["disqualified"]),
    ],
    "employment": [
        ("Age must be at least 18 (14-17 only for non-hazardous work)", lambda p: p["age"] >= 18 or (p["age"] >= 14 and not p["hazardous_job"])),
        ("Must have valid ID proof",             lambda p: p["has_id"]),
        ("Must have a legal right to work",      lambda p: p["citizen"] or p["work_permit"]),
    ],
}


def check(person, activity):
    failures = [msg for msg, cond in RULES[activity] if not cond(person)]
    return (not failures), failures


def report(person):
    print(f"\n{person['name']} (age {person['age']})")
    for activity in RULES:
        ok, why = check(person, activity)
        print(f"  {activity.capitalize():<11}: {'ELIGIBLE' if ok else 'NOT ELIGIBLE'}")
        for w in why:
            print(f"      - {w}")


def base(**kw):
    p = dict(name="?", age=0, citizen=True, registered=False, disqualified=False, passed_test=False,
             eyesight_ok=True, gearless_only=False, hazardous_job=False, has_id=True, work_permit=False)
    p.update(kw)
    return p


def ask_bool(q):
    return input(q + " (y/n): ").strip().lower().startswith("y")


def interactive():
    p = base(name=input("Name: "), age=int(input("Age: ")))
    p["citizen"] = ask_bool("Citizen?")
    p["registered"] = ask_bool("Registered voter?")
    p["disqualified"] = ask_bool("Disqualified / licence suspended?")
    p["passed_test"] = ask_bool("Passed driving test?")
    p["eyesight_ok"] = ask_bool("Eyesight adequate?")
    p["has_id"] = ask_bool("Have valid ID proof?")
    p["work_permit"] = ask_bool("Have a work permit (if not a citizen)?")
    report(p)


def main():
    if "-i" in sys.argv:
        interactive()
        return
    for person in [
        base(name="Asha", age=25, registered=True, passed_test=True),
        base(name="Rohan", age=17, passed_test=True, gearless_only=True),
        base(name="John (foreign national)", age=30, citizen=False, registered=False,
             passed_test=True, work_permit=True),
        base(name="Meena", age=15, has_id=True, hazardous_job=True),
    ]:
        report(person)


if __name__ == "__main__":
    main()
