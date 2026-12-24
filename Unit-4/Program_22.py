data = [  # humidity, temperature, weather
    ("high", "mild", "rain"), ("high", "cool", "rain"),
    ("high", "hot", "rain"), ("normal", "cool", "rain"),
    ("normal", "hot", "sunny"), ("normal", "mild", "sunny"),
    ("high", "hot", "sunny"), ("normal", "hot", "sunny"),
    ("normal", "mild", "sunny"), ("high", "mild", "rain"),
]

def predict(humidity, temp):
    scores = {}
    for label in {row[2] for row in data}:
        rows = [r for r in data if r[2] == label]
        prior = len(rows) / len(data)
        # Laplace smoothing
        ph = (sum(r[0] == humidity for r in rows) + 1) / (len(rows) + 2)
        pt = (sum(r[1] == temp for r in rows) + 1) / (len(rows) + 3)
        scores[label] = prior * ph * pt
    total = sum(scores.values())
    return {k: v / total for k, v in scores.items()}

h = input("Humidity (high/normal): ").strip().lower()
t = input("Temperature (hot/mild/cool): ").strip().lower()
probs = predict(h, t)
for k, v in probs.items():
    print(f"P({k}) = {v:.3f}")
print("Prediction:", max(probs, key=probs.get))