"""Generate (centre, context) training pairs for skip-gram (Mikolov et al., 2013)."""
from collections import Counter


def skipgram_pairs(tokens, window=2):
    pairs = []
    for i, centre in enumerate(tokens):
        for j in range(max(0, i - window), min(len(tokens), i + window + 1)):
            if j != i:
                pairs.append((centre, tokens[j]))
    return pairs


def unigram_noise(tokens, power=0.75):
    """Negative-sampling distribution: unigram counts raised to the 3/4 power."""
    counts = Counter(tokens)
    weights = {w: c ** power for w, c in counts.items()}
    total = sum(weights.values())
    return {w: v / total for w, v in sorted(weights.items(), key=lambda kv: -kv[1])}


if __name__ == "__main__":
    sentence = "the quick brown fox jumps over the lazy dog".split()
    pairs = skipgram_pairs(sentence, window=2)
    print(len(pairs), "pairs; first five:", pairs[:5])
    print("noise distribution:", {w: round(p, 3) for w, p in list(unigram_noise(sentence).items())[:4]})
