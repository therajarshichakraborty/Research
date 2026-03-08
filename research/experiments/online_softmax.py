"""Online (streaming) softmax as used by FlashAttention: process scores in blocks, one pass."""
import math
import random


def softmax_weighted_sum(scores, values):
    m = max(scores)
    w = [math.exp(s - m) for s in scores]
    return sum(wi * v for wi, v in zip(w, values)) / sum(w)


def online(scores, values, block=4):
    m, denom, acc = float("-inf"), 0.0, 0.0
    for start in range(0, len(scores), block):
        s_blk, v_blk = scores[start:start + block], values[start:start + block]
        m_new = max(m, max(s_blk))
        scale = math.exp(m - m_new)  # rescale what has been accumulated so far
        denom = denom * scale + sum(math.exp(s - m_new) for s in s_blk)
        acc = acc * scale + sum(math.exp(s - m_new) * v for s, v in zip(s_blk, v_blk))
        m = m_new
    return acc / denom


if __name__ == "__main__":
    random.seed(0)
    scores = [random.gauss(0, 3) for _ in range(37)]
    values = [random.gauss(0, 1) for _ in range(37)]
    exact = softmax_weighted_sum(scores, values)
    for block in (1, 4, 16, 37):
        print(f"block={block:<3} online={online(scores, values, block):.12f}  exact={exact:.12f}")
