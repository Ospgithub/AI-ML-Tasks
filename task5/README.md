# 🥑 Food Recognition & Calorie Estimation

> **PRODIGY ML – Task 05** | An AI-powered computer vision project that leverages a pre-trained EfficientNetB0 deep learning model to recognize various food types and estimate their calorie and macronutrient (protein, carbs, fat) content.

---

## 📌 Project Overview

**Food Recognition & Calorie Estimation** implements a full-featured food analysis pipeline:
1. **Interactive Image Selector:** Opens a Tkinter file dialog for selecting an image (`.jpg`, `.png`).
2. **Deep Learning Inference:** Uses **EfficientNetB0** (pre-trained on ImageNet) to extract features and predict the food class.
3. **Macronutrient Mapping:** Maps recognized food items to a custom nutrition database.
4. **Rich Visualization:** Generates a 3-panel matplotlib dashboard showing:
   - The original image with classification label & confidence.
   - Predictions confidence rank bar chart (top 5 matching foods).
   - Estimated nutrition fact card (calories, protein, carbs, fat).

---

## 📊 Sample Classification Output (Guacamole)

| Metric | Value |
|---|---|
| **Predicted Class** | Guacamole (🥑) |
| **Confidence Score** | 37.0% |
| **Estimated Calories** | 45 kcal |
| **Protein** | 0.6 g |
| **Carbohydrates** | 2.4 g |
| **Fat** | 4.1 g |

---

## 🖥️ Dashboard Visualization Panels

```
┌─────────────────────┬─────────────────────┬─────────────────────┐
│                     │  Prediction Scores  │   Nutrition Card    │
│                     │  ─────────────────  │  ─────────────────  │
│                     │  🥑 Guacamole  37%  │       45 kcal       │
│  [ Selected Food ]  │  🥦 Broccoli   12%  │                     │
│                     │  🥗 Soup       5%   │  Protein  [===] 0.6g│
│                     │  🍕 Pizza      2%   │  Carbs    [===] 2.4g│
│                     │  🍔 Burger     1%   │  Fat      [===] 4.1g│
└─────────────────────┴─────────────────────┴─────────────────────┘
```

---

## 📁 Project Structure

```
task5/
├── Model.py              # Main script — deep learning model & GUI
├── images/               # Sample food images
│   ├── p.jpg             # Guacamole sample image
│   └── pexels-....jpg    # Apple sample image
└── README.md             # This file
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.8+
- `pip`

### Install Dependencies

```bash
pip install torch torchvision matplotlib pillow
```

---

## 🚀 How to Run

```bash
cd task5
python Model.py
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| `PyTorch` | Running EfficientNetB0 deep learning model |
| `torchvision` | Pre-trained model weights & transformation pipeline |
| `Pillow` | Image loading and preprocessing conversions |
| `matplotlib` | High-fidelity 3-panel nutrition dashboard |
| `tkinter` | File-picker interface dialog |

---

## 📚 Task Reference

This project is **Task 05** of the **Prodigy InfoTech Machine Learning Internship**.

**Task:** Build a food recognition system that estimates calories based on food items present in an image.

---

## 👤 Author

**Allu** — Prodigy InfoTech ML Intern
