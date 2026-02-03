"""LayerNorm vs RMSNorm on a single vector (Ba et al., 2016; Zhang & Sennrich, 2019)."""
import math


def layer_norm(x, eps=1e-5):
    mean = sum(x) / len(x)
    var = sum((v - mean) ** 2 for v in x) / len(x)
    return [(v - mean) / math.sqrt(var + eps) for v in x]


def rms_norm(x, eps=1e-5):
    rms = math.sqrt(sum(v * v for v in x) / len(x) + eps)
    return [v / rms for v in x]


def stats(x):
    mean = sum(x) / len(x)
    return mean, math.sqrt(sum((v - mean) ** 2 for v in x) / len(x))


if __name__ == "__main__":
    x = [3.0, 5.0, 7.0, 9.0, 21.0]
    for name, fn in (("layer_norm", layer_norm), ("rms_norm", rms_norm)):
        y = fn(x)
        mean, std = stats(y)
        print(f"{name:<10} mean={mean:+.3f} std={std:.3f} -> {[round(v, 2) for v in y]}")
    same = all(abs(a - b) < 1e-6 for a, b in zip(layer_norm(x), layer_norm([10 * v for v in x])))
    print("scale-invariant:", same)
