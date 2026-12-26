# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 30: Loan Approval - distance-based (k-NN) and rule-based classifiers,
evaluated with confusion matrix, precision, recall and F1-score.

  Precision = TP / (TP + FP)      Recall = TP / (TP + FN)
  F1        = 2 * P * R / (P + R)

Run:  python P30_loan_approval_eval.py
"""
import numpy as np

rng = np.random.default_rng(11)
FEATURES = ["income(k)", "credit_score", "loan_amount(k)", "employment_years"]

# ---------------- synthetic applicant data ----------------
N = 120
income = rng.uniform(20, 150, N)
credit = rng.uniform(450, 850, N)
loan = rng.uniform(50, 600, N)
years = rng.uniform(0, 20, N)
X = np.column_stack([income, credit, loan, years])
risk = 0.35 * (credit - 450) / 400 + 0.30 * income / 150 - 0.25 * loan / 600 + 0.10 * years / 20
y = (risk + rng.normal(0, 0.04, N) > 0.33).astype(int)          # 1 = Approved


def rule_based(row):
    inc, cs, ln, yr = row
    if cs < 600:
        return 0
    if ln > 4 * inc:
        return 0
    return 1 if (cs >= 700 or yr >= 3) else 0


def knn_predict(Xtr, ytr, Xte, k=5):
    mu, sd = Xtr.mean(axis=0), Xtr.std(axis=0)                   # scale so no feature dominates
    A, B = (Xtr - mu) / sd, (Xte - mu) / sd
    d = np.sqrt(((B[:, None, :] - A[None, :, :]) ** 2).sum(axis=2))   # Euclidean distance
    nn = np.argsort(d, axis=1)[:, :k]
    return (ytr[nn].mean(axis=1) >= 0.5).astype(int)


def metrics(actual, pred):
    tp = int(np.sum((actual == 1) & (pred == 1)))
    tn = int(np.sum((actual == 0) & (pred == 0)))
    fp = int(np.sum((actual == 0) & (pred == 1)))
    fn = int(np.sum((actual == 1) & (pred == 0)))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    accuracy = (tp + tn) / len(actual)
    return dict(tp=tp, tn=tn, fp=fp, fn=fn, accuracy=accuracy, precision=precision, recall=recall, f1=f1)


def report(name, actual, pred):
    m = metrics(actual, pred)
    print(f"\n--- {name} ---")
    print("                 Pred Approved   Pred Rejected")
    print(f"  Actual Approved   {m['tp']:>8}        {m['fn']:>8}")
    print(f"  Actual Rejected   {m['fp']:>8}        {m['tn']:>8}")
    print(f"  Accuracy : {m['accuracy']:.3f}\n  Precision: {m['precision']:.3f}\n"
          f"  Recall   : {m['recall']:.3f}\n  F1-score : {m['f1']:.3f}")
    return m


def main():
    idx = rng.permutation(N)
    split = int(0.75 * N)
    tr, te = idx[:split], idx[split:]
    print(f"Applicants: {N} | approved rate {y.mean() * 100:.1f}% | train {len(tr)} / test {len(te)}")

    report("Rule-based classifier", y[te], np.array([rule_based(r) for r in X[te]]))
    for k in (1, 5, 11):
        report(f"Distance-based k-NN (k={k})", y[te], knn_predict(X[tr], y[tr], X[te], k))

    print("\nNew applicants (k-NN, k=5):")
    new = np.array([[95, 780, 200, 8], [35, 520, 450, 1], [60, 690, 250, 4]], dtype=float)
    for row, p in zip(new, knn_predict(X[tr], y[tr], new, 5)):
        print(f"  {dict(zip(FEATURES, row.tolist()))} -> {'APPROVED' if p else 'REJECTED'}")


if __name__ == "__main__":
    main()
