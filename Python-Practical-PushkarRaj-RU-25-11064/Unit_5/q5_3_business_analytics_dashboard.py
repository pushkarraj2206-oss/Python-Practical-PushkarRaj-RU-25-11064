# Name: Pushkar Raj
# Roll Number (ERP): RU-25-11064
# Email: pushkar.raj@rungta.org
# Unit: 5 | Question: 5.3

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = np.array([420, 445, 470, 460, 510, 540, 565, 580, 600, 640, 690, 760]) * 1000
expenses = np.array([310, 320, 335, 340, 365, 380, 395, 410, 420, 445, 470, 500]) * 1000
ad_spend = np.array([25, 28, 30, 27, 35, 38, 42, 44, 46, 52, 58, 66]) * 1000
profit = revenue - expenses
categories = {"Electronics": 1850000, "Fashion": 1320000, "Home & Kitchen": 980000,
              "Books": 540000, "Sports": 760000}

rng = np.random.default_rng(5)
order_values = np.clip(rng.gamma(shape=3.0, scale=450, size=400), 100, None).round(2)

pd.DataFrame({"Month": months, "Revenue": revenue, "Expenses": expenses,
              "Profit": profit, "Ad_Spend": ad_spend}).to_csv(
    os.path.join(BASE_DIR, "business_data.csv"), index=False)

thousands = FuncFormatter(lambda value, _: f"{value / 1000:.0f}K")

plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(15, 10))

axes[0, 0].plot(months, revenue, marker="o", color="#1e88e5", linewidth=2.5, label="Revenue")
axes[0, 0].plot(months, expenses, marker="s", color="#e53935", linewidth=2.5, label="Expenses")
axes[0, 0].fill_between(months, expenses, revenue, color="#1e88e5", alpha=0.12)
axes[0, 0].set_title("Monthly Revenue vs Expenses", fontweight="bold")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Amount (Rs.)")
axes[0, 0].yaxis.set_major_formatter(thousands)
axes[0, 0].legend(loc="upper left")
axes[0, 0].grid(True, linestyle="--", alpha=0.6)

scatter = axes[0, 1].scatter(ad_spend, profit, c=np.arange(12), cmap="viridis", s=120,
                             edgecolor="black", label="Monthly data point")
slope, intercept = np.polyfit(ad_spend, profit, 1)
axes[0, 1].plot(ad_spend, slope * ad_spend + intercept, color="red", linestyle="--", label="Trend line")
axes[0, 1].set_title("Advertising Spend vs Profit", fontweight="bold")
axes[0, 1].set_xlabel("Advertising Spend (Rs.)")
axes[0, 1].set_ylabel("Profit (Rs.)")
axes[0, 1].xaxis.set_major_formatter(thousands)
axes[0, 1].yaxis.set_major_formatter(thousands)
axes[0, 1].legend(loc="upper left")
axes[0, 1].grid(True, linestyle="--", alpha=0.6)
colorbar = fig.colorbar(scatter, ax=axes[0, 1])
colorbar.set_label("Month (0 = Jan, 11 = Dec)")

bar_colors = ["#1e88e5", "#43a047", "#fb8c00", "#8e24aa", "#e53935"]
bars = axes[1, 0].bar(list(categories.keys()), list(categories.values()), color=bar_colors,
                      edgecolor="black", label="Annual sales")
for bar in bars:
    axes[1, 0].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 20000,
                    f"{bar.get_height() / 1000:.0f}K", ha="center", fontweight="bold")
axes[1, 0].set_title("Category-wise Sales", fontweight="bold")
axes[1, 0].set_xlabel("Product Category")
axes[1, 0].set_ylabel("Sales (Rs.)")
axes[1, 0].yaxis.set_major_formatter(thousands)
axes[1, 0].tick_params(axis="x", rotation=15)
axes[1, 0].legend(loc="upper right")
axes[1, 0].grid(axis="y", linestyle="--", alpha=0.6)

axes[1, 1].hist(order_values, bins=20, color="#8e24aa", edgecolor="black", alpha=0.85, label="Orders")
axes[1, 1].axvline(order_values.mean(), color="orange", linestyle="--", linewidth=2,
                   label=f"Mean = Rs. {order_values.mean():,.0f}")
axes[1, 1].set_title("Order Value Distribution", fontweight="bold")
axes[1, 1].set_xlabel("Order Value (Rs.)")
axes[1, 1].set_ylabel("Number of Orders")
axes[1, 1].legend(loc="upper right")
axes[1, 1].grid(True, linestyle="--", alpha=0.6)

fig.suptitle("Executive Business Analytics Dashboard - 2026", fontsize=20, fontweight="bold")
fig.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig(os.path.join(BASE_DIR, "dashboard.png"), dpi=200)
plt.close(fig)

print("Total revenue :", f"Rs. {revenue.sum():,}")
print("Total expenses:", f"Rs. {expenses.sum():,}")
print("Total profit  :", f"Rs. {profit.sum():,}")
print("Best month    :", months[int(np.argmax(profit))], f"(profit Rs. {profit.max():,})")
print("Top category  :", max(categories, key=categories.get))
print("Average order value: Rs.", f"{order_values.mean():,.2f}")
print("\nFiles generated: business_data.csv, dashboard.png")
