# Going Deeper with Convolutions

- **Authors:** Szegedy, Christian, Liu, Wei, Jia, Yangqing, Sermanet, Pierre, et al.
- **Year:** 2015
- **Venue:** CVPR
- **Key:** `szegedy2015going`
- **Tags:** vision, architecture

## Summary

GoogLeNet's Inception modules run 1x1, 3x3, 5x5 convolutions and pooling in parallel, winning ILSVRC 2014 with 12x fewer parameters than AlexNet.

## Key ideas

- 1x1 convolutions as cheap dimensionality reduction before expensive filters.
- Auxiliary classifiers on intermediate layers to help gradient flow.
- Global average pooling instead of large fully connected layers.

## Questions / follow-ups

- 1x1 bottlenecks reappear in ResNet-50's blocks.
