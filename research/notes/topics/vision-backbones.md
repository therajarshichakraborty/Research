# Vision backbones -- LeNet to MAE

| Year | Model | Key idea |
|---|---|---|
| 1998 | LeNet-5 | convolutions + weight sharing |
| 2012 | AlexNet | scale, ReLU, dropout, GPUs |
| 2014 | VGG | depth with 3x3 convs |
| 2014 | GoogLeNet | Inception modules, 1x1 bottlenecks |
| 2015 | ResNet | residual connections, 100+ layers |
| 2020 | ViT | patches as tokens, plain transformer |
| 2021 | Swin | windowed attention, hierarchy |
| 2022 | MAE | masked-patch self-supervised pre-training |

## Takeaways

- The trend is from hand-designed inductive biases toward generic architectures + more data.
- When data is limited, inductive biases (locality, hierarchy) still win -- Swin and hybrid models.
- Self-supervised pre-training (SimCLR, MAE) reduces the need for labelled data.
