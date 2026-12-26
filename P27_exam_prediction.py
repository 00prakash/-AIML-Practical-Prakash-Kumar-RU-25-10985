# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 27: Student Exam Performance Prediction from attendance and internal marks.

Two approaches:  (A) transparent rule-based predictor
                 (B) logistic regression trained from scratch with NumPy (gradient descent)

Run:  python P27_exam_prediction.py
"""
import numpy as np

rng = np.random.default_rng(42)

# ---------------- synthetic dataset: attendance (%), internal marks (/50) ----------------
N = 80
attendance = rng.uniform(40, 100, N)
internal = np.clip(rng.normal(0.35 * attendance + 8, 7), 0, 50)
score = 0.5 * attendance / 100 + 0.5 * internal / 50 + rng.normal(0, 0.06, N)
passed = (score > 0.55).astype(int)
X = np.column_stack([attendance, internal])
y = passed


# ---------------- (A) rule based ----------------
def rule_predict(att, internal_marks):
    if att < 60:                 # detained / not eligible
        return 0
    if internal_marks >= 25:
        return 1
    if att >= 80 and internal_marks >= 18:
        return 1
    return 0


# ---------------- (B) logistic regression ----------------
class LogisticModel:
    def fit(self, X, y, lr=0.5, epochs=3000):
        self.mu, self.sd = X.mean(axis=0), X.std(axis=0)
        Z = (X - self.mu) / self.sd
        self.w, self.b = np.zeros(Z.shape[1]), 0.0
        for _ in range(epochs):
            p = 1 / (1 + np.exp(-(Z @ self.w + self.b)))
            self.w -= lr * Z.T @ (p - y) / len(y)
            self.b -= lr * np.mean(p - y)
        return self

    def proba(self, X):
        Z = (np.atleast_2d(X) - self.mu) / self.sd
        return 1 / (1 + np.exp(-(Z @ self.w + self.b)))

    def predict(self, X):
        return (self.proba(X) >= 0.5).astype(int)


def accuracy(a, b):
    return np.mean(np.asarray(a) == np.asarray(b)) * 100


def main():
    idx = rng.permutation(N)
    tr, te = idx[:60], idx[60:]
    print(f"Dataset: {N} students | pass rate {y.mean() * 100:.1f}% | train {len(tr)}, test {len(te)}")

    rule_pred = np.array([rule_predict(a, m) for a, m in X[te]])
    print(f"\n(A) Rule-based accuracy on test set : {accuracy(rule_pred, y[te]):.1f}%")

    model = LogisticModel().fit(X[tr], y[tr])
    print(f"(B) Logistic regression - train acc  : {accuracy(model.predict(X[tr]), y[tr]):.1f}%")
    print(f"                          test acc   : {accuracy(model.predict(X[te]), y[te]):.1f}%")

    print("\nPredictions for new students:")
    print(f"{'Attendance':>11}{'Internal/50':>13}{'Rule':>8}{'ML P(pass)':>12}{'ML':>7}")
    for att, mk in [(92, 40), (75, 22), (55, 35), (85, 15), (65, 12)]:
        p = model.proba([att, mk])[0]
        print(f"{att:>10}%{mk:>13}{'Pass' if rule_predict(att, mk) else 'Fail':>8}"
              f"{p:>12.2f}{'Pass' if p >= .5 else 'Fail':>7}")


if __name__ == "__main__":
    main()
