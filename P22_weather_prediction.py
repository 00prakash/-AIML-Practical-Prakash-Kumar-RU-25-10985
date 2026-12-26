# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 22: Probabilistic (Naive Bayes) weather prediction from humidity and
temperature observations.

P(Weather | Temp, Humidity)  proportional to  P(Weather) * P(Temp|Weather) * P(Humidity|Weather)
Laplace smoothing is used so unseen combinations never get probability 0.

Run:  python P22_weather_prediction.py
"""
from collections import Counter, defaultdict

# (temperature C, humidity %, observed weather)
DATA = [
    (32, 35, "Sunny"), (30, 40, "Sunny"), (34, 30, "Sunny"), (29, 45, "Sunny"), (31, 38, "Sunny"),
    (27, 55, "Cloudy"), (25, 60, "Cloudy"), (24, 65, "Cloudy"), (22, 58, "Cloudy"), (26, 62, "Cloudy"),
    (23, 85, "Rainy"), (21, 90, "Rainy"), (24, 88, "Rainy"), (19, 92, "Rainy"), (22, 80, "Rainy"),
    (12, 50, "Cold"), (10, 60, "Cold"), (8, 45, "Cold"), (14, 55, "Cold"),
    (28, 75, "Rainy"), (30, 72, "Cloudy"),
]


def temp_band(t):
    return "cool" if t < 15 else "mild" if t < 26 else "warm" if t < 30 else "hot"


def humidity_band(h):
    return "low" if h < 45 else "medium" if h < 70 else "high"


class WeatherNB:
    def fit(self, data):
        self.class_counts = Counter(w for _, _, w in data)
        self.n = len(data)
        self.temp = defaultdict(Counter)
        self.hum = defaultdict(Counter)
        for t, h, w in data:
            self.temp[w][temp_band(t)] += 1
            self.hum[w][humidity_band(h)] += 1
        self.temp_values = {"cool", "mild", "warm", "hot"}
        self.hum_values = {"low", "medium", "high"}
        return self

    def predict_proba(self, t, h):
        tb, hb = temp_band(t), humidity_band(h)
        scores = {}
        for w, cnt in self.class_counts.items():
            prior = cnt / self.n
            p_t = (self.temp[w][tb] + 1) / (cnt + len(self.temp_values))
            p_h = (self.hum[w][hb] + 1) / (cnt + len(self.hum_values))
            scores[w] = prior * p_t * p_h
        z = sum(scores.values())
        return {w: s / z for w, s in scores.items()}


def main():
    model = WeatherNB().fit(DATA)
    print("Priors:", {w: round(c / model.n, 3) for w, c in model.class_counts.items()})
    print("\nPredictions (temperature, humidity):")
    for t, h in [(33, 30), (24, 62), (22, 90), (9, 50), (28, 74)]:
        proba = model.predict_proba(t, h)
        best = max(proba, key=proba.get)
        details = ", ".join(f"{w}: {p:.2f}" for w, p in sorted(proba.items(), key=lambda kv: -kv[1]))
        print(f"  {t:>2} C, {h:>2}% ({temp_band(t)}/{humidity_band(h)}) -> {best:<7} | {details}")

    correct = sum(max(model.predict_proba(t, h), key=model.predict_proba(t, h).get) == w for t, h, w in DATA)
    print(f"\nTraining accuracy: {correct}/{len(DATA)} = {100 * correct / len(DATA):.1f}%")


if __name__ == "__main__":
    main()
