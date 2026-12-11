"""Live demo of the handwritten-digit model from my machine learning project (ml1.py).

Trains the same k-nearest neighbors classifier, on the same train/test split
(random_state=11), the first time it is needed, then keeps it in memory.
"""
import random
from functools import lru_cache


@lru_cache(maxsize=1)
def digits_model():
    # Imported here so the rest of the site doesn't load scikit-learn until the demo is used.
    from sklearn.datasets import load_digits
    from sklearn.model_selection import train_test_split
    from sklearn.neighbors import KNeighborsClassifier

    digits = load_digits()
    x_train, x_test, y_train, y_test = train_test_split(digits.data, digits.target, random_state=11)
    knn = KNeighborsClassifier()
    knn.fit(X=x_train, y=y_train)
    predicted = knn.predict(X=x_test)
    return {
        "x_test": x_test,
        "expected": [int(e) for e in y_test],
        "predicted": [int(p) for p in predicted],
        "train_size": len(x_train),
        "test_size": len(x_test),
    }


def _item(model, i):
    return {
        "pixels": [int(v) for v in model["x_test"][i]],   # 64 values, 0 (white) to 16 (black)
        "predicted": model["predicted"][i],
        "expected": model["expected"][i],
        "correct": model["predicted"][i] == model["expected"][i],
    }


def sample_digits(count=12, mistakes_only=False):
    model = digits_model()
    indexes = range(model["test_size"])
    if mistakes_only:
        indexes = [i for i in indexes if model["predicted"][i] != model["expected"][i]]
    chosen = random.sample(list(indexes), min(count, len(indexes)))
    correct_total = sum(p == e for p, e in zip(model["predicted"], model["expected"]))
    return {
        "digits": [_item(model, i) for i in chosen],
        "test_size": model["test_size"],
        "train_size": model["train_size"],
        "correct_total": correct_total,
        "accuracy": round(100 * correct_total / model["test_size"], 2),
    }
