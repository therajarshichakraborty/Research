"""Learn byte-pair-encoding merges on a toy corpus (Sennrich et al., 2016)."""
from collections import Counter


def learn_bpe(words, merges):
    vocab = Counter(tuple(w) + ("</w>",) for w in words)
    rules = []
    for _ in range(merges):
        pairs = Counter()
        for word, freq in vocab.items():
            for a, b in zip(word, word[1:]):
                pairs[a, b] += freq
        if not pairs:
            break
        best = max(pairs, key=pairs.get)
        rules.append(best)
        new_vocab = Counter()
        for word, freq in vocab.items():
            out, i = [], 0
            while i < len(word):
                if i < len(word) - 1 and (word[i], word[i + 1]) == best:
                    out.append(word[i] + word[i + 1])
                    i += 2
                else:
                    out.append(word[i])
                    i += 1
            new_vocab[tuple(out)] += freq
        vocab = new_vocab
    return rules, vocab


if __name__ == "__main__":
    corpus = "low low low low lower lower newest newest newest widest widest".split()
    rules, vocab = learn_bpe(corpus, 8)
    for n, (a, b) in enumerate(rules, 1):
        print(f"merge {n}: {a!r} + {b!r}")
    print("segmentations:", {" ".join(w): f for w, f in vocab.items()})
