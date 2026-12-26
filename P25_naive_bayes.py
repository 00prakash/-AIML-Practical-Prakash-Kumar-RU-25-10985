# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 25: Naive Bayes classifier on a small dataset (implemented with NumPy;
scikit-learn's GaussianNB is used only as an optional cross-check).

For each class c:  P(c | x)  proportional to  P(c) * PRODUCT_i  N(x_i ; mean_ci, var_ci)

Run:  python P25_naive_bayes.py
"""
import numpy as np

# Features: [study_hours_per_day, attendance_percent]   Label: 1 = Pass, 0 = Fail
X = np.array([[1, 55], [2, 60], [1.5, 50], [2, 65], [3, 62], [0.5, 45], [1, 58],
              [4, 85], [5, 90], [3.5, 80], [4.5, 88], [6, 95], [5, 78], [3, 82]], dtype=float)
y = np.array([0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1])
FEATURES = ["study_hours", "attendance"]


class GaussianNaiveBayes:
    def fit(self, X, y):
        self.classes = np.unique(y)
        self.prior = {c: np.mean(y == c) for c in self.classes}
        self.mean = {c: X[y == c].mean(axis=0) for c in self.classes}
        self.var = {c: X[y == c].var(axis=0) + 1e-9 for c in self.classes}
        return self

    def _likelihood(self, x, c):
        return np.exp(-(x - self.mean[c]) ** 2 / (2 * self.var[c])) / np.sqrt(2 * np.pi * self.var[c])

    def predict_proba(self, x):
        x = np.asarray(x, dtype=float)
        joint = {c: self.prior[c] * np.prod(self._likelihood(x, c)) for c in self.classes}
        z = sum(joint.values())
        return {c: joint[c] / z for c in self.classes}

    def predict(self, x):
        p = self.predict_proba(x)
        return max(p, key=p.get)


def main():
    nb = GaussianNaiveBayes().fit(X, y)
    print("Class priors:", {("Pass" if c else "Fail"): round(float(p), 3) for c, p in nb.prior.items()})
    for c in nb.classes:
        name = "Pass" if c else "Fail"
        print(f"  {name}: mean = {dict(zip(FEATURES, nb.mean[c].round(2).tolist()))}, "
              f"variance = {dict(zip(FEATURES, nb.var[c].round(2).tolist()))}")

    print("\nPredictions for new students (hours, attendance%):")
    for sample in [(5, 88), (1, 52), (3, 70), (2.5, 75)]:
        p = nb.predict_proba(sample)
        label = "Pass" if nb.predict(sample) else "Fail"
        print(f"  {sample} -> P(Fail)={p[0]:.3f}, P(Pass)={p[1]:.3f}  => {label}")

    acc = np.mean([nb.predict(x) == t for x, t in zip(X, y)])
    print(f"\nTraining accuracy: {acc * 100:.1f}%")

    try:                                              # optional cross-check
        from sklearn.naive_bayes import GaussianNB
        sk = GaussianNB().fit(X, y)
        print("scikit-learn P(Pass) for (5,88):", round(sk.predict_proba([[5, 88]])[0][1], 3),
              "| ours:", round(nb.predict_proba((5, 88))[1], 3))
    except ImportError:
        print("(scikit-learn not installed - skipped cross-check)")


if __name__ == "__main__":
    main()
