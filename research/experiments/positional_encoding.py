"""Sinusoidal positional encodings (Vaswani et al., 2017)."""
import math


def encoding(pos, d_model=16):
    pe = []
    for i in range(0, d_model, 2):
        freq = 1.0 / (10000 ** (i / d_model))
        pe += [math.sin(pos * freq), math.cos(pos * freq)]
    return pe


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


if __name__ == "__main__":
    base = encoding(10)
    print("similarity of position 10 with nearby positions (decays with distance):")
    for offset in (0, 1, 2, 5, 10, 20, 40):
        print(f"  +{offset:<3} {dot(base, encoding(10 + offset)):6.2f}")
    # sin(a)sin(b) + cos(a)cos(b) = cos(a - b): only the offset matters
    print("pos 3 vs 8:", round(dot(encoding(3), encoding(8)), 4),
          " pos 50 vs 55:", round(dot(encoding(50), encoding(55)), 4))
