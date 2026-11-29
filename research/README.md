# research

My personal research workspace for **machine learning / NLP** reading.

It contains:

1. **papertrail** -- a small, dependency-free Python CLI that tracks the papers I read (BibTeX/arXiv import, tags, reading status, notes, Markdown/BibTeX/JSON/CSV export, statistics).
2. **My research notes** -- one Markdown note per paper, topic syntheses that compare related papers, and a weekly research log.
3. **Experiments** -- tiny pure-Python scripts that reproduce one idea from a paper.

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
papertrail status he2016deep done        # to-read | reading | done
papertrail show he2016deep               # full details
papertrail note he2016deep               # create/open notes/papers/he2016deep.md
papertrail export --by-tag -o reading-list.md
papertrail export -t llm -f bibtex > llm.bib
papertrail stats                         # progress per status, month and tag
papertrail add-arxiv 2106.09685 -t llm   # import straight from arXiv
papertrail list -s reading --sort title  # filter and sort
papertrail tags                          # tag counts
papertrail grep induction heads          # full-text search in notes
papertrail export -f csv -o library.csv
```

Use `--library PATH` (or `PAPERTRAIL_LIBRARY`) to choose where the JSON library lives (default `~/.papertrail/library.json`).

Full command reference: [research/docs/commands](research/docs/commands/README.md).

## Experiments

[`research/experiments/`](research/experiments) holds small, dependency-free scripts -- attention, RoPE, online softmax, Adam, BPE, diffusion noise schedules, MoE routing and more. Run any of them with `python experiments/<name>.py`.

## Repository structure

```text
research/
  papertrail/        the CLI package (models, bib, store, export, notes, stats, arxiv, cli)
  tests/             pytest test-suite
  notes/papers/      one note per paper, named by citation key
  notes/topics/      syntheses comparing several papers
  experiments/       tiny pure-Python reproductions of ideas from papers
  log/               weekly research log
  docs/              workflow and command reference
  references.bib     BibTeX for every paper I have read
  pyproject.toml     package metadata
.github/workflows/   CI (runs the tests inside research/)
```

## Reading log (67 papers)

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
| 18 | [Scaling Laws for Neural Language Models](research/notes/papers/kaplan2020scaling.md) | 2020 | llm, scaling |
| 19 | [Training Compute-Optimal Large Language Models](research/notes/papers/hoffmann2022training.md) | 2022 | llm, scaling |
| 20 | [An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale](research/notes/papers/dosovitskiy2021image.md) | 2021 | vision, transformers |
| 21 | [Learning Transferable Visual Models From Natural Language Supervision](research/notes/papers/radford2021learning.md) | 2021 | vision, multimodal |
| 22 | [Denoising Diffusion Probabilistic Models](research/notes/papers/ho2020denoising.md) | 2020 | generative, diffusion |
| 23 | [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](research/notes/papers/lewis2020retrieval.md) | 2020 | nlp, retrieval |
| 24 | [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](research/notes/papers/wei2022chain.md) | 2022 | llm, prompting, reasoning |
| 25 | [Training language models to follow instructions with human feedback](research/notes/papers/ouyang2022training.md) | 2022 | llm, alignment, rlhf |
| 26 | [Constitutional AI: Harmlessness from AI Feedback](research/notes/papers/bai2022constitutional.md) | 2022 | llm, alignment |
| 27 | [LoRA: Low-Rank Adaptation of Large Language Models](research/notes/papers/hu2022lora.md) | 2022 | llm, efficiency, fine-tuning |
| 28 | [QLoRA: Efficient Finetuning of Quantized LLMs](research/notes/papers/dettmers2023qlora.md) | 2023 | llm, efficiency, fine-tuning |
| 29 | [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](research/notes/papers/dao2022flashattention.md) | 2022 | transformers, efficiency, attention |
| 30 | [Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity](research/notes/papers/fedus2022switch.md) | 2022 | transformers, scaling, efficiency |
| 31 | [RoFormer: Enhanced Transformer with Rotary Position Embedding](research/notes/papers/su2024roformer.md) | 2024 | transformers, attention |
| 32 | [LLaMA: Open and Efficient Foundation Language Models](research/notes/papers/touvron2023llama.md) | 2023 | llm, scaling |
| 33 | [Long Short-Term Memory](research/notes/papers/hochreiter1997long.md) | 1997 | rnn, architecture |
| 34 | [A Neural Probabilistic Language Model](research/notes/papers/bengio2003neural.md) | 2003 | nlp, embeddings |
| 35 | [ImageNet Classification with Deep Convolutional Neural Networks](research/notes/papers/krizhevsky2012imagenet.md) | 2012 | vision, architecture |
| 36 | [Gradient-Based Learning Applied to Document Recognition](research/notes/papers/lecun1998gradient.md) | 1998 | vision, architecture |
| 37 | [GloVe: Global Vectors for Word Representation](research/notes/papers/pennington2014glove.md) | 2014 | nlp, embeddings |
| 38 | [Very Deep Convolutional Networks for Large-Scale Image Recognition](research/notes/papers/simonyan2015very.md) | 2015 | vision, architecture |
| 39 | [Going Deeper with Convolutions](research/notes/papers/szegedy2015going.md) | 2015 | vision, architecture |
| 40 | [Neural Machine Translation of Rare Words with Subword Units](research/notes/papers/sennrich2016neural.md) | 2016 | nlp, tokenization |
| 41 | [Improving Language Understanding by Generative Pre-Training](research/notes/papers/radford2018improving.md) | 2018 | nlp, llm, pretraining |
| 42 | [Deep Contextualized Word Representations](research/notes/papers/peters2018deep.md) | 2018 | nlp, embeddings, pretraining |
| 43 | [SGDR: Stochastic Gradient Descent with Warm Restarts](research/notes/papers/loshchilov2017sgdr.md) | 2017 | optimization |
| 44 | [Decoupled Weight Decay Regularization](research/notes/papers/loshchilov2019decoupled.md) | 2019 | optimization, regularization |
| 45 | [Parameter-Efficient Transfer Learning for NLP](research/notes/papers/houlsby2019parameter.md) | 2019 | nlp, fine-tuning, efficiency |
| 46 | [Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer](research/notes/papers/shazeer2017outrageously.md) | 2017 | scaling, efficiency |
| 47 | [BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension](research/notes/papers/lewis2020bart.md) | 2020 | nlp, pretraining |
| 48 | [ELECTRA: Pre-training Text Encoders as Discriminators Rather Than Generators](research/notes/papers/clark2020electra.md) | 2020 | nlp, pretraining, efficiency |
| 49 | [A Simple Framework for Contrastive Learning of Visual Representations](research/notes/papers/chen2020simple.md) | 2020 | vision, self-supervised |
| 50 | [Swin Transformer: Hierarchical Vision Transformer using Shifted Windows](research/notes/papers/liu2021swin.md) | 2021 | vision, transformers |
| 51 | [Masked Autoencoders Are Scalable Vision Learners](research/notes/papers/he2022masked.md) | 2022 | vision, self-supervised, transformers |
| 52 | [Denoising Diffusion Implicit Models](research/notes/papers/song2021denoising.md) | 2021 | generative, diffusion |
| 53 | [High-Resolution Image Synthesis with Latent Diffusion Models](research/notes/papers/rombach2022high.md) | 2022 | generative, diffusion, multimodal |
| 54 | [Dense Passage Retrieval for Open-Domain Question Answering](research/notes/papers/karpukhin2020dense.md) | 2020 | nlp, retrieval |
| 55 | [Self-Consistency Improves Chain of Thought Reasoning in Language Models](research/notes/papers/wang2023self.md) | 2023 | llm, prompting, reasoning |
| 56 | [ReAct: Synergizing Reasoning and Acting in Language Models](research/notes/papers/yao2023react.md) | 2023 | llm, agents, reasoning |
| 57 | [Toolformer: Language Models Can Teach Themselves to Use Tools](research/notes/papers/schick2023toolformer.md) | 2023 | llm, agents |
| 58 | [Proximal Policy Optimization Algorithms](research/notes/papers/schulman2017proximal.md) | 2017 | rl, optimization |
| 59 | [Deep Reinforcement Learning from Human Preferences](research/notes/papers/christiano2017deep.md) | 2017 | rl, alignment, rlhf |
| 60 | [Direct Preference Optimization: Your Language Model is Secretly a Reward Model](research/notes/papers/rafailov2023direct.md) | 2023 | llm, alignment, rlhf |
| 61 | [Root Mean Square Layer Normalization](research/notes/papers/zhang2019root.md) | 2019 | normalization, efficiency |
| 62 | [GLU Variants Improve Transformer](research/notes/papers/shazeer2020glu.md) | 2020 | transformers, architecture |
| 63 | [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](research/notes/papers/gu2023mamba.md) | 2023 | architecture, efficiency, ssm |
| 64 | [Efficient Memory Management for Large Language Model Serving with PagedAttention](research/notes/papers/kwon2023efficient.md) | 2023 | llm, systems, efficiency |
| 65 | [A Mathematical Framework for Transformer Circuits](research/notes/papers/elhage2021mathematical.md) | 2021 | interpretability, transformers |
| 66 | [In-context Learning and Induction Heads](research/notes/papers/olsson2022context.md) | 2022 | interpretability, llm |
| 67 | [The Power of Scale for Parameter-Efficient Prompt Tuning](research/notes/papers/lester2021power.md) | 2021 | llm, fine-tuning, efficiency |
## Roadmap

- [x] BibTeX import and JSON library
- [x] Tags, reading status, search
- [x] Markdown and BibTeX export
- [x] Per-paper note scaffolding and statistics
- [x] Import directly from arXiv IDs
- [x] Full-text search over my notes
- [ ] Semantic search over notes with a small embedding model
- [ ] Next reading block: test-time compute, long-context methods, sparse autoencoders

## License

MIT -- see [LICENSE](LICENSE).
