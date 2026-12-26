# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 26: Min-Max Scaling (normalisation) and Standardisation (z-score) with pandas.

Min-Max :  x' = (x - min) / (max - min)          -> range [0, 1]
Z-score :  z  = (x - mean) / std                 -> mean 0, std 1

Run:  python P26_scaling_standardization.py
"""
import pandas as pd

pd.set_option("display.width", 120)

df = pd.DataFrame({
    "Age":        [22, 25, 31, 38, 45, 52, 29, 60],
    "Salary":     [28000, 35000, 52000, 61000, 90000, 120000, 47000, 150000],
    "Experience": [0, 2, 7, 12, 18, 25, 5, 35],
})


def min_max(data):
    return (data - data.min()) / (data.max() - data.min())


def standardize(data):
    return (data - data.mean()) / data.std(ddof=0)        # population std, like scikit-learn


def main():
    print("Original data:\n", df, sep="")
    print("\nSummary:\n", df.describe().loc[["min", "max", "mean", "std"]].round(2), sep="")

    mm = min_max(df)
    print("\nMin-Max scaled (0..1):\n", mm.round(3), sep="")
    print("min:", mm.min().tolist(), "| max:", mm.max().tolist())

    z = standardize(df)
    print("\nStandardised (z-score):\n", z.round(3), sep="")
    print("mean:", z.mean().round(6).tolist(), "| std:", z.std(ddof=0).round(6).tolist())

    # scaling a NEW value with the TRAINING min/max (important in ML pipelines)
    new_salary = 75000
    scaled = (new_salary - df["Salary"].min()) / (df["Salary"].max() - df["Salary"].min())
    print(f"\nNew salary {new_salary} -> min-max {scaled:.3f}")

    # inverse transform
    restored = mm["Salary"] * (df["Salary"].max() - df["Salary"].min()) + df["Salary"].min()
    print("Inverse transform recovers original salaries:", restored.round(0).astype(int).tolist())

    try:                                                  # optional cross-check
        from sklearn.preprocessing import MinMaxScaler, StandardScaler
        ok1 = abs(MinMaxScaler().fit_transform(df) - mm.values).max() < 1e-9
        ok2 = abs(StandardScaler().fit_transform(df) - z.values).max() < 1e-9
        print(f"\nMatches scikit-learn -> MinMaxScaler: {ok1}, StandardScaler: {ok2}")
    except ImportError:
        pass


if __name__ == "__main__":
    main()
