from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_moons(n_samples=500, noise=0.3, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42)

print("Depth  Train error  Test error")
for depth in [1, 2, 3, 5, 8, 12, None]:
    model = DecisionTreeClassifier(max_depth=depth, random_state=42)
    model.fit(X_train, y_train)
    train_err = 1 - model.score(X_train, y_train)
    test_err = 1 - model.score(X_test, y_test)
    print(f"{str(depth):5}  {train_err:11.3f}  {test_err:10.3f}")

print("\nSmall depth: high bias (underfitting)")
print("Very large depth: high variance (overfitting)")