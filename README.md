<div align="center">

# Lung Cancer Detection with Deep Learning

**Automated Medical Image Classification using DenseNet121 & EfficientNetB3**

A computer vision healthcare project designed to detect and classify lung cancer from medical imaging with high diagnostic accuracy using transfer learning and deep convolutional architectures.

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![Keras](https://img.shields.io/badge/Keras-D00000?style=for-the-badge&logo=keras&logoColor=white)](https://keras.io/)
[![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)

</div>

---

## Overview

Early and accurate detection is one of the most critical factors in improving lung cancer survival rates. This project explores deep learning-based computer vision techniques to assist medical image analysis by training and benchmarking **DenseNet121** and **EfficientNetB3** architectures on lung imaging datasets.

Built end-to-end with **Python** and **TensorFlow/Keras**, the pipeline covers image preprocessing, data augmentation, transfer learning, fine-tuning, and comprehensive clinical evaluation metrics.

---

## Key Features

- **Dual-Architecture Benchmarking:** Compares feature-reuse efficiency in **DenseNet121** against compound scaling performance in **EfficientNetB3**.
- **Transfer Learning & Fine-Tuning:** Leverages ImageNet-pretrained weights with custom classification heads adapted for medical imaging tasks.
- **Data Augmentation Pipeline:** Applies spatial and intensity transformations (rotation, zoom, horizontal flips, normalization) to reduce overfitting and improve generalization across scan variations.
- **Comprehensive Evaluation Metrics:** Evaluates model reliability beyond raw accuracy using **Precision, Recall (Sensitivity), F1-Score, ROC-AUC, and Confusion Matrices**.

---

## Tech Stack

- **Language:** Python 3.x
- **Deep Learning:** TensorFlow, Keras
- **Image Processing:** OpenCV, NumPy, Pillow
- **Evaluation & Visualization:** Scikit-learn, Matplotlib, Seaborn

---

## Workflow & Methodology

1. **Data Preprocessing:** Image resizing, normalization, and train/validation/test splitting.
2. **Augmentation:** Real-time image transformations to balance classes and prevent overfitting.
3. **Model Training:** Feature extraction followed by controlled layer unfreezing and learning-rate scheduling for **DenseNet121** and **EfficientNetB3**.
4. **Performance Analysis:** Comparative evaluation of training curves, confusion matrices, and diagnostic sensitivity/specificity trade-offs.

---

## Getting Started

### Prerequisites

- Python 3.8+
- pip or Conda
- GPU environment recommended (CUDA / Google Colab / Kaggle)

### Installation

1. **Clone the repository**

       git clone https://github.com/muratmvv/your-repo-name.git
       cd your-repo-name

2. **Install dependencies**

       pip install tensorflow numpy pandas matplotlib seaborn scikit-learn opencv-python

3. **Run the training / evaluation notebook or script**

       jupyter notebook

---

## Medical Disclaimer

This project is developed strictly for academic research and educational purposes. It is not a certified medical device and should not be used as a substitute for professional clinical diagnosis.
