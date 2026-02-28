# Experiments

Tiny, dependency-free Python scripts. Each one reproduces a single idea from a paper in
`notes/papers/` so I can poke at it. Run with `python experiments/<name>.py`.

| Script | What it shows |
|---|---|
| [`attention.py`](attention.py) | scaled dot-product attention and why we divide by sqrt(d_k) |
| [`softmax_temperature.py`](softmax_temperature.py) | how temperature changes a softmax distribution |
| [`skipgram_pairs.py`](skipgram_pairs.py) | skip-gram training pairs and the 3/4-power noise distribution |
| [`dropout.py`](dropout.py) | inverted dropout preserves the expected activation |
| [`optimizers.py`](optimizers.py) | SGD vs momentum vs Adam on an ill-conditioned quadratic |
| [`layer_norm.py`](layer_norm.py) | LayerNorm vs RMSNorm |
| [`gaussian_kl.py`](gaussian_kl.py) | closed-form vs Monte Carlo KL -- the VAE regulariser |
| [`positional_encoding.py`](positional_encoding.py) | sinusoidal positional encodings depend only on the offset |
| [`bpe.py`](bpe.py) | learning byte-pair-encoding merges on a toy corpus |
| [`beam_search.py`](beam_search.py) | greedy decoding vs beam search on a toy language model |
| [`lr_schedule.py`](lr_schedule.py) | linear warm-up + cosine decay learning-rate schedule |
| [`diffusion_forward.py`](diffusion_forward.py) | the DDPM forward noising process and its closed form |
