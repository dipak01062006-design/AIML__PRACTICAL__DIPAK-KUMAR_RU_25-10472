import numpy as np

# features: outlook, windy -> play
X = np.array([["sunny","no"], ["sunny","yes"], ["overcast","no"], ["rainy","no"],
              ["rainy","yes"], ["overcast","yes"], ["sunny","no"], ["rainy","no"]])
y = np.array(["no", "no", "yes", "yes", "no", "yes", "yes", "yes"])

def predict(sample):
    scores = {}
    for c in np.unique(y):
        Xc = X[y == c]
        score = len(Xc) / len(X)                       # prior
        for i, value in enumerate(sample):
            k = len(np.unique(X[:, i]))                # Laplace smoothing
            score *= (np.sum(Xc[:, i] == value) + 1) / (len(Xc) + k)
        scores[str(c)] = float(score)
    total = sum(scores.values())
    return {c: s / total for c, s in scores.items()}

probs = predict(["sunny", "no"])
for c, pr in probs.items():
    print(f"P(play={c}) = {pr:.3f}")
print("Prediction:", max(probs, key=probs.get))