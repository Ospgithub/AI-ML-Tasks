# 💼 SalaryScope — Linear Regression Salary Predictor

> **PRODIGY ML – Task 01** | A machine learning project that predicts salary based on house and demographic features, with an interactive dark-themed analytics dashboard.

---

## 📌 Project Overview

**SalaryScope** implements a **Linear Regression** model to predict salary values using three key features:
- 🏠 **GrLivArea** — Above-ground living area (sq ft)
- 🛏️ **BedroomAbvGr** — Number of bedrooms above ground
- 🚿 **FullBath** — Number of full bathrooms

The project includes an **interactive Tkinter dashboard** with a sidebar selector that lets users switch between 4 different data visualizations in a single window.

---

## 🖥️ Dashboard Preview

```
┌──────────────────────┬──────────────────────────────────────┐
│  📊  Dashboard       │                                      │
│  ─────────────────   │                                      │
│  SELECT CHART        │                                      │
│                      │                                      │
│  📈 Age vs Salary    │       [ Selected Chart Here ]        │
│  🔵 Actual vs Pred.  │                                      │
│  📊 Salary by Bed.   │                                      │
│  🥧 Salary Distrib.  │                                      │
│                      │                                      │
│  MODEL METRICS       │                                      │
│  MAE       $20,688   │                                      │
│  R²         0.8976   │                                      │
│  Predicted $356,369  │                                      │
└──────────────────────┴──────────────────────────────────────┘
```

---

## 📊 Charts Available

| # | Chart | Description |
|---|-------|-------------|
| 1 | 📈 **Age vs Salary** | Line chart showing how salary trends across different ages |
| 2 | 🔵 **Actual vs Predicted** | Scatter plot comparing true vs model-predicted salary values |
| 3 | 📊 **Salary by Bedrooms** | Bar chart of average salary grouped by bedroom count (with value labels) |
| 4 | 🥧 **Salary Distribution** | Pie chart breaking salary data into 4 ranges with employee counts |

---

## 📁 Project Structure

```
task1/
├── model.py        # Main script — ML model + interactive dashboard
├── train.csv       # Training dataset
└── README.md       # This file
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.8+
- `pip`

### Install Dependencies

```bash
pip install scikit-learn pandas numpy matplotlib
```

> **Note:** `tkinter` comes bundled with Python — no separate install needed.

---

## 🚀 How to Run

```bash
cd task1
python model.py
```

The terminal will print model metrics, then the interactive dashboard window will open.

---

## 📈 Model Performance

| Metric | Value |
|--------|-------|
| **Algorithm** | Linear Regression |
| **MAE (Mean Absolute Error)** | $20,688 |
| **R² Score** | 0.8976 (~90% accuracy) |
| **Sample Prediction** | 2000 sq ft, 3 bed, 2 bath → **$356,369** |

---

## 🗂️ Dataset — `train.csv`

| Column | Description |
|--------|-------------|
| `GrLivArea` | Above-ground living area in square feet |
| `BedroomAbvGr` | Number of bedrooms above ground floor |
| `FullBath` | Number of full bathrooms |
| `salary` | Target variable — salary/price in USD |
| `age` | Age of the individual |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| `scikit-learn` | Linear Regression model, train/test split, metrics |
| `pandas` | Data loading and manipulation |
| `numpy` | Numerical operations |
| `matplotlib` | Chart rendering |
| `tkinter` | GUI framework for the interactive dashboard |

---

## 📚 Task Reference

This project is **Task 01** of the **Prodigy InfoTech Machine Learning Internship**.

**Task:** Implement a linear regression model to predict house prices based on square footage, number of bedrooms, and number of bathrooms.

---

## 👤 Author

**Allu** — Prodigy InfoTech ML Intern
