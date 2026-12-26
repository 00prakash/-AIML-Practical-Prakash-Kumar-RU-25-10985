# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Tutorial 10: Prior, conditional and posterior probabilities for a diagnostic scenario.

Scenario: A factory sensor monitors machines.
   * 5% of machines are faulty                              -> prior       P(F)       = 0.05
   * if a machine is faulty, the alarm rings 90% of times   -> likelihood  P(A | F)   = 0.90
   * if a machine is fine, the alarm still rings 8% of times-> false alarm P(A | ~F)  = 0.08

Questions: (a) P(A)  (b) P(F | A)  (c) P(F | ~A)  (d) P(~F | A)

Run:  python T10_probability_calculations.py
"""
from fractions import Fraction as Fr

P_F = Fr(5, 100)
P_NF = 1 - P_F
P_A_F = Fr(90, 100)
P_A_NF = Fr(8, 100)


def show(label, value):
    print(f"  {label:<14} = {str(value):<10} = {float(value):.4f}")


def main():
    print("Given:")
    show("P(F)", P_F)
    show("P(~F)", P_NF)
    show("P(A|F)", P_A_F)
    show("P(A|~F)", P_A_NF)

    p_a = P_A_F * P_F + P_A_NF * P_NF                      # total probability
    print("\n(a) Total probability of the alarm")
    print("    P(A) = P(A|F)P(F) + P(A|~F)P(~F) = 0.90x0.05 + 0.08x0.95")
    show("P(A)", p_a)

    post = P_A_F * P_F / p_a                               # Bayes
    print("\n(b) Posterior probability the machine is faulty given the alarm")
    print("    P(F|A) = P(A|F)P(F) / P(A)")
    show("P(F|A)", post)

    p_na = 1 - p_a
    post_no_alarm = (1 - P_A_F) * P_F / p_na
    print("\n(c) Posterior probability of a fault although the alarm did NOT ring")
    print("    P(F|~A) = P(~A|F)P(F) / P(~A)")
    show("P(F|~A)", post_no_alarm)

    print("\n(d) Complement")
    show("P(~F|A)", 1 - post)

    print("\nInterpretation: the prior was 5%; a ringing alarm raises the belief to ~37%,")
    print("but most alarms are still false alarms because faulty machines are rare.")


if __name__ == "__main__":
    main()
