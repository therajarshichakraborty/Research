"""Rotary position embeddings: q.k depends only on the relative offset (Su et al., 2021)."""
import math
import random


def rotate(vec, pos, base=10000.0):
    d = len(vec)
    out = []
    for i in range(0, d, 2):
        theta = pos * base ** (-i / d)
        x, y = vec[i], vec[i + 1]
        out += [x * math.cos(theta) - y * math.sin(theta), x * math.sin(theta) + y * math.cos(theta)]
    return out


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


if __name__ == "__main__":
    random.seed(1)
    q = [random.gauss(0, 1) for _ in range(8)]
    k = [random.gauss(0, 1) for _ in range(8)]
    for m, n in ((5, 2), (105, 102), (1005, 1002)):
        print(f"q at {m:>4}, k at {n:>4} (offset {m - n}): {dot(rotate(q, m), rotate(k, n)):.6f}")
    print("norm preserved:", abs(dot(q, q) - dot(rotate(q, 7), rotate(q, 7))) < 1e-9)
