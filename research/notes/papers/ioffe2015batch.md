# Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift

- **Authors:** Ioffe, Sergey, Szegedy, Christian
- **Year:** 2015
- **Venue:** ICML
- **Key:** `ioffe2015batch`
- **Tags:** optimization, normalization

## Summary

Normalises each activation over the mini-batch and adds a learnable scale and shift, allowing much higher learning rates.

## Key ideas

- Uses running averages of mean/variance at inference time.
- Acts as a regulariser, sometimes making dropout unnecessary.
- The 'internal covariate shift' explanation was later questioned (Santurkar et al., 2018) -- smoother loss landscape is the better story.

## Questions / follow-ups

- Behaviour with very small batches -> see Layer Norm.
