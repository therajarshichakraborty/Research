"""Inverted dropout keeps the expected activation unchanged (Srivastava et al., 2014)."""
import random


def dropout(xs, p, training=True):
    if not training or p == 0:
        return list(xs)
    keep = 1 - p
    return [x / keep if random.random() < keep else 0.0 for x in xs]


if __name__ == "__main__":
    random.seed(0)
    x = [1.0] * 100_000
    for p in (0.1, 0.5, 0.9):
        y = dropout(x, p)
        zeros = sum(1 for v in y if v == 0) / len(y)
        print(f"p={p}: mean activation {sum(y) / len(y):.3f}, fraction dropped {zeros:.3f}")
    print("eval mode is the identity:", dropout([1.0, 2.0], 0.5, training=False))
