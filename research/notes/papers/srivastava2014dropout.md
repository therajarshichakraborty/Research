# Dropout: A Simple Way to Prevent Neural Networks from Overfitting

- **Authors:** Srivastava, Nitish, Hinton, Geoffrey, Krizhevsky, Alex, Sutskever, Ilya, et al.
- **Year:** 2014
- **Venue:** Journal of Machine Learning Research
- **Key:** `srivastava2014dropout`
- **Tags:** optimization, regularization

## Summary

Randomly dropping units during training prevents co-adaptation and approximates averaging an exponential number of thinned networks.

## Key ideas

- At test time weights are scaled by the keep probability (inverted dropout does this at train time instead).
- Works across vision, speech and text; p=0.5 for hidden units is a robust default.
- Combines well with max-norm constraints and high learning rates.

## Questions / follow-ups

- Why is dropout used less in modern large transformers?

## Revisited -- after ImageNet Classification with Deep...

- AlexNet already used dropout (p=0.5) in its fully connected layers -- one of the first large-scale demonstrations.
