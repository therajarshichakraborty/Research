"""How temperature reshapes a softmax distribution (sampling, distillation)."""
import math


def softmax(logits, temperature=1.0):
    scaled = [x / temperature for x in logits]
    m = max(scaled)
    exps = [math.exp(x - m) for x in scaled]
    total = sum(exps)
    return [e / total for e in exps]


def entropy(p):
    return -sum(x * math.log(x) for x in p if x > 0)


if __name__ == "__main__":
    logits = [2.0, 1.0, 0.5, -1.0]
    for t in (0.25, 0.5, 1.0, 2.0, 5.0):
        p = softmax(logits, t)
        print(f"T={t:<4}  p={[round(x, 3) for x in p]}  entropy={entropy(p):.3f}")
