# Very Deep Convolutional Networks for Large-Scale Image Recognition

- **Authors:** Simonyan, Karen, Zisserman, Andrew
- **Year:** 2015
- **Venue:** ICLR
- **Key:** `simonyan2015very`
- **Tags:** vision, architecture

## Summary

VGG shows that depth matters: stacks of small 3x3 convolutions reach 16-19 layers and strong ImageNet results.

## Key ideas

- Two 3x3 convolutions have the receptive field of one 5x5 with fewer parameters and more non-linearity.
- Very uniform architecture, popular as a feature extractor (perceptual losses, style transfer).
- ~138M parameters, most of them in the fully connected layers.

## Questions / follow-ups

- Why do even deeper plain networks degrade? -> ResNet.
