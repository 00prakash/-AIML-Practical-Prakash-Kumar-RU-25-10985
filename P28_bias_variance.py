# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 28: Bias-Variance tradeoff - k-Nearest-Neighbour classifier with varying complexity.

  small k  -> flexible model  -> LOW bias, HIGH variance (overfits)
  large k  -> smooth model    -> HIGH bias, LOW variance (underfits)

Bias proxy     : error of the "majority" prediction over many resampled training sets
Variance proxy : how much predictions on the same test point flip between resampled training sets

Run:  python P28_bias_variance.py
"""
import numpy as np

rng = np.random.default_rng(0)


def make_data(n):
    """Two noisy, overlapping, non-linear classes (two interleaved half-moons)."""
    t = rng.uniform(0, np.pi, n)
    cls = rng.integers(0, 2, n)
    x1 = np.where(cls == 0, np.cos(t), 1 - np.cos(t))
    x2 = np.where(cls == 0, np.sin(t), 0.5 - np.sin(t))
    return np.column_stack([x1, x2]) + rng.normal(0, 0.28, (n, 2)), cls


def knn_predict(Xtr, ytr, Xte, k):
    d = ((Xte[:, None, :] - Xtr[None, :, :]) ** 2).sum(axis=2)       # squared distances
    nearest = np.argsort(d, axis=1)[:, :k]
    return (ytr[nearest].mean(axis=1) >= 0.5).astype(int)


def main():
    Xtr, ytr = make_data(150)
    Xte, yte = make_data(400)
    ks = [1, 3, 5, 9, 15, 25, 45, 75, 150]
    rounds = 40

    print(f"{'k':>4}{'train acc':>11}{'test acc':>10}{'bias proxy':>12}{'variance proxy':>16}")
    results = []
    for k in ks:
        tr_acc = np.mean(knn_predict(Xtr, ytr, Xtr, k) == ytr) * 100
        te_acc = np.mean(knn_predict(Xtr, ytr, Xte, k) == yte) * 100
        preds = []
        for _ in range(rounds):                                       # bootstrap resamples
            idx = rng.integers(0, len(Xtr), len(Xtr))
            preds.append(knn_predict(Xtr[idx], ytr[idx], Xte, min(k, len(Xtr))))
        preds = np.array(preds)
        p1 = preds.mean(axis=0)
        main_pred = (p1 >= 0.5).astype(int)
        bias = np.mean(main_pred != yte)
        variance = np.mean(np.minimum(p1, 1 - p1))
        results.append((k, tr_acc, te_acc, bias, variance))
        print(f"{k:>4}{tr_acc:>10.1f}%{te_acc:>9.1f}%{bias:>12.3f}{variance:>16.3f}")

    best = max(results, key=lambda r: r[2])
    print("\nDiagnosis (relative to the best test accuracy):")
    for k, tr_acc, te_acc, _, _ in results:
        if te_acc >= best[2] - 3:
            verdict = "good balance"
        elif k < best[0]:
            verdict = "overfitting (low bias, high variance)"
        else:
            verdict = "underfitting (high bias, low variance)"
        print(f"  k = {k:>3}: {verdict}")
    print(f"\nBest test accuracy at k = {best[0]} ({best[2]:.1f}%).")
    print("Observe: as k increases, variance falls while bias rises -> the tradeoff.")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        ks_, tr_, te_, bi_, va_ = zip(*results)
        fig, ax = plt.subplots(1, 2, figsize=(11, 4))
        ax[0].plot(ks_, tr_, "o-", label="Train accuracy")
        ax[0].plot(ks_, te_, "s-", label="Test accuracy")
        ax[0].set(xscale="log", xlabel="k (higher = simpler model)", ylabel="Accuracy (%)", title="Train vs test accuracy")
        ax[0].legend(); ax[0].grid(alpha=.3)
        ax[1].plot(ks_, bi_, "o-", label="Bias proxy")
        ax[1].plot(ks_, va_, "s-", label="Variance proxy")
        ax[1].set(xscale="log", xlabel="k (higher = simpler model)", title="Bias vs variance")
        ax[1].legend(); ax[1].grid(alpha=.3)
        fig.tight_layout()
        fig.savefig("bias_variance.png", dpi=150)
        print("Saved plot: bias_variance.png")
    except ImportError:
        pass


if __name__ == "__main__":
    main()
