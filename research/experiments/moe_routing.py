"""Top-1 routing and the Switch Transformer load-balancing loss (Fedus et al., 2022)."""
import math
import random


def softmax(xs):
    m = max(xs)
    e = [math.exp(x - m) for x in xs]
    s = sum(e)
    return [v / s for v in e]


def route(router_logits, capacity):
    n_experts = len(router_logits[0])
    probs = [softmax(row) for row in router_logits]
    choice = [max(range(n_experts), key=p.__getitem__) for p in probs]
    load, dropped = [0] * n_experts, 0
    for c in choice:
        if load[c] < capacity:
            load[c] += 1
        else:
            dropped += 1
    # aux loss = N * sum_i f_i * P_i  (f: fraction of tokens routed to i, P: mean router prob for i)
    f = [choice.count(i) / len(choice) for i in range(n_experts)]
    P = [sum(p[i] for p in probs) / len(probs) for i in range(n_experts)]
    return load, dropped, n_experts * sum(fi * pi for fi, pi in zip(f, P))


if __name__ == "__main__":
    random.seed(0)
    tokens, experts = 64, 4
    capacity = int(1.25 * tokens / experts)
    balanced = [[random.gauss(0, 1) for _ in range(experts)] for _ in range(tokens)]
    skewed = [[random.gauss(0, 1) + (3 if i == 0 else 0) for i in range(experts)] for _ in range(tokens)]
    for name, logits in (("balanced", balanced), ("skewed", skewed)):
        load, dropped, aux = route(logits, capacity)
        print(f"{name:<9} load={load} dropped={dropped:<3} aux_loss={aux:.3f}  (1.0 = perfectly balanced)")
