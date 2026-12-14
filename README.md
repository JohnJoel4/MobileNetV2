# MobileNetV2

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JohnJoel4/MobileNetV2/blob/main/notebooks/MobileNetV2_Experiment.ipynb)

## Overview

Classifies images with a compact convolutional architecture designed for efficient inference on mobile and edge devices.

- **Task:** Efficient image classification
- **Pretrained checkpoint:** `torchvision MobileNetV2 with ImageNet-1K pretrained weights`
- **Training:** This project uses existing pretrained weights for inference. It does not train or fine-tune the model.
- **Experiment notebook:** [Open in Google Colab](https://colab.research.google.com/github/JohnJoel4/MobileNetV2/blob/main/notebooks/MobileNetV2_Experiment.ipynb)

## Run the experiment

1. Open the Colab badge above.
2. Connect to your own Colab runtime. Select a GPU runtime when recommended and available.
3. Run the notebook cells from top to bottom.
4. Try additional inputs and prompts, then record the outputs and observations.

## What to investigate

- What does the model predict or generate?
- How does its output change across different inputs?
- How long does inference take in your runtime?
- What are its failure cases and practical limitations?

## Limitations

ImageNet-1K label set. Designed for efficiency, but actual speed depends on hardware and batch size.

## Model source

The notebook downloads the pretrained checkpoint from its upstream model repository when needed. Review the model card, license, and terms before redistribution or commercial use.

## Project status

The notebook and inference workflow are published for experimentation. Runtime results and evaluation findings will be added after the notebook has been executed and its outputs have been checked.
