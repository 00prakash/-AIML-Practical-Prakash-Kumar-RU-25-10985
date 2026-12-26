# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 19: Conditional and posterior probabilities using Bayes' Theorem
for diagnostic scenarios.

        P(H|E) = P(E|H) * P(H) / P(E)
        P(E)   = P(E|H) * P(H) + P(E|~H) * P(~H)      (total probability)

Run:  python P19_bayes_theorem.py
"""


def bayes(prior, sensitivity, false_positive_rate):
    """Return (P(E), posterior P(H|E), P(H|~E)) for a positive test result E."""
    p_e = sensitivity * prior + false_positive_rate * (1 - prior)
    posterior = sensitivity * prior / p_e
    p_h_given_not_e = (1 - sensitivity) * prior / (1 - p_e)
    return p_e, posterior, p_h_given_not_e


def scenario(title, hypothesis, evidence, prior, sens, fpr):
    p_e, post, post_neg = bayes(prior, sens, fpr)
    print(f"\n=== {title} ===")
    print(f"Prior          P({hypothesis})            = {prior:.4f}")
    print(f"Sensitivity    P({evidence}|{hypothesis})        = {sens:.4f}")
    print(f"False positive P({evidence}|~{hypothesis})       = {fpr:.4f}")
    print(f"Evidence       P({evidence})               = {p_e:.4f}")
    print(f"POSTERIOR      P({hypothesis}|{evidence})        = {post:.4f}  ({post * 100:.2f}%)")
    print(f"               P({hypothesis}|~{evidence})       = {post_neg:.6f}")


def main():
    scenario("Medical test: disease affects 1% of people", "Disease", "Positive",
             prior=0.01, sens=0.95, fpr=0.05)
    scenario("Rarer disease (0.1%) with the same test", "Disease", "Positive",
             prior=0.001, sens=0.95, fpr=0.05)
    scenario("Spam filter: 'free' appears in a mail", "Spam", "Free",
             prior=0.40, sens=0.60, fpr=0.05)
    scenario("Fault diagnosis: alarm light shows a machine fault", "Fault", "Alarm",
             prior=0.02, sens=0.99, fpr=0.03)

    # sequential updating: use yesterday's posterior as today's prior (two positive tests)
    print("\n=== Sequential update: two independent positive tests ===")
    prior = 0.01
    for k in (1, 2):
        _, prior, _ = bayes(prior, 0.95, 0.05)
        print(f"After positive test {k}: P(Disease) = {prior:.4f}")

    # table of all joint probabilities
    p, sens, fpr = 0.01, 0.95, 0.05
    print("\nJoint probability table (prior 1%):")
    print(f"  Disease  & Positive: {p * sens:.4f}")
    print(f"  Disease  & Negative: {p * (1 - sens):.4f}")
    print(f"  Healthy  & Positive: {(1 - p) * fpr:.4f}")
    print(f"  Healthy  & Negative: {(1 - p) * (1 - fpr):.4f}")


if __name__ == "__main__":
    main()
