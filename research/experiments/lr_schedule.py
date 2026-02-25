"""Linear warm-up followed by cosine decay -- the usual transformer learning-rate schedule."""
import math


def lr_at(step, max_lr=3e-4, warmup=2000, total=100_000, min_lr=3e-5):
    if step < warmup:
        return max_lr * (step + 1) / warmup
    progress = min(1.0, (step - warmup) / max(1, total - warmup))
    return min_lr + 0.5 * (max_lr - min_lr) * (1 + math.cos(math.pi * progress))


if __name__ == "__main__":
    for step in (0, 500, 1999, 2000, 25_000, 50_000, 75_000, 100_000):
        lr = lr_at(step)
        print(f"step {step:>7}: {lr:.2e} {'#' * round(40 * lr / 3e-4)}")
