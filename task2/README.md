# 🛍️ CustomerCluster — K-Means Mall Customer Segmentation

># Task 02 | An unsupervised machine learning project that segments mall customers into distinct groups based on annual income and spending behavior using the K-Means clustering algorithm.

---

## 📌 Project Overview

**CustomerCluster** applies **K-Means Clustering** to identify natural groupings among mall customers. By analyzing each customer's **Annual Income** and **Spending Score**, the model discovers 5 distinct customer segments — enabling targeted marketing strategies.

The project uses the **Elbow Method** to determine the optimal number of clusters and visualizes the final segments on a scatter plot with clearly marked centroids.

---

## 📊 Clustering Results

| Cluster | Customers | Segment Profile |
|---------|-----------|-----------------|
| **Cluster 0** | 7  | 💎 High Income, High Spenders — Premium Buyers |
| **Cluster 1** | 16 | 🟡 Medium Income, Medium Spenders — Average Customers |
| **Cluster 2** | 12 | 🔵 High Income, Low Spenders — Conservative Savers |
| **Cluster 3** | 8  | 🟠 Low Income, High Spenders — Impulsive Buyers |
| **Cluster 4** | 7  | ⚪ Low Income, Low Spenders — Budget Shoppers |

**Total customers analyzed: 50**

---

## 📈 Charts Generated

| Chart | Description |
|-------|-------------|
| 📉 **Elbow Method Plot** | WCSS vs number of clusters (1–10) — identifies optimal `k = 5` |
| 🎯 **Customer Segments Scatter** | 5 colored clusters plotted by Income vs Spending Score with red ✕ centroids |

---

## 📁 Project Structure

```
task2/
├── Model.py              # Main script — K-Means model + visualizations
├── Mall_customers.csv    # Mall customer dataset (50 records)
└── README.md             # This file
```

---

## 🗂️ Dataset — `Mall_customers.csv`

| Column | Description |
|--------|-------------|
| `CustomerID` | Unique identifier for each customer |
| `Genre` | Gender of the customer |
| `Age` | Age of the customer |
| `Annual Income (k$)` | Annual income in thousands of dollars |
| `Spending Score (1-100)` | Mall-assigned score based on spending behavior (1 = low, 100 = high) |

> **Features used for clustering:** `Annual Income (k$)` and `Spending Score (1-100)`

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.8+
- `pip`

### Install Dependencies

```bash
pip install scikit-learn pandas matplotlib
```

---

## 🚀 How to Run

```bash
cd task2
python Model.py
```

Two matplotlib windows will open in sequence:
1. **Elbow Method** plot — close it to continue
2. **Customer Segments** scatter plot — close it to see terminal output

Terminal output after closing both plots:
```
Cluster 0: 7 customers
Cluster 1: 16 customers
Cluster 2: 12 customers
Cluster 3: 8 customers
Cluster 4: 7 customers
```

---

## 🧠 How It Works

### Step 1 — Elbow Method
Runs K-Means for `k = 1` to `k = 10` and records the **WCSS** (Within-Cluster Sum of Squares) for each. The "elbow" in the curve indicates the optimal number of clusters.

```
WCSS
 |  \
 |   \
 |    \___
 |        \____________________
 +--+--+--+--+--+--+-- k
 1  2  3  4  5  6  7
              ↑
          Elbow at k=5
```

### Step 2 — K-Means Clustering (`k = 5`)
Assigns each customer to one of 5 clusters based on income and spending score. Centroids (red ✕) mark the center of each group.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| `scikit-learn` | K-Means clustering algorithm |
| `pandas` | Data loading and manipulation |
| `matplotlib` | Elbow plot and cluster scatter plot |
| `os` | Portable file path resolution |

---

## 📚 Task Reference

This project is **Task 02** of the **Prodigy InfoTech Machine Learning Internship**.

**Task:** Implement a K-Means clustering algorithm to group retail store customers based on their purchase history (annual income and spending score).

---

## 👤 Author

**Allu** — Prodigy InfoTech ML Intern
