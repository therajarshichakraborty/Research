"""Compute-optimal model size from the Chinchilla rule of thumb: C = 6 N D and D = 20 N."""
import math

TOKENS_PER_PARAM = 20


def optimal(compute_flops):
    n = math.sqrt(compute_flops / (6 * TOKENS_PER_PARAM))
    return n, TOKENS_PER_PARAM * n


if __name__ == "__main__":
    print(f"{'compute (FLOPs)':>16} {'params':>10} {'tokens':>10}")
    for c in (1e19, 1e21, 5.76e23, 1e25):
        n, d = optimal(c)
        print(f"{c:16.2e} {n / 1e9:9.2f}B {d / 1e9:9.0f}B")
    print("Chinchilla (70B x 1.4T tokens):", f"{6 * 70e9 * 1.4e12:.2e}", "FLOPs")
