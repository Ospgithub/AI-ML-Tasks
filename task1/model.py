import os
import warnings
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("TkAgg")                          # embed matplotlib in Tkinter
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import tkinter as tk
from tkinter import font as tkfont

warnings.filterwarnings("ignore")               # suppress sklearn UserWarning

# ── Load & prepare data ───────────────────────────────────────────────────────
script_dir = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(script_dir, "train.csv"))
df = df[['GrLivArea', 'BedroomAbvGr', 'FullBath', 'salary', 'age']].dropna()

X = df[['GrLivArea', 'BedroomAbvGr', 'FullBath']]
y = df['salary']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

mae      = mean_absolute_error(y_test, y_pred)
r2       = r2_score(y_test, y_pred)
pred_val = model.predict(np.array([[2000, 3, 2]]))[0]

print(f"MAE:             {mae:,.2f}")
print(f"R2 Score:        {r2:.4f}")
print(f"Predicted Price: {pred_val:,.2f}")

# ── Pre-compute chart data ────────────────────────────────────────────────────
df_sorted         = df.sort_values('age')
avg_salary_by_bed = df.groupby('BedroomAbvGr')['salary'].mean().reset_index()

bins   = [0, 200000, 300000, 400000, float('inf')]
range_labels = ['< $200K', '$200K–$300K', '$300K–$400K', '> $400K']
df['salary_range'] = pd.cut(df['salary'], bins=bins, labels=range_labels)
salary_counts = df['salary_range'].value_counts().sort_index()

# ── Chart drawing functions ───────────────────────────────────────────────────
COLORS = {
    "bg":        "#1E1E2E",
    "sidebar":   "#181825",
    "accent":    "#CBA6F7",
    "btn_active":"#313244",
    "btn_hover": "#45475A",
    "text":      "#CDD6F4",
    "subtext":   "#A6ADC8",
    "green":     "#A6E3A1",
    "red":       "#F38BA8",
    "blue":      "#89B4FA",
    "yellow":    "#F9E2AF",
}

def draw_line(ax):
    ax.clear()
    ax.plot(df_sorted['age'], df_sorted['salary'],
            marker='o', color=COLORS["blue"], linewidth=2.5, markersize=6,
            markerfacecolor='white', markeredgewidth=1.5)
    ax.fill_between(df_sorted['age'], df_sorted['salary'], alpha=0.1, color=COLORS["blue"])
    ax.set_xlabel("Age (years)", fontsize=12, color=COLORS["subtext"])
    ax.set_ylabel("Salary ($)", fontsize=12, color=COLORS["subtext"])
    ax.set_title("Age vs Salary – Trend Line", fontsize=14, fontweight='bold', color=COLORS["text"], pad=12)
    ax.tick_params(colors=COLORS["subtext"])
    ax.grid(True, linestyle='--', alpha=0.3, color=COLORS["subtext"])
    ax.set_facecolor("#1E1E2E")
    for spine in ax.spines.values():
        spine.set_edgecolor(COLORS["btn_active"])

def draw_scatter(ax):
    ax.clear()
    ax.scatter(y_test, y_pred, color=COLORS["blue"], edgecolors='white',
               alpha=0.85, s=80, label='Predictions', zorder=3)
    mn, mx = y_test.min(), y_test.max()
    ax.plot([mn, mx], [mn, mx], '--', color=COLORS["red"], linewidth=2, label='Ideal Fit')
    ax.set_xlabel("Actual Salary ($)", fontsize=12, color=COLORS["subtext"])
    ax.set_ylabel("Predicted Salary ($)", fontsize=12, color=COLORS["subtext"])
    ax.set_title("Actual vs Predicted Salary\n(Linear Regression)", fontsize=14,
                 fontweight='bold', color=COLORS["text"], pad=12)
    ax.legend(fontsize=10, facecolor=COLORS["sidebar"], labelcolor=COLORS["text"])
    ax.tick_params(colors=COLORS["subtext"])
    ax.grid(True, linestyle='--', alpha=0.3, color=COLORS["subtext"])
    ax.set_facecolor("#1E1E2E")
    for spine in ax.spines.values():
        spine.set_edgecolor(COLORS["btn_active"])

def draw_bar(ax):
    ax.clear()
    bar_colors = [COLORS["blue"], COLORS["green"], COLORS["yellow"]]
    x_labels   = avg_salary_by_bed['BedroomAbvGr'].astype(str) + ' Bedroom'
    bars = ax.bar(x_labels, avg_salary_by_bed['salary'],
                  color=bar_colors, edgecolor='white', width=0.5, linewidth=0.8)
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 4000,
                f"${bar.get_height():,.0f}",
                ha='center', va='bottom', fontsize=11,
                fontweight='bold', color=COLORS["text"])
    ax.set_xlabel("Number of Bedrooms", fontsize=12, color=COLORS["subtext"])
    ax.set_ylabel("Average Salary ($)", fontsize=12, color=COLORS["subtext"])
    ax.set_title("Average Salary by Number of Bedrooms", fontsize=14,
                 fontweight='bold', color=COLORS["text"], pad=12)
    ax.tick_params(colors=COLORS["subtext"])
    ax.grid(axis='y', linestyle='--', alpha=0.3, color=COLORS["subtext"])
    ax.set_facecolor("#1E1E2E")
    for spine in ax.spines.values():
        spine.set_edgecolor(COLORS["btn_active"])

def draw_pie(ax):
    ax.clear()
    pie_colors = [COLORS["red"], COLORS["blue"], COLORS["green"], COLORS["yellow"]]
    wedges, texts, autotexts = ax.pie(
        salary_counts, labels=salary_counts.index,
        autopct='%1.1f%%', colors=pie_colors,
        explode=[0.05] * len(salary_counts),
        startangle=140, textprops={'fontsize': 11, 'color': COLORS["text"]}
    )
    for at in autotexts:
        at.set_fontweight('bold')
        at.set_color(COLORS["bg"])
    ax.set_title("Salary Distribution by Range", fontsize=14,
                 fontweight='bold', color=COLORS["text"], pad=16)
    ax.legend(wedges,
              [f"{l}: {c} employees" for l, c in zip(salary_counts.index, salary_counts)],
              title="Salary Ranges", title_fontsize=9,
              loc="lower left", fontsize=9,
              facecolor=COLORS["sidebar"], labelcolor=COLORS["text"])
    ax.set_facecolor("#1E1E2E")

# ── Build Tkinter GUI ─────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Salary Analysis Dashboard")
root.configure(bg=COLORS["bg"])
root.geometry("1200x700")
root.minsize(900, 550)

title_font  = tkfont.Font(family="Segoe UI", size=13, weight="bold")
btn_font    = tkfont.Font(family="Segoe UI", size=11)
label_font  = tkfont.Font(family="Segoe UI", size=9)
metric_font = tkfont.Font(family="Segoe UI", size=11, weight="bold")
small_font  = tkfont.Font(family="Segoe UI", size=8)

# ── Sidebar ───────────────────────────────────────────────────────────────────
sidebar = tk.Frame(root, bg=COLORS["sidebar"], width=220)
sidebar.pack(side=tk.LEFT, fill=tk.Y)
sidebar.pack_propagate(False)

tk.Label(sidebar, text="📊  Dashboard",
         font=title_font, bg=COLORS["sidebar"],
         fg=COLORS["accent"], pady=18).pack(fill=tk.X)

tk.Frame(sidebar, bg=COLORS["btn_active"], height=1).pack(fill=tk.X, padx=16)
tk.Label(sidebar, text="SELECT CHART", font=small_font,
         bg=COLORS["sidebar"], fg=COLORS["subtext"],
         pady=10).pack(fill=tk.X, padx=16)

# Chart button definitions: (label, icon, draw_fn)
charts = [
    ("Age vs Salary",        "📈", draw_line),
    ("Actual vs Predicted",  "🔵", draw_scatter),
    ("Salary by Bedrooms",   "📊", draw_bar),
    ("Salary Distribution",  "🥧", draw_pie),
]

active_btn = [None]
btn_widgets = []

def make_btn_cmd(draw_fn, idx):
    def cmd():
        # Reset all buttons
        for b in btn_widgets:
            b.config(bg=COLORS["sidebar"], fg=COLORS["text"])
        btn_widgets[idx].config(bg=COLORS["btn_active"], fg=COLORS["accent"])
        # Redraw chart
        draw_fn(ax)
        fig.tight_layout(pad=2.5)
        canvas.draw()
    return cmd

for i, (name, icon, fn) in enumerate(charts):
    btn = tk.Button(
        sidebar, text=f"  {icon}  {name}",
        font=btn_font, anchor='w', padx=12, pady=10,
        bg=COLORS["sidebar"], fg=COLORS["text"],
        activebackground=COLORS["btn_hover"], activeforeground=COLORS["accent"],
        relief=tk.FLAT, bd=0, cursor="hand2",
        command=make_btn_cmd(fn, i)
    )
    btn.pack(fill=tk.X, padx=8, pady=2)
    btn_widgets.append(btn)

    def on_enter(e, b=btn): b.config(bg=COLORS["btn_hover"])
    def on_leave(e, b=btn, idx=i):
        b.config(bg=COLORS["btn_active"] if btn_widgets[idx].cget('fg') == COLORS["accent"] else COLORS["sidebar"])
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

# ── Metrics panel at bottom of sidebar ───────────────────────────────────────
tk.Frame(sidebar, bg=COLORS["btn_active"], height=1).pack(fill=tk.X, padx=16, pady=(20, 0))
tk.Label(sidebar, text="MODEL METRICS", font=small_font,
         bg=COLORS["sidebar"], fg=COLORS["subtext"], pady=8).pack(fill=tk.X, padx=16)

for label, value, color in [
    ("MAE",      f"${mae:,.0f}",    COLORS["yellow"]),
    ("R² Score", f"{r2:.4f}",       COLORS["green"]),
    ("Predicted", f"${pred_val:,.0f}", COLORS["blue"]),
]:
    row = tk.Frame(sidebar, bg=COLORS["sidebar"])
    row.pack(fill=tk.X, padx=14, pady=3)
    tk.Label(row, text=label, font=label_font,
             bg=COLORS["sidebar"], fg=COLORS["subtext"]).pack(side=tk.LEFT)
    tk.Label(row, text=value, font=metric_font,
             bg=COLORS["sidebar"], fg=color).pack(side=tk.RIGHT)

# ── Chart canvas area ─────────────────────────────────────────────────────────
chart_frame = tk.Frame(root, bg=COLORS["bg"])
chart_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

fig, ax = plt.subplots(figsize=(9, 6), facecolor=COLORS["bg"])
canvas = FigureCanvasTkAgg(fig, master=chart_frame)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

# ── Show first chart by default ───────────────────────────────────────────────
btn_widgets[0].invoke()

root.mainloop()