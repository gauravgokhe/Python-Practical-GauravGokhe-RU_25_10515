# Name: Gaurav Gokhe
# Roll Number: RU-25-10515
# Unit: 5
# Question Number: 5.3
# Executive Business Analytics Dashboard
# Using a 12-month dataset containing revenue, expenses,
# profit, advertising spend, and product category totals, create
# a single 2 × 2 Matplotlib figure using the object-oriented
# fig, axes = plt.subplots() API displaying: (1) Line
# Plot (monthly revenue vs. expenses), (2) Scatter Plot (ad
# spend vs. profit), (3) Bar Chart (category-wise sales), and
# (4) Histogram (order-value distribution). Apply custom
# styling, a suptitle, legends, axis formatting,
# tight_layout(), and save as dashboard.png.

import pandas as pd
import matplotlib
matplotlib.use("Agg")  # Allows saving the chart without a GUI.
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
from pathlib import Path

folder = Path(__file__).resolve().parent
df = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "Electronics": [22, 24, 25, 24, 29, 30, 31, 33, 34, 38, 41, 44],
    "Clothing": [18, 20, 19, 22, 23, 24, 24, 26, 26, 30, 28, 31],
    "Food": [10, 11, 13, 12, 13, 15, 16, 15, 18, 17, 19, 20],
    "Expenses": [36, 39, 40, 42, 43, 45, 47, 48, 50, 54, 56, 58],
    "Ad_Spend": [3, 4, 4, 5, 6, 7, 6, 8, 9, 10, 11, 12]
})
# Monthly values are in thousands of rupees.
categories = ["Electronics", "Clothing", "Food"]
df["Revenue"] = df[categories].sum(axis=1)
df["Profit"] = df["Revenue"] - df["Expenses"]
orders = [250, 420, 500, 550, 600, 650, 720, 750, 800, 810, 850, 900,
          950, 1000, 1100, 1200, 1250, 1300, 1450, 1600, 1900, 2200]
df.to_csv(folder / "monthly_business.csv", index=False)
pd.DataFrame({"Order_Value": orders}).to_csv(folder / "order_values.csv", index=False)

plt.style.use("ggplot")
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("Executive Business Analytics Dashboard", fontsize=18, fontweight="bold")

ax = axes[0, 0]
ax.plot(df["Month"], df["Revenue"], marker="o", label="Revenue", color="#2274A5")
ax.plot(df["Month"], df["Expenses"], marker="s", label="Expenses", color="#D95D39")
ax.set(title="Monthly Revenue vs Expenses", xlabel="Month", ylabel="INR (thousands)")
ax.tick_params(axis="x", rotation=30)

ax = axes[0, 1]
ax.scatter(df["Ad_Spend"], df["Profit"], color="#25856A", label="Monthly profit")
ax.set(title="Advertising Spend vs Profit", xlabel="Ad spend (INR thousands)", ylabel="Profit (INR thousands)")

ax = axes[1, 0]
ax.bar(categories, df[categories].sum(), color=["#2274A5", "#E7A83E", "#25856A"], label="Total sales")
ax.set(title="Category-wise Annual Sales", ylabel="INR (thousands)")
ax.bar_label(ax.containers[0], padding=2)

ax = axes[1, 1]
ax.hist(orders, bins=6, color="#7861A5", edgecolor="white", label="Orders")
ax.set(title="Order-value Distribution", xlabel="Order value (INR)", ylabel="Number of orders")
ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))

for ax in axes.flat:
    ax.legend()
    ax.grid(alpha=0.3)

fig.tight_layout(rect=[0, 0, 1, 0.94])
fig.savefig(folder / "dashboard.png", dpi=200)
plt.close(fig)
print("Dashboard saved as dashboard.png")
