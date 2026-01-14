# research

My personal research workspace for **machine learning / NLP** reading.

It contains:

1. **papertrail** -- a small, dependency-free Python CLI that tracks the papers I read (BibTeX/arXiv import, tags, reading status, notes, Markdown/BibTeX/JSON/CSV export, statistics).
2. **My research notes** -- one Markdown note per paper, topic syntheses that compare related papers, and a weekly research log.
## Goals

- Read consistently and keep short, searchable notes instead of scattered PDFs.
- Build intuition for the core ideas behind modern deep learning, from word2vec to LLM alignment.
- Keep the tooling tiny: plain files, plain Python, no database.

## Installation

Everything lives in the [`research/`](research) folder.

```bash
git clone <this-repo-url>
cd <repo>/research
pip install -e ".[dev]"
pytest -q          # run the tests
```

Requires Python 3.9+. papertrail has no runtime dependencies.

## Usage

```bash
papertrail add references.bib -t nlp     # import BibTeX entries (duplicates are skipped)
papertrail list                          # list everything
papertrail list -t vision                # only one tag
papertrail tag vaswani2017attention transformers attention
papertrail search residual learning      # keyword search
```

Use `--library PATH` to choose where the JSON library lives (default `~/.papertrail/library.json`).

## Reading log (17 papers)

| # | Paper | Year | Topics |
|---|---|---|---|
| 1 | [Efficient Estimation of Word Representations in Vector Space](research/notes/papers/mikolov2013efficient.md) | 2013 | nlp, embeddings |
| 2 | [Sequence to Sequence Learning with Neural Networks](research/notes/papers/sutskever2014sequence.md) | 2014 | nlp, rnn |
| 3 | [Neural Machine Translation by Jointly Learning to Align and Translate](research/notes/papers/bahdanau2015neural.md) | 2015 | nlp, attention |
| 4 | [Dropout: A Simple Way to Prevent Neural Networks from Overfitting](research/notes/papers/srivastava2014dropout.md) | 2014 | optimization, regularization |
| 5 | [Adam: A Method for Stochastic Optimization](research/notes/papers/kingma2015adam.md) | 2015 | optimization |
| 6 | [Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift](research/notes/papers/ioffe2015batch.md) | 2015 | optimization, normalization |
| 7 | [Layer Normalization](research/notes/papers/ba2016layer.md) | 2016 | optimization, normalization |
| 8 | [Deep Residual Learning for Image Recognition](research/notes/papers/he2016deep.md) | 2016 | vision, architecture |
| 9 | [Generative Adversarial Nets](research/notes/papers/goodfellow2014generative.md) | 2014 | generative |
| 10 | [Auto-Encoding Variational Bayes](research/notes/papers/kingma2014auto.md) | 2014 | generative |
| 11 | [U-Net: Convolutional Networks for Biomedical Image Segmentation](research/notes/papers/ronneberger2015unet.md) | 2015 | vision, architecture |
| 12 | [Attention Is All You Need](research/notes/papers/vaswani2017attention.md) | 2017 | nlp, transformers, attention |
| 13 | [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](research/notes/papers/devlin2019bert.md) | 2019 | nlp, transformers, pretraining |
| 14 | [RoBERTa: A Robustly Optimized BERT Pretraining Approach](research/notes/papers/liu2019roberta.md) | 2019 | nlp, pretraining |
| 15 | [Language Models are Unsupervised Multitask Learners](research/notes/papers/radford2019language.md) | 2019 | nlp, llm |
| 16 | [Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer](research/notes/papers/raffel2020exploring.md) | 2020 | nlp, pretraining |
| 17 | [Language Models are Few-Shot Learners](research/notes/papers/brown2020language.md) | 2020 | nlp, llm |
## License

MIT -- see [LICENSE](LICENSE).
