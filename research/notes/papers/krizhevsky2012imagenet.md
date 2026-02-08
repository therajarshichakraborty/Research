# ImageNet Classification with Deep Convolutional Neural Networks

- **Authors:** Krizhevsky, Alex, Sutskever, Ilya, Hinton, Geoffrey E.
- **Year:** 2012
- **Venue:** NeurIPS
- **Key:** `krizhevsky2012imagenet`
- **Tags:** vision, architecture

## Summary

AlexNet: a deep CNN trained on two GPUs that cut ImageNet top-5 error from ~26% to ~15%, starting the deep learning era in vision.

## Key ideas

- ReLU non-linearities train several times faster than tanh.
- Dropout in the fully connected layers and heavy data augmentation fight overfitting.
- Model split across two GPUs because of 3 GB memory limits.

## Questions / follow-ups

- Most of the tricks here are now defaults; which ones still matter?
