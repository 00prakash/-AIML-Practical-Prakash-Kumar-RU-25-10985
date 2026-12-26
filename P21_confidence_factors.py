# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 21: Uncertain reasoning with confidence factors (MYCIN-style certainty factors)
and probability weights for rule-based outcomes.

CF values lie in [-1, 1]:  +1 certainly true, 0 unknown, -1 certainly false.
  * Rule conclusion CF = CF(rule) * min(CF of the premises)      (AND of premises)
  * Two rules supporting the SAME conclusion are combined:
        both > 0 :  CF1 + CF2 * (1 - CF1)
        both < 0 :  CF1 + CF2 * (1 + CF1)
        mixed    :  (CF1 + CF2) / (1 - min(|CF1|, |CF2|))

Run:  python P21_confidence_factors.py
"""


def combine(cf1, cf2):
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    if cf1 <= 0 and cf2 <= 0:
        return cf1 + cf2 * (1 + cf1)
    return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))


# evidence with the user's confidence in each observation
evidence = {"fever": 0.9, "cough": 0.8, "headache": 0.6, "sore_throat": 0.7, "rash": 0.2}

# (premises, conclusion, rule_cf)
RULES = [
    (["fever", "cough"],            "flu",          0.7),
    (["fever", "headache"],         "flu",          0.5),
    (["sore_throat", "cough"],      "cold",         0.6),
    (["fever", "rash"],             "measles",      0.8),
    (["headache", "sore_throat"],   "flu",         -0.2),     # weak evidence against flu
]


def infer(evidence, rules):
    beliefs = {}
    for premises, conclusion, rule_cf in rules:
        if all(p in evidence for p in premises):
            premise_cf = min(evidence[p] for p in premises)
            cf = rule_cf * premise_cf
            print(f"  IF {' AND '.join(premises):<24} THEN {conclusion:<8} "
                  f"CF = {rule_cf:+.2f} x min({premise_cf:.2f}) = {cf:+.3f}")
            beliefs[conclusion] = combine(beliefs[conclusion], cf) if conclusion in beliefs else cf
    return beliefs


def label(cf):
    return ("definite" if cf >= 0.8 else "probable" if cf >= 0.5 else
            "possible" if cf > 0.2 else "unlikely / unknown")


def main():
    print("Evidence:", evidence)
    print("\nRule evaluation:")
    beliefs = infer(evidence, RULES)

    print("\nCombined belief per hypothesis (ranked):")
    for h, cf in sorted(beliefs.items(), key=lambda kv: -kv[1]):
        print(f"  {h:<8} CF = {cf:+.3f}   -> {label(cf)}")

    print("\nProbability weights (normalised positive beliefs):")
    pos = {h: cf for h, cf in beliefs.items() if cf > 0}
    total = sum(pos.values())
    for h, cf in sorted(pos.items(), key=lambda kv: -kv[1]):
        print(f"  {h:<8} weight = {cf / total:.3f}")


if __name__ == "__main__":
    main()
