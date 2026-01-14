"""Scaled dot-product attention in pure Python (Vaswani et al., 2017)."""
import math
import random


def softmax(xs):
    m = max(xs)
    exps = [math.exp(x - m) for x in xs]
    total = sum(exps)
    return [e / total for e in exps]


def attention(queries, keys, values):
    d_k = len(keys[0])
    out = []
    for q in queries:
        scores = [sum(a * b for a, b in zip(q, k)) / math.sqrt(d_k) for k in keys]
        weights = softmax(scores)
        out.append([sum(w * v[j] for w, v in zip(weights, values)) for j in range(len(values[0]))])
    return out


if __name__ == "__main__":
    random.seed(0)
    n, d = 4, 8
    x = [[random.gauss(0, 1) for _ in range(d)] for _ in range(n)]
    y = attention(x, x, x)
    print("self-attention output shape:", len(y), "x", len(y[0]))
    # Why scale by sqrt(d_k)? The variance of q.k grows linearly with d_k.
    for d_k in (4, 64, 512):
        dots = [sum(random.gauss(0, 1) * random.gauss(0, 1) for _ in range(d_k)) for _ in range(2000)]
        var = sum(v * v for v in dots) / len(dots)
        print(f"d_k={d_k:>3}: var(q.k)={var:7.1f}  var(q.k/sqrt(d_k))={var / d_k:.2f}")
