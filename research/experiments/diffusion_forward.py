"""DDPM forward process: x_t = sqrt(abar_t) x_0 + sqrt(1 - abar_t) eps (Ho et al., 2020)."""
import math
import random

T = 1000
BETAS = [1e-4 + (0.02 - 1e-4) * t / (T - 1) for t in range(T)]  # linear schedule


def alpha_bars():
    out, prod = [], 1.0
    for b in BETAS:
        prod *= 1 - b
        out.append(prod)
    return out


def noisy(x0, t, abar):
    return math.sqrt(abar[t]) * x0 + math.sqrt(1 - abar[t]) * random.gauss(0, 1)


if __name__ == "__main__":
    random.seed(0)
    abar = alpha_bars()
    print(f"{'t':>5} {'abar_t':>8} {'signal':>8} {'noise':>8}")
    for t in (0, 50, 250, 500, 750, 999):
        print(f"{t:>5} {abar[t]:8.4f} {math.sqrt(abar[t]):8.4f} {math.sqrt(1 - abar[t]):8.4f}")
    samples = [noisy(3.0, 999, abar) for _ in range(20_000)]
    mean = sum(samples) / len(samples)
    var = sum((s - mean) ** 2 for s in samples) / len(samples)
    print(f"x_0 = 3 at t=999: mean {mean:.3f}, var {var:.3f}  (close to N(0, 1))")
