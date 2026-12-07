import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []

for _ in range(n):
    product, category, quantity, price = input().split()
    records.append({
        "Product": product,
        "Category": category,
        "Quantity": int(quantity),
        "UnitPrice": float(price)
    })

df = pd.DataFrame(records)
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

total_revenue = df["Revenue"].sum()
print(f"Total Revenue: {total_revenue:.2f}")

product_revenue = df.groupby("Product")["Revenue"].sum()
highest_revenue = product_revenue.max()
top_product = sorted(
    product_revenue[product_revenue == highest_revenue].index
)[0]

print(f"Top Product: {top_product}")
print(f"Product Revenue: {highest_revenue:.2f}")

category_revenue = df.groupby("Category")["Revenue"].sum().sort_index()
print("Category-wise Revenue:")
for category, revenue in category_revenue.items():
    print(f"{category}: {revenue:.2f}")

category_report = category_revenue.reset_index()
category_report.columns = ["Category", "Revenue"]
category_report.to_csv("category_report.csv", index=False)

plt.figure(figsize=(8, 5))
sns.barplot(data=category_report, x="Category", y="Revenue",
            order=category_report["Category"].tolist(),
            hue="Category", legend=False)
plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("category_sales.png", dpi=150)
plt.close()

print("Files saved successfully")
