"""Greedy vs beam search over a toy next-token model (Sutskever et al., 2014)."""
import math

# P(next | previous) for a tiny language model
MODEL = {
    "<s>": {"the": 0.5, "a": 0.4, "</s>": 0.1},
    "the": {"cat": 0.3, "dog": 0.3, "end": 0.4},
    "a": {"cat": 0.9, "dog": 0.1},
    "cat": {"</s>": 1.0},
    "dog": {"</s>": 1.0},
    "end": {"</s>": 0.2, "the": 0.8},
}


def greedy(max_len=6):
    seq, logp = ["<s>"], 0.0
    while seq[-1] != "</s>" and len(seq) < max_len:
        token, p = max(MODEL[seq[-1]].items(), key=lambda kv: kv[1])
        seq.append(token)
        logp += math.log(p)
    return seq, logp


def beam_search(width=2, max_len=6):
    beams, finished = [(["<s>"], 0.0)], []
    while beams:
        candidates = [(seq + [tok], logp + math.log(p))
                      for seq, logp in beams for tok, p in MODEL[seq[-1]].items()]
        candidates.sort(key=lambda c: -c[1])
        beams = []
        for seq, logp in candidates[:width]:
            (finished if seq[-1] == "</s>" or len(seq) >= max_len else beams).append((seq, logp))
    return max(finished, key=lambda c: c[1])


if __name__ == "__main__":
    for name, (seq, logp) in (("greedy", greedy()), ("beam=2", beam_search(2))):
        print(f"{name:<7} {' '.join(seq):<28} p={math.exp(logp):.3f}")
