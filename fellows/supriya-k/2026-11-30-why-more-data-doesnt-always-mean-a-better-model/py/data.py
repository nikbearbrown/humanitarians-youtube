# Real data, bundled with scikit-learn:
# 442 diabetes patients (Efron et al.
# 2004). Ten measurements each, and a
# disease-progression score a year
# later (25 to 346).
from sklearn.datasets import (
    load_diabetes)
from sklearn.model_selection import (
    train_test_split)

d = load_diabetes(scaled=False)
X, y = d.data, d.target
BMI = [2]            # column 2 = BMI
ALL = list(range(10))


def split(cols, n_train, seed=6):
    # n_train patients to learn from;
    # everyone else is held back
    return train_test_split(
        X[:, cols], y,
        train_size=n_train,
        random_state=seed)


if __name__ == "__main__":
    print("patients:", len(y))
    print("measurements:", X.shape[1])
    print("score range:", y.min(), y.max())
