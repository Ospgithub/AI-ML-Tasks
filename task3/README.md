# 🐱🐶 SVM Image Classifier (Cats vs Dogs)

> **PRODIGY ML – Task 03** | An image classification project that trains a Support Vector Machine (SVM) model using Radial Basis Function (RBF) kernel to classify images of cats and dogs from the Microsoft Cats vs Dogs dataset.

---

## 📌 Project Overview

**SVM Image Classifier** demonstrates how to build a classical machine learning image classification pipeline:
1. **Data Loading:** Loads the `microsoft/cats_vs_dogs` dataset directly from Hugging Face.
2. **Preprocessing:** Resizes images to $50 \times 50$ pixels, converts them to grayscale, flattens them into a 2500-dimensional vector, and normalizes pixel intensities to `[0, 1]`.
3. **Dimensionality Reduction:** Applies **Principal Component Analysis (PCA)** to reduce the 2500 features to 150 principal components, speeding up training and reducing overfitting.
4. **Classification:** Trains a Support Vector Classifier (SVC) with an RBF kernel.
5. **Visualization:** Evaluates the model, prints metrics, and saves prediction examples.

---

## 📊 Classification Report

| Class | Precision | Recall | F1-Score | Support |
|---|---|---|---|---|
| **Cat** | 0.57 | 0.60 | 0.59 | 199 |
| **Dog** | 0.59 | 0.56 | 0.57 | 201 |
| **Overall Accuracy** | | | **0.58** | 400 |

---

## 🖼️ Predictions Visualizer

The script automatically generates and saves a grid showing 5 sample images from the test set that the model successfully classified.

Saved to: `task3/svm_predictions.png`

---

## 📁 Project Structure

```
task3/
├── Model.py              # Main training & evaluation script
├── svm_predictions.png   # Sample visualization grid output
└── README.md             # This file
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.8+
- `pip`

### Install Dependencies

```bash
pip install numpy datasets scikit-learn pillow matplotlib
```

---

## 🚀 How to Run

```bash
cd task3
python Model.py
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| `datasets` (HF) | Downloading and stream-loading image dataset |
| `scikit-learn` | PCA feature extraction, Support Vector Machine (SVM) classifier, evaluation metrics |
| `pillow` | Image conversion (grayscale, RGB) and resizing |
| `matplotlib` | Generating and saving predictions plot |

---

## 📚 Task Reference

This project is **Task 03** of the **Prodigy InfoTech Machine Learning Internship**.

**Task:** Implement a Support Vector Machine (SVM) to classify images of cats and dogs from a Kaggle dataset (implemented here using Hugging Face's dataset registry).

---

## 👤 Author

**Allu** — Prodigy InfoTech ML Intern
