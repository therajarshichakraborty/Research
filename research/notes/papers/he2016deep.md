# Deep Residual Learning for Image Recognition

- **Authors:** He, Kaiming, Zhang, Xiangyu, Ren, Shaoqing, Sun, Jian
- **Year:** 2016
- **Venue:** CVPR
- **Key:** `he2016deep`
- **Tags:** vision, architecture

## Summary

Reformulates layers as learning residual functions F(x) + x, which makes networks with 100+ layers trainable and won ILSVRC 2015.

## Key ideas

- Degradation problem: deeper plain nets get *higher training* error, so it is not overfitting.
- Identity shortcuts add no parameters; projection shortcuts only when dimensions change.
- Bottleneck blocks (1x1-3x3-1x1) keep 50/101/152-layer models affordable.

## Questions / follow-ups

- Residual streams are also the backbone of transformers -- think of it as an information highway.

## Revisited -- after Very Deep Convolutional Networks for...

- VGG-19 is the plain-network baseline ResNet compares against; ResNet-34 needs 3.6 GFLOPs vs 19.6 for VGG-19.
