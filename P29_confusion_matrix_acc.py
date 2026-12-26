# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 29: Accuracy of a classifier from a confusion matrix (TP, TN, FP, FN).

                       Predicted Positive   Predicted Negative
        Actual Positive        TP                  FN
        Actual Negative        FP                  TN

        Accuracy = (TP + TN) / (TP + TN + FP + FN) x 100

Run:  python P29_confusion_matrix_acc.py
"""


def confusion_counts(actual, predicted, positive=1):
    tp = sum(a == positive and p == positive for a, p in zip(actual, predicted))
    tn = sum(a != positive and p != positive for a, p in zip(actual, predicted))
    fp = sum(a != positive and p == positive for a, p in zip(actual, predicted))
    fn = sum(a == positive and p != positive for a, p in zip(actual, predicted))
    return tp, tn, fp, fn


def show_matrix(tp, tn, fp, fn):
    print("\n                 Predicted +   Predicted -")
    print(f"  Actual +   {tp:>10}    {fn:>10}      (TP, FN)")
    print(f"  Actual -   {fp:>10}    {tn:>10}      (FP, TN)")


def accuracy_percent(tp, tn, fp, fn):
    total = tp + tn + fp + fn
    return 100 * (tp + tn) / total if total else 0.0


def main():
    # ---- Part 1: counts computed from label lists (1 = spam, 0 = not spam) ----
    actual    = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0]
    predicted = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 1, 0]
    tp, tn, fp, fn = confusion_counts(actual, predicted)
    print("PART 1: from actual / predicted labels")
    print("  Actual   :", actual)
    print("  Predicted:", predicted)
    show_matrix(tp, tn, fp, fn)
    print(f"  TP={tp}  TN={tn}  FP={fp}  FN={fn}")
    print(f"  Accuracy = ({tp} + {tn}) / {tp + tn + fp + fn} = {accuracy_percent(tp, tn, fp, fn):.2f}%")

    # ---- Part 2: user-entered / given confusion matrix ----
    print("\nPART 2: given matrix  TP=50, TN=35, FP=10, FN=5")
    show_matrix(50, 35, 10, 5)
    print(f"  Accuracy = {accuracy_percent(50, 35, 10, 5):.2f}%")

    # ---- Part 3: why accuracy alone can mislead (imbalanced data) ----
    print("\nPART 3: accuracy paradox - 1000 patients, 10 sick; model predicts 'healthy' for everyone")
    show_matrix(0, 990, 0, 10)
    print(f"  Accuracy = {accuracy_percent(0, 990, 0, 10):.1f}%  but it detects 0 sick patients!")


if __name__ == "__main__":
    main()
