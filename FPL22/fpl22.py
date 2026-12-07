import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []

for _ in range(n):
    label, sales = input().split()
    records.append({"Label": label, "Sales": float(sales)})

df = pd.DataFrame(records)
total_sales = df["Sales"].sum()
highest_label = df.loc[df["Sales"].idxmax(), "Label"]

print(f"Total Sales: {total_sales:.2f}")
print(f"Highest Sales Label: {highest_label}")

# Matplotlib line chart; input order is preserved.
plt.figure(figsize=(8, 5))
plt.plot(range(n), df["Sales"], marker="o")
plt.xticks(range(n), df["Label"])
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png", dpi=150)
plt.close()

# Use record positions so duplicate labels remain separate bars.
plt.figure(figsize=(8, 5))
sns.barplot(x=list(range(n)), y=df["Sales"],
            hue=df["Label"], legend=False)
plt.xticks(range(n), df["Label"])
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png", dpi=150)
plt.close()

print("Charts saved successfully")
